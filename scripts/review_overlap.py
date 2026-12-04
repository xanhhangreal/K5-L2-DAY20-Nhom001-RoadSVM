"""Prepare non-destructive overlap revisions and compare traffic-light proposals."""
from pathlib import Path
from collections import Counter, defaultdict
import csv
import json
import zipfile
import xml.etree.ElementTree as ET

import cv2
import numpy as np
from scipy.optimize import linear_sum_assignment

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "evidence" / "overlap_review"
OUT.mkdir(exist_ok=True)
SCHEMA = {r["name"]: r for r in json.loads((ROOT / "labels.json").read_text())}


def boxes(root):
    frames = defaultdict(list)
    for track in root.findall("track[@label='traffic_light']"):
        for b in track.findall("box"):
            if b.get("outside") == "0":
                frames[int(b.get("frame"))].append(np.array([float(b.get(k)) for k in ("xtl","ytl","xbr","ybr")]))
    return frames


def iou(a,b):
    lo = np.maximum(a[:2], b[:2])
    hi = np.minimum(a[2:], b[2:])
    intersection = np.maximum(hi-lo,0).prod()
    union = (a[2:]-a[:2]).prod() + (b[2:]-b[:2]).prod() - intersection
    return intersection/union if union > 0 else 0


def compare(a,b):
    table = np.array([[iou(x,y) for y in b] for x in a])
    if not a or not b:
        return 0
    # First maximize eligible pair count, then their IoU.
    eligible = table >= .5
    r,c = linear_sum_assignment(-(eligible*(min(len(a),len(b))+1+table)))
    return int(eligible[r,c].sum())


def orient_line(shape):
    points = shape.get("points").split(";")
    if float(points[0].split(",")[1]) < float(points[-1].split(",")[1]):
        shape.set("points",";".join(reversed(points)))
        return True
    return False


def lamp_color(frame,box):
    x,y,X,Y = [int(round(float(box.get(k)))) for k in ("xtl","ytl","xbr","ybr")]
    patch = frame[max(y,0):max(Y,0),max(x,0):max(X,0)]
    if patch.size == 0:
        return None
    hue,sat,val = cv2.split(cv2.cvtColor(patch,cv2.COLOR_BGR2HSV))
    bright = (sat>=125) & (val>=170)
    counts = {"red":np.sum(bright & ((hue<=8)|(hue>=170))),"green":np.sum(bright & (hue>=45)&(hue<=90)),"yellow":np.sum(bright & (hue>=17)&(hue<=35))}
    color = max(counts,key=counts.get)
    return color if counts[color]>=max(5,.025*hue.size) and counts[color]>=.85*max(1,sum(counts.values())) else None


def run(clip):
    tree = ET.parse(ROOT/"anotations"/f"nhom001_{clip}.xml")
    root = tree.getroot()
    yolo = boxes(ET.parse(ROOT/"evidence"/"prelabel_10_clips"/f"{clip}_prelabel.xml").getroot())
    original = boxes(root)
    images = [cv2.imread(str(p)) for p in sorted((ROOT/"frames"/clip).glob("*.jpg"))]
    assert len(images)==20 and all(x is not None for x in images)
    counts = Counter()
    changes = []
    for track in root.findall("track"):
        label = track.get("label")
        assert label in SCHEMA
        track_id = track.get("id")
        for shape in track:
            f = int(shape.get("frame"))
            if shape.get("outside")=="1":
                continue
            assert 0<=f<20
            counts[label]+=1
            if label=="lane" and orient_line(shape):
                changes.append((clip,f+1,track_id,label,"reverse near-to-far"))
            if label=="traffic_light":
                b=np.array([float(shape.get(k)) for k in ("xtl","ytl","xbr","ybr")])
                attr=shape.find("attribute[@name='color']")
                if attr is not None and attr.text=="unknown" and any(iou(b,d)>=.5 for d in yolo[f]):
                    color=lamp_color(images[f],shape)
                    if color:
                        attr.text=color
                        changes.append((clip,f+1,track_id,label,"unknown -> "+color))
    file=OUT/f"{clip}_auto_review.xml"
    tree.write(file,encoding="utf-8",xml_declaration=True)
    assert len(ET.parse(file).findall("track"))==len(root.findall("track"))
    n=sum(map(len,original.values()))
    m=sum(map(len,yolo.values()))
    k=sum(compare(original[f],yolo[f]) for f in range(20))
    return dict(clip=clip,frames=20,tracks=len(root.findall("track")),**counts,export_boxes=n,yolo_boxes=m,matched=k,box_f1=round(2*k/(m+n),4) if m+n else None,changes=len(changes)),changes


if __name__=="__main__":
    runs=[run(clip) for clip in ("v09","v10")]
    with (OUT/"changes.csv").open("w",newline="") as fp:
        w=csv.writer(fp)
        w.writerow(["clip","frame_1based","track","label","change"])
        for _,changes in runs:w.writerows(changes)
    stats=[r for r,_ in runs]
    (OUT/"summary.json").write_text(json.dumps(stats,indent=2))
    with zipfile.ZipFile(OUT/"overlap_auto_review.zip","w",zipfile.ZIP_DEFLATED) as z:
        for name in ("v09_auto_review.xml","v10_auto_review.xml","changes.csv","summary.json"):
            z.write(OUT/name,name)
    print(json.dumps(stats))
