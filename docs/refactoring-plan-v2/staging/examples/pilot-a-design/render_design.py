"""Static, synthetic design studies; no browser or user interaction. Python 3 + CairoSVG + Pillow."""
import json, sys, hashlib, html, subprocess
from pathlib import Path
from PIL import Image, ImageFont
import cairosvg

OUT=Path(sys.argv[1]); OUT.mkdir(parents=True,exist_ok=True)
WIDTHS=(320,390,768,1440)
DATA=[dict(id=f'TX-{i+1:03}',name=['장비 구매','서비스 이용','정기 정산','콘텐츠 제작','운영 비용'][i%5],day=29-i,amount=((i*7919+37000)%150000)+10000,state=['Cleared','Review','Cleared','Failed','Cleared'][i%5]) for i in range(20)]
DATA[7]['amount']=None
DATA[12]['amount']=0
PALETTES={'work':{'paper':'#F5F6F3','surface':'#FFFFFF','ink':'#172A30','muted':'#4B6268','line':'#D4DFDE','action':'#14584C','on':'#FFFFFF','review':'#824709','failed':'#A52D39'},'story':{'paper':'#F7F0E4','ink':'#233F3B','muted':'#4B655A','action':'#233F3B','on':'#FFF8EB','sun':'#E3AA67','mountain':'#527B70','snow':'#FFF8EB','deep':'#264A43','line':'#D5C6AD'}}
FONTS={'sans':'Lato','ko':'Noto Sans CJK KR','serif':'DejaVu Serif'}
FONTFILES={k:subprocess.check_output(['fc-match','-f','%{file}',v],text=True) for k,v in FONTS.items()}

def contrast(a,b):
    def lum(c):
        x=[int(c[i:i+2],16)/255 for i in (1,3,5)]
        return sum(v*w for v,w in zip([v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in x],[.2126,.7152,.0722]))
    x,y=sorted([lum(a),lum(b)]); return (y+.05)/(x+.05)

class Canvas:
    def __init__(self,w,h,p): self.w=w;self.h=h;self.p=p;self.parts=[];self.text=[];self.ids=[];self.rect(0,0,w,h,'paper')
    def col(self,c): return self.p.get(c,c)
    def rect(self,x,y,w,h,c,r=0): self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{self.col(c)}"/>')
    def line(self,x,y,x2,y2,c='line'): self.parts.append(f'<path d="M{x} {y}L{x2} {y2}" stroke="{self.col(c)}" fill="none"/>')
    def path(self,d,c): self.parts.append(f'<path d="{d}" fill="{self.col(c)}"/>')
    def circle(self,x,y,r,c): self.parts.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{self.col(c)}"/>')
    def t(self,x,y,s,size=16,c='ink',font='sans',anchor='start',weight=400,limit=None):
        f=ImageFont.truetype(FONTFILES[font],size); length=f.getlength(s); left=x-length if anchor=='end' else x
        assert left>=-1 and left+length<=self.w+1 and 0<y<=self.h,(s,self.w,left,length,y)
        if limit is not None: assert length<=limit,(s,length,limit)
        self.text.append({'text':s,'x':x,'y':y,'size':size,'approx_width':round(length,2),'font':font,'limit':limit})
        self.parts.append(f'<text x="{x}" y="{y}" font-family="{FONTS[font]}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{self.col(c)}">{html.escape(s)}</text>')
    def write(self,name):
        svg=OUT/(name+'.svg');png=OUT/(name+'.png');svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">'+''.join(self.parts)+'</svg>\n');cairosvg.svg2png(url=str(svg),write_to=str(png));im=Image.open(png);assert im.size==(self.w,self.h)
        return {'name':name,'dimensions':list(im.size),'text_checks':len(self.text),'record_ids':self.ids,'png_sha256':hashlib.sha256(png.read_bytes()).hexdigest(),'svg_sha256':hashlib.sha256(svg.read_bytes()).hexdigest()}

def work(w):
    narrow=w<600; m=18 if narrow else (36 if w<1000 else 150); rh=76 if narrow else 39; top=245 if narrow else 250; h=top+20*rh+90; c=Canvas(w,h,PALETTES['work']); end=w-m
    c.t(m,31,'FIELDWORK / OPERATIONS',12,'action',weight=700);c.t(end,31,'DEC 2026',12,'muted',anchor='end');c.line(m,45,end,45)
    c.t(m,87,'Transaction ledger',30 if narrow else 43,weight=700);c.t(m,112 if narrow else 120,'20 synthetic records · 10–29 Dec',14,'muted')
    known=[x['amount'] for x in DATA if x['amount'] is not None]; total=sum(known)
    c.t(m,145 if narrow else 156,'KNOWN AMOUNT / KRW',11,'muted',weight=700);c.t(m,178 if narrow else 199,f'{total:,}',32 if narrow else 42,weight=700)
    c.t(end,148 if narrow else 156,'Needs attention',12,'muted',anchor='end');c.t(end,177 if narrow else 199,'8 records',20 if narrow else 32,'review',anchor='end',weight=700)
    c.t(m,207 if narrow else 225,'19 amounts known · 1 missing',12,'muted');c.t(end,207 if narrow else 225,'4 review · 4 failed',12,'muted',anchor='end');c.line(m,220 if narrow else 234,end,220 if narrow else 234)
    if not narrow:
        cols=[m,m+90,m+int((end-m)*.4),end-138,end];c.t(cols[0],top,'ID',12,'muted');c.t(cols[1],top,'TRANSACTION',12,'muted');c.t(cols[2],top,'DATE',12,'muted');c.t(cols[3],top,'AMOUNT / KRW',12,'muted',anchor='end');c.t(cols[4],top,'STATE',12,'muted',anchor='end');top+=12
    else: c.t(m,top,'ALL RECORDS / KRW',12,'muted',weight=700);top+=10
    for i,d in enumerate(DATA):
        y=top+i*rh;amount='Unknown' if d['amount'] is None else f"{d['amount']:,}"; color={'Cleared':'action','Review':'review','Failed':'failed'}[d['state']]
        c.ids.append(d['id']);c.line(m,y,end,y)
        if narrow:
            c.t(m,y+22,d['name'],15,font='ko',limit=130);c.t(end,y+22,amount,18 if d['amount'] is not None else 15,'ink' if d['amount'] is not None else 'muted',anchor='end',weight=700,limit=115)
            c.t(m,y+47,d['id']+f" · Dec {d['day']:02}",12,'muted',limit=150);c.t(end,y+47,d['state'],13,color,anchor='end',weight=700)
        else:
            c.t(cols[0],y+25,d['id'],13,'muted');c.t(cols[1],y+25,d['name'],15,font='ko',limit=150);c.t(cols[2],y+25,f"Dec {d['day']:02}",14,'muted');c.t(cols[3],y+25,amount,16,'ink' if d['amount'] is not None else 'muted',anchor='end',weight=700,limit=120);c.t(cols[4],y+25,d['state'],13,color,anchor='end',weight=700)
    c.line(m,top+20*rh,end,top+20*rh);c.t(m,top+20*rh+26,'Unknown is not zero. Static specimen.',12,'muted');assert c.ids==[d['id'] for d in DATA]
    return c.write(f'work-{w}')

def story(w):
    narrow=w<800;m=22 if w<600 else 56;h=875 if w<600 else 940 if narrow else 810;c=Canvas(w,h,PALETTES['story']);end=w-m
    c.t(m,38,'SOLSTICE / NOTES',13,weight=700);c.t(end,38,'WINTER EDITION',11,'muted',anchor='end');c.line(m,54,end,54)
    if narrow: x=m;y=87;aw=w-2*m;ah=280 if w<600 else 310;tx=m;ty=y+ah+56
    else: x=int(w*.49);y=110;aw=end-x;ah=500;tx=m;ty=182
    c.rect(x,y,aw,ah,'mountain'); c.circle(x+aw*.72,y+ah*.28,ah*.12,'sun')
    c.path(f'M{x} {y+ah*.72}L{x+aw*.27} {y+ah*.17}L{x+aw*.58} {y+ah*.72}Z','deep');c.path(f'M{x+aw*.12} {y+ah*.72}L{x+aw*.27} {y+ah*.17}L{x+aw*.38} {y+ah*.48}L{x+aw*.31} {y+ah*.43}L{x+aw*.25} {y+ah*.51}Z','snow')
    c.path(f'M{x+aw*.36} {y+ah*.78}L{x+aw*.65} {y+ah*.35}L{x+aw} {y+ah*.76}L{x+aw} {y+ah}L{x} {y+ah}Z','deep');c.path(f'M{x} {y+ah*.83}Q{x+aw*.48} {y+ah*.69} {x+aw} {y+ah*.88}L{x+aw} {y+ah}L{x} {y+ah}Z','snow')
    cw=aw*.31;ch=ah*.26;cx=x+aw*.36;cy=y+ah*.56;c.rect(cx,cy,cw,ch,'paper',3);c.line(cx+cw*.14,cy+ch*.25,cx+cw*.82,cy+ch*.25,'line');c.line(cx+cw*.14,cy+ch*.42,cx+cw*.7,cy+ch*.42,'line');c.circle(cx+cw*.78,cy+ch*.74,5,'sun')
    size=34 if w<600 else 49 if narrow else 62;step=int(size*1.16);c.t(tx,ty,'Keep a little',size,font='serif');c.t(tx,ty+step,'winter.',size,font='serif');c.t(tx,ty+step+42,'Make a note for a quieter day.',15,'muted');c.t(tx,ty+step+65,'Write it, keep it, or share when ready.',14,'muted',limit=w-2*m if narrow else x-m-18)
    by=ty+step+93;c.rect(tx,by,192,48,'action',4);c.t(tx+18,by+30,'Start a winter note',15,'on',weight=700);c.t(tx,by+72,'Private until you choose to share.',12,'muted')
    sy=by+111 if narrow else 682;c.line(m,sy,end,sy);items=[('01','Write a thought','One line is enough.'),('02','Make it yours','Give the note a setting.'),('03','Keep or share','You decide who sees it.')]
    for i,(n,label,detail) in enumerate(items):
        px=m if narrow else m+i*(end-m)/3;py=sy+31+i*56 if narrow else sy+43;c.t(px,py,n,12,'muted');c.t(px+38,py,label,18,font='serif');c.t(px+38,py+21,detail,12,'muted')
    c.t(m,h-25,'Fictional service · visual study only',11,'muted');return c.write(f'story-{w}')

checks=[]
for name,p in PALETTES.items():
    pairs=[('ink','paper'),('muted','paper'),('on','action')]+([('review','paper'),('failed','paper'),('action','paper')] if name=='work' else [])
    for a,b in pairs:
        ratio=contrast(p[a],p[b]);assert ratio>=4.5,(name,a,b,ratio);checks.append({'theme':name,'pair':[a,b],'ratio':round(ratio,3)})
results=[fn(w) for w in WIDTHS for fn in (work,story)]
report={'scope':'static SVG specimens; text bounds approximated by regular font metrics; no browser, interaction, actual accessibility or user study','rows':DATA,'known_amount':sum(x['amount'] for x in DATA if x['amount'] is not None),'state_counts':{s:sum(x['state']==s for x in DATA) for s in ['Cleared','Review','Failed']},'contrast':checks,'renders':results,'versions':{'cairosvg':cairosvg.__version__,'pillow':Image.__version__}}
(OUT/'result.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k!='rows'},ensure_ascii=False,indent=2))
