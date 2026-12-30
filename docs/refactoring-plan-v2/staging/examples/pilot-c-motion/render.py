"""Original animated motion study, synthetic copy and sound; no external assets."""
import json, math, sys, wave, subprocess, hashlib
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np
OUT=Path(sys.argv[1]); OUT.mkdir(parents=True,exist_ok=True)
FPS=24; SR=48000
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
P={'paper':'#f6eee0','ink':'#233f3b','muted':'#4b655a','blue':'#719990','deep':'#365c54','sun':'#e2a968','snow':'#fff8ec'}
PLANS={'short':[(0,4,'hook','Keep a little winter.'),(4,9,'write','Write a thought.'),(9,15,'reveal','Make it a keepsake.'),(15,20,'close','Keep it, or share.')], 'long':[(0,7,'hook','A quieter place for your thoughts.'),(7,17,'write','Start with one line.'),(17,26,'style','Choose a setting.'),(26,36,'reveal','See your note become a keepsake.'),(36,44,'privacy','Private until you choose to share.'),(44,50,'close','Keep it, or share.')]}
FONTS={}
def font(n,serif=False):
    k=(n,serif)
    if k not in FONTS:FONTS[k]=ImageFont.truetype(SERIF if serif else FONT,n)
    return FONTS[k]
def smooth(x):
    x=max(0,min(1,x));return x*x*(3-2*x)
def text(d,xy,s,n,fill='ink',serif=False):
    d.text(xy,s,font=font(n,serif),fill=P[fill],anchor='mm')
def wrap(d,s,n,maxw,serif=False):
    lines=[];line=''
    for word in s.split():
        candidate=(line+' '+word).strip()
        if line and d.textlength(candidate,font=font(n,serif))>maxw:lines.append(line);line=word
        else:line=candidate
    if line:lines.append(line)
    assert all(d.textlength(x,font=font(n,serif))<=maxw for x in lines)
    return lines
def frame(w,h,shot,t):
    start,end,kind,copy=shot;u=(t-start)/(end-start);e=smooth(u*2);im=Image.new('RGB',(w,h),P['paper']);d=ImageDraw.Draw(im)
    tall=h>w;cx=w*.5 if tall else w*.73;cy=h*.44 if tall else h*.49;aw=w*.82 if tall else w*.46;ah=h*.40 if tall else h*.69
    x=cx-aw/2;y=cy-ah/2;X=x+aw;Y=y+ah
    scene='deep' if kind=='style' and u<.34 else 'sun' if kind=='style' and u<.67 else 'blue'
    d.rectangle((x,y,X,Y),fill=P[scene]);sunx=x+aw*(.72-.06*u);suny=y+ah*.22;rad=ah*.10
    d.ellipse((sunx-rad,suny-rad,sunx+rad,suny+rad),fill=P['sun']);d.polygon([(x,y+ah*.75),(x+aw*.31,y+ah*.13),(x+aw*.67,y+ah*.75)],fill=P['deep']);d.polygon([(x+aw*.20,y+ah*.36),(x+aw*.31,y+ah*.13),(x+aw*.42,y+ah*.39),(x+aw*.31,y+ah*.33)],fill=P['snow']);d.polygon([(x,y+ah*.83),(x+aw*.58,y+ah*.70),(X,y+ah*.84),(X,Y),(x,Y)],fill=P['snow'])
    cw=aw*(.84 if kind=='write' else .56+.16*e if kind=='reveal' else .56);ch=ah*(.69 if kind=='write' else .49+.12*e if kind=='reveal' else .49);cardx=cx-cw/2;cardy=cy-ch/2+ah*.12*(1-e)
    if kind=='hook':cardy+=ah*.20*(1-e)
    d.rounded_rectangle((cardx+4,cardy+5,cardx+cw+4,cardy+ch+5),radius=5,fill=P['deep']);d.rounded_rectangle((cardx,cardy,cardx+cw,cardy+ch),radius=5,fill=P['paper'])
    if kind=='write':
        phrase='Today felt still.';n=int(len(phrase)*smooth(u*1.5));text(d,(cx,cardy+ch*.18),'YOUR THOUGHT',max(10,int(cw*.05)),'muted');text(d,(cx,cardy+ch*.46),phrase[:n],max(10,int(cw*.085)),serif=True)
        d.line((cardx+cw*.12,cardy+ch*.6,cardx+cw*.88,cardy+ch*.6),fill=P['muted'])
        if int(t*3)%2==0:d.line((cx,cardy+ch*.69,cx,cardy+ch*.82),fill=P['ink'],width=2)
    elif kind=='style':
        for i,c in enumerate(['blue','sun','deep']):
            r=cw*.10;px=cx+(i-1)*cw*.28;py=cardy+ch*.48;d.ellipse((px-r,py-r,px+r,py+r),fill=P[c]);
            if i==min(2,int(u*3)):d.ellipse((px-r-3,py-r-3,px+r+3,py+r+3),outline=P['ink'],width=2)
    else:
        text(d,(cx,cardy+ch*.35),'Winter note',max(10,int(cw*.105)),serif=True);d.line((cardx+cw*.17,cardy+ch*.57,cardx+cw*.83,cardy+ch*.57),fill=P['muted'],width=1);text(d,(cx,cardy+ch*.76),'Today felt still.',max(9,int(cw*.075)))
    if kind in ('privacy','close'):
        text(d,(cx,Y-ah*.08),'PRIVATE NOTE',max(10,int(aw*.043)))
    tx=w/2 if tall else w*.25;ty=h*.70 if tall else h*.38;n=26 if tall else 25;lines=wrap(d,copy,n,w*.86 if tall else w*.43,True)
    for i,line in enumerate(lines):text(d,(tx,ty+i*(n+7)),line,n,serif=True)
    if kind=='close':
        yy=ty+len(lines)*(n+7)+20;d.rounded_rectangle((tx-82,yy-15,tx+82,yy+15),radius=4,fill=P['ink']);text(d,(tx,yy),'Start a note',13,'snow')
    text(d,(w/2 if tall else w*.25,h*.075),'SOLSTICE / NOTES',13);text(d,(w/2 if tall else w*.25,h*.94),'Fictional motion study',11,'muted')
    return im

def audio(plan,duration):
    t=np.arange(duration*SR)/SR;bed=.026*np.sin(2*np.pi*110*t)*(.7+.3*np.sin(2*np.pi*.18*t));cue=np.zeros_like(t);events=[]
    for i,(start,end,kind,_) in enumerate(plan):
        at=start+.35;n=int(.5*SR);x=np.arange(n)/SR;env=np.minimum(1,x/.015)*np.exp(-x*8)*np.minimum(1,(.5-x)/.04);sig=.15*np.sin(2*np.pi*(440+110*(i%3))*x)*env;k=round(at*SR);cue[k:k+n]+=sig;events.append({'shot':kind,'time':at,'sample':k})
    # Duck bed around discrete cues; this is not a speech or music mix benchmark.
    gain=np.ones_like(t)
    for ev in events:
        x=t-ev['time'];gain=np.minimum(gain,1-.65*np.maximum(0,np.minimum(np.minimum((x+.08)/.08,(.65-x)/.15),1)))
    mix=bed*gain+cue;assert np.max(np.abs(mix))<1
    def save(name,a):
        with wave.open(str(OUT/name),'wb') as f:f.setparams((1,2,SR,len(a),'NONE','not compressed'));f.writeframes((a*32767).astype('<i2').tobytes())
    return mix,bed,cue,gain,events,save

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
report={}
for name,plan in PLANS.items():
    w,h=(360,640) if name=='short' else (640,360);duration=plan[-1][1];assert plan[0][0]==0 and all(a[1]==b[0] for a,b in zip(plan,plan[1:]));mix,bed,cue,gain,events,save=audio(plan,duration)
    save(name+'-mix.wav',mix);save(name+'-bed.wav',bed);save(name+'-cues.wav',cue)
    target=OUT/(name+'.mp4');p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(FPS),'-i','-','-i',str(OUT/(name+'-mix.wav')),'-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',str(target)],stdin=subprocess.PIPE)
    motion=[];samples=[]
    for shot in plan:
        a,b,kind,_=shot;f1=np.asarray(frame(w,h,shot,a+.25),dtype=np.int16);f2=np.asarray(frame(w,h,shot,b-.25),dtype=np.int16);mad=float(np.mean(np.abs(f1-f2)));assert mad>.05;motion.append({'shot':kind,'mean_abs_rgb_change':round(mad,3)})
        im=frame(w,h,shot,(a+b)/2);im.save(OUT/f'{name}-{kind}.png');samples.append({'shot':kind,'time':(a+b)/2})
        for k in range(a*FPS,b*FPS):p.stdin.write(frame(w,h,shot,k/FPS).tobytes())
    p.stdin.close();assert p.wait()==0
    probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(target)]));v=next(s for s in probe['streams'] if s['codec_type']=='video');a=next(s for s in probe['streams'] if s['codec_type']=='audio');assert int(v['nb_frames'])==duration*FPS and int(a['sample_rate'])==SR and abs(float(probe['format']['duration'])-duration)<.05
    report[name]={'width':w,'height':h,'duration':duration,'frames':int(v['nb_frames']),'audio_rate':int(a['sample_rate']),'sample_peak':float(np.max(np.abs(mix))),'minimum_bed_gain':float(gain.min()),'cues':events,'motion':motion,'midpoints':samples,'sha256':sha(target),'wav_sha256':sha(OUT/(name+'-mix.wav'))}
(OUT/'result.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
