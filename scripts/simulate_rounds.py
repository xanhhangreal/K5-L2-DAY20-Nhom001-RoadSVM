"""Deterministic synthetic CVAT tracks for a two-round lab rehearsal."""
from itertools import combinations
from pathlib import Path
import csv
import json
import random
import statistics
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "appendix" / "workflow-testing"
LABELS = json.loads((ROOT / "labels.json").read_text())
NAMES = [s["name"] for s in LABELS]
COLORS = ["red", "green", "yellow"]
SEED = 20261204


def save_csv(name, rows):
    with (OUT / name).open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


def generate(clip, round_id, actor):
    rng = random.Random(SEED + 1000 * clip + 100 * round_id + actor)
    xml = ET.Element("annotations")
    ET.SubElement(xml, "version").text = "1.1"
    meta = ET.SubElement(ET.SubElement(xml, "meta"), "task")
    ET.SubElement(meta, "name").text = f"SIM-v{clip:02}-R{round_id}-A{actor}"
    ET.SubElement(meta, "size").text = "20"
    observations = {}
    for idx, spec in enumerate(LABELS):
        label = spec["name"]
        track = None
        for f in range(20):
            # One known synthetic object per class, spatially separated.
            x = 80 + idx * 160 + f + (clip-9)*12
            y = 200 + idx * 15
            gap = actor and rng.random() < (.12 if round_id == 0 else .025)
            shift = rng.randint(-7,7) if actor and round_id == 0 else rng.randint(-2,2) if actor else 0
            color = COLORS[(f//8 + clip)%3]
            if actor and rng.random() < (.15 if round_id == 0 else .025):
                color = rng.choice([c for c in COLORS if c != color])
            switch = actor and f == 10 and rng.random() < (.65 if round_id == 0 else .12)
            if track is None or switch:
                if track is not None:
                    end=ET.SubElement(track,shape.tag,dict(shape.attrib,frame=str(f),outside="1"))
                track = ET.SubElement(xml,"track",id=str(len(xml.findall("track"))),label=label,source="auto")
            kind = {"rectangle":"box"}.get(spec["type"],spec["type"])
            coords = (x+shift,y,x+shift+30,y+44)
            if kind=="box":
                geom=dict(zip(("xtl","ytl","xbr","ybr"),map(str,coords)))
            else:
                points=[(x+shift,y+44),(x+shift+30,y)]
                if kind=="polygon":points.append((x+shift+65,y+44))
                geom={"points":";".join(f"{a},{b}" for a,b in points)}
            shape=ET.SubElement(track,kind,frame=str(f),outside=str(int(bool(gap))),occluded="0",keyframe="1",z_order="0",**geom)
            for attr in spec["attributes"]:
                value=color if label=="traffic_light" and attr["name"]=="color" else attr["default_value"]
                ET.SubElement(shape,"attribute",name=attr["name"]).text=value
            if not gap:
                observations[label,f]=(shift,color,int(track.get("id")))
    return ET.tostring(xml,encoding="utf-8",xml_declaration=True),observations


def score(a,b,label):
    # Same template translated horizontally. Box IoU is exact for rectangles;
    # use rasterized IoU for triangles and point displacement for lines.
    from cv2 import fillPoly
    import numpy as np
    na=sum(k[0]==label for k in a); nb=sum(k[0]==label for k in b)
    matched=[]
    for f in range(20):
        k=(label,f)
        if k not in a or k not in b:continue
        d=abs(a[k][0]-b[k][0])
        if label=="drivable":
            masks=[]
            for offset in (0,d):
                mask=np.zeros((46,82),np.uint8)
                fillPoly(mask,[np.array([(offset,44),(offset+30,0),(offset+65,44)],np.int32)],1)
                masks.append(mask)
            ok=(masks[0]&masks[1]).sum()/(masks[0]|masks[1]).sum()>=.5
        elif label in ("lane","road_curb"):ok=d<=5
        else:ok=(30-d)/(30+d)>=.5
        if ok:matched.append((a[k],b[k]))
    kappa=""
    if label=="traffic_light" and matched:
        n=len(matched)
        pe=sum(sum(x[1]==c for x,y in matched)*sum(y[1]==c for x,y in matched) for c in COLORS)/n**2
        if pe<1:kappa=(sum(x[1]==y[1] for x,y in matched)/n-pe)/(1-pe)
    common=[abs(a[k][0]-b[k][0]) for k in a.keys() & b.keys() if k[0]==label]
    return dict(f1=2*len(matched)/(na+nb),kappa=kappa,lane_dx_px=statistics.mean(common) if label=="lane" and common else "")


def main():
    metrics=[]; temporal=[]; qc=[]
    with zipfile.ZipFile(OUT/"SIM_exports.zip","w",zipfile.ZIP_DEFLATED) as archive:
        for clip in (9,10):
            xml,gold=generate(clip,0,0)
            archive.writestr(f"SIM-v{clip:02}/reference.xml",xml)
            for rnd in (0,1):
                actors={}
                for actor in range(1,5):
                    xml,obs=generate(clip,rnd,actor)
                    archive.writestr(f"SIM-v{clip:02}/v{rnd}/A{actor}.xml",xml)
                    actors[actor]=obs
                    switches=flicker=0
                    for label in NAMES:
                        visible=[obs[label,f][2] for f in range(20) if (label,f) in obs]
                        switches+=sum(x!=y for x,y in zip(visible,visible[1:]))
                    for f in range(1,20):
                        k=("traffic_light",f);prev=("traffic_light",f-1)
                        if k in obs and prev in obs and gold[k][1]==gold[prev][1]:
                            flicker+=obs[k][1]!=obs[prev][1]
                    temporal.append(dict(clip=clip,round=rnd,actor=actor,id_switch=switches,flicker=flicker))
                    if rnd==1:
                        for label in NAMES:
                            m=score(obs,gold,label)
                            qc.append(dict(clip=clip,actor=actor,label=label,**m))
                for i,j in combinations(actors,2):
                    for label in NAMES:
                        metrics.append(dict(clip=clip,round=rnd,a=i,b=j,label=label,**score(actors[i],actors[j],label)))
    save_csv("SIM_pairs.csv",metrics);save_csv("SIM_temporal.csv",temporal);save_csv("SIM_reference_scores.csv",qc)
    for rnd in (0,1):
        m=[r for r in metrics if r["round"]==rnd];t=[r for r in temporal if r["round"]==rnd]
        print(rnd,*[round(statistics.mean(r[k] for r in m if r[k]!=""),3) for k in ("f1","kappa","lane_dx_px")],sum(r["id_switch"] for r in t),sum(r["flicker"] for r in t))
    print("gold",round(statistics.mean(r["f1"] for r in qc),3))
if __name__=="__main__":main()
