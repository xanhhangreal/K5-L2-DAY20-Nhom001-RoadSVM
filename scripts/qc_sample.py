from pathlib import Path
import xml.etree.ElementTree as E,random,csv,json
from PIL import Image,ImageDraw
import numpy as np
base=Path(__file__).resolve().parents[1]
report=base/'evidence'/'qc_updated'
report.mkdir(parents=True,exist_ok=True)
rng=random.Random(20)
samples=[]
for clip in ('v01','v02','v03','v04','v05','v06','v07','v08'):
    path,=sorted((base/'anotations').glob('*_'+clip+'*.xml'))
    r=E.parse(path)
    pool=[]
    for t in r.findall('track'):
        for b in t:
            if b.get('outside')=='0':
                pool.append((int(b.get('frame')),t.get('id'),t.get('label'),b))
    for im in r.findall('image'):
        for j,b in enumerate(im):
            pool.append((int(im.get('id')),f'image-shape-{j}',b.get('label'),b))
    for frame,tid,label,b in rng.sample(pool,9):
        idx=len(samples)+1
        im=Image.open(base/'frames'/clip/f'{clip}_{frame+1:03}.jpg').convert('RGB')
        draw=ImageDraw.Draw(im)
        if b.tag=='box':
            x,y,X,Y=[float(b.get(k)) for k in ('xtl','ytl','xbr','ybr')]
            draw.rectangle((x,y,X,Y),outline='magenta',width=2)
            im=im.crop((int(x)-30,int(y)-30,int(X)+31,int(Y)+31))
        else:
            pts=[tuple(map(float,p.split(','))) for p in b.get('points').split(';')]
            draw.line(pts+([pts[0]] if b.tag=='polygon' else []),fill='magenta',width=4)
        im.thumbnail((245,130))
        if (idx-1)%9==0: sheet=Image.new('RGB',(735,450),'white')
        x=(idx-1)%3*245;y=((idx-1)%9)//3*150
        sheet.paste(im,(x,y));ImageDraw.Draw(sheet).text((x,y+130),f'{idx} {clip} f{frame+1} {label}',fill='black')
        if idx%9==0: sheet.save(report/f'qc_{idx}.jpg')
        samples.append(dict(sample_id=idx,clip_id=clip,frame=frame+1,track_id=tid,label=label,reviewer='Codex',result='',error_code='',severity='',evidence=f'evidence/qc_updated/qc_{((idx-1)//9+1)*9}.jpg',note=''))
with (report/'samples.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=samples[0]);w.writeheader();w.writerows(samples)
