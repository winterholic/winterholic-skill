"""Original small shot/lighting/audio study. NumPy analytic sphere renderer, not a PBR engine."""
from pathlib import Path
import json, math, subprocess, wave
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent
W,H,FPS,SR = 320,180,24,48000
SHOTS = [(0,48,'establish'),(48,96,'approach'),(96,144,'discover')]
CUES = [(48,'approach'),(96,'discover')]

def unit(v):
    return v / np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-8)

def pose(frame):
    t=frame/FPS
    x=-.9+1.35*np.clip((t-2)/2,0,1)
    swing=.16*math.sin(2*math.pi*(t-2)*1.5) if 2<t<4 else 0
    return float(x),swing

def scene(frame):
    x,s=pose(frame)
    return [(np.array([x,.65,0]),.42,(.23,.48,.43),.45),
            (np.array([x,1.23,0]),.35,(.70,.78,.63),.35),
            (np.array([x-.12,1.28,.30]),.055,(.05,.08,.08),.25),
            (np.array([x+.12,1.28,.30]),.055,(.05,.08,.08),.25),
            (np.array([x-.20,.19,s]),.19,(.20,.36,.34),.6),
            (np.array([x+.20,.19,-s]),.19,(.20,.36,.34),.6),
            (np.array([1.25,.48,.1]),.35,(.92,.48,.12),.25)]

def render(frame,flat=False):
    shot=next(n for a,b,n in SHOTS if a<=frame<b)
    camera=np.array({'establish':[0,2.2,5.8],'approach':[0,1.65,4.1],'discover':[.75,1.55,3.2]}[shot])
    target=np.array([.2,.75,0]); forward=unit(target-camera)
    right=unit(np.cross(forward,[0,1,0])); up=np.cross(right,forward)
    xx,yy=np.meshgrid(np.linspace(-1,1,W)*W/H,np.linspace(1,-1,H))
    rays=unit(forward+right*xx[...,None]*.45+up*yy[...,None]*.45)
    sky=np.zeros((H,W,3))+[.06,.10,.14]
    depth=np.full((H,W),np.inf); color=sky.copy()
    light=unit(np.array([-.5,1,.65]))
    # Plane with a deliberate horizon and contact-shadow approximation.
    with np.errstate(divide='ignore',invalid='ignore'):
        dist=-camera[1]/rays[...,1]
    mask=(dist>0)&(rays[...,1]<-1e-6)
    safe=np.where(mask,dist,0); points=camera+rays*safe[...,None]
    shade=np.ones((H,W));
    if not flat:
        for center,r,_,_ in scene(frame):
            shade-=.19*np.exp(-((points[...,0]-center[0])**2+(points[...,2]-center[2])**2)/(r*r*1.4))
    floor=np.array([.19,.28,.29])*np.clip(shade,.35,1)[...,None]
    color[mask]=floor[mask]; depth[mask]=dist[mask]
    for center,r,base,rough in scene(frame):
        oc=camera-center; b=rays@oc; c=oc@oc-r*r; disc=b*b-c
        near=-b-np.sqrt(np.maximum(disc,0)); hit=(disc>=0)&(near>0)&(near<depth)
        if not hit.any(): continue
        normal=unit(camera+rays[hit]*near[hit,None]-center)
        diffuse=np.maximum(normal@light,0)
        half=unit(light-rays[hit]); spec=np.maximum(np.sum(normal*half,axis=-1),0)**(8+70*(1-rough))
        rgb=np.array(base)*(1 if flat else (.25+.75*diffuse[:,None]))
        if not flat: rgb=rgb+.16*spec[:,None]
        color[hit]=rgb; depth[hit]=near[hit]
    # Explicit display transfer; this is a simplified lighting model, not glTF BRDF.
    color=np.clip(color,0,1); srgb=np.where(color<=.0031308,12.92*color,1.055*color**(1/2.4)-.055)
    return np.uint8(np.clip(srgb*255,0,255))

def audio():
    n=SHOTS[-1][1]*SR//FPS; t=np.arange(n)/SR
    env=np.sin(np.pi*t/t[-1])**2
    bed=.045*env*(np.sin(2*np.pi*82*t)+.4*np.sin(2*np.pi*123*t))
    cue=np.zeros(n)
    for frame,name in CUES:
        start=frame*SR//FPS; k=np.arange(SR//2)/SR
        hz=330 if name=='approach' else 660
        tone=.13*np.sin(2*np.pi*hz*k)*np.sin(np.pi*k/.5)**2
        cue[start:start+len(k)]+=tone
    stereo=np.column_stack((bed+cue,bed*.8+cue))
    return stereo,bed,cue

def wav(path,arr):
    if arr.ndim==1: arr=arr[:,None]
    assert np.isfinite(arr).all() and np.max(np.abs(arr))<1
    with wave.open(str(path),'wb') as f:
        f.setnchannels(arr.shape[1]);f.setsampwidth(2);f.setframerate(SR)
        f.writeframes(np.round(arr*32767).astype('<i2').tobytes())

def main():
    out=ROOT/'output';out.mkdir(exist_ok=True)
    assert SHOTS[0][0]==0 and all(a[1]==b[0] for a,b in zip(SHOTS,SHOTS[1:]))
    assert all(a<b for a,b,_ in SHOTS) and SR%FPS==0
    frames=SHOTS[-1][1]; mix,bed,cue=audio()
    assert len(mix)==frames*SR//FPS and np.isfinite(mix).all()
    for f,_ in CUES:
        start=f*SR//FPS;assert np.max(np.abs(cue[start:start+SR//2]))>.05
        assert abs(cue[start])<1e-9
    for name,arr in [('mix',mix),('bed',bed),('cue',cue)]:wav(out/(name+'.wav'),arr)
    # Compare same geometry/camera under two shading choices.
    a,b=render(24,True),render(24,False);assert np.count_nonzero(np.any(a!=b,axis=-1))>1000
    Image.fromarray(np.concatenate((a,b),axis=1)).save(out/'lighting.png')
    stills=[]
    proc=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',str(out/'mix.wav'),'-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-shortest',str(out/'pilot.mp4')],stdin=subprocess.PIPE)
    for f in range(frames):
        img=render(f);assert img.shape==(H,W,3)
        if f in (24,72,120):stills.append(img)
        proc.stdin.write(img.tobytes())
    proc.stdin.close();assert proc.wait()==0
    Image.fromarray(np.concatenate(stills,axis=1)).save(out/'shots.png')
    probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(out/'pilot.mp4')]))
    v=next(s for s in probe['streams'] if s['codec_type']=='video');a=next(s for s in probe['streams'] if s['codec_type']=='audio')
    assert int(v['nb_frames'])==frames and v['avg_frame_rate']==f'{FPS}/1'
    assert abs(float(v['duration'])-float(a['duration']))<1/FPS
    assert a['sample_rate']==str(SR) and int(a['channels'])==2
    log=subprocess.run(['ffmpeg','-hide_banner','-i',str(out/'mix.wav'),'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,check=True).stderr
    summary=log[log.rfind('Summary:'):]; (out/'loudness.txt').write_text(summary)
    report={'frames':frames,'duration':frames/FPS,'sample_frames':len(mix),'sample_peak_dbfs':float(20*np.log10(np.max(np.abs(mix)))),'shots':SHOTS,'cues':CUES,'loudness_summary':summary}
    (out/'report.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
if __name__=='__main__':main()
