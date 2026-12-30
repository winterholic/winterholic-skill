"""Render the existing synthetic timeline as silent, static-shot animatics.
Not a production film or motion/voice quality benchmark. Requires Pillow,
CairoSVG, ffmpeg, ffprobe, and a local font. No external assets or network.
Usage: python render_creative_evidence.py SOURCE_DIR OUTPUT_DIR FONT_PATH
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import cairosvg

source, out, font_path = map(Path, sys.argv[1:4])
out.mkdir(parents=True, exist_ok=True)
W, H, FPS = 720, 480, 24

def font(n):
    return ImageFont.truetype(str(font_path), n)

def run(args):
    return subprocess.run(args, check=True, capture_output=True, text=True).stdout

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def frame(shot, index, count, variant):
    ident, start, end, kind, facts, copy, transition = shot
    im = Image.new('RGB', (W, H), '#e9eee7')
    d = ImageDraw.Draw(im)
    d.text((30, 19), f'NOTE STUDY / {variant.upper()} / {index+1:02d}', font=font(17), fill='#34534a')
    d.rounded_rectangle((34, 58, 686, 361), radius=12, fill='#fbf8ef', outline='#a4b9ac', width=2)
    if kind in ('context', 'result', 'preview'):
        d.ellipse((478, 91, 566, 179), fill='#d5ae75')
        d.polygon([(140, 285), (264, 119), (398, 286)], fill='#7c9a91')
        d.polygon([(247, 285), (398, 147), (590, 285)], fill='#375b51')
        d.rounded_rectangle((267, 208, 453, 322), radius=8, fill='#fff9e8')
        d.text((286, 229), 'Winter note', font=font(23), fill='#28473d')
        d.text((286, 268), 'For a quiet day', font=font(17), fill='#28473d')
    elif kind == 'write':
        d.text((78, 86), 'Your note', font=font(28), fill='#28473d')
        d.rounded_rectangle((78, 136, 640, 289), radius=6, outline='#8da79b', width=2)
        d.text((96, 155), 'For a quiet day', font=font(23), fill='#28473d')
        d.line((263, 158, 263, 182), fill='#28473d', width=2)
        d.rounded_rectangle((473, 303, 640, 342), radius=6, fill='#375b51')
        d.text((492, 312), 'Preview', font=font(18), fill='white')
    else:
        d.text((78, 88), 'Who can see this?', font=font(28), fill='#28473d')
        d.rounded_rectangle((78, 151, 641, 221), radius=6, fill='#d9e6dc')
        d.ellipse((93, 173, 113, 193), fill='#375b51')
        d.text((130, 168), 'Private', font=font(26), fill='#28473d')
        d.rounded_rectangle((78, 243, 641, 313), radius=6, outline='#8da79b', width=2)
        d.ellipse((93, 266, 113, 286), outline='#375b51', width=2)
        d.text((130, 261), 'Share when ready', font=font(26), fill='#28473d')
    if copy:
        f = font(25)
        assert d.textlength(copy, font=f) <= W - 60, copy
        d.text((30, 381), copy, font=f, fill='#243c35')
    d.text((30, 443), f'{start:02d}s - {end:02d}s / {transition} / silent animatic', font=font(15), fill='#4c6259')
    d.rectangle((30, 431, 690, 434), fill='#c1d0c4')
    d.rectangle((30, 431, 30 + int(660*(index+1)/count), 434), fill='#375b51')
    return im

report = {'scope': 'silent static-shot animatic; not full video, motion or accessibility quality', 'video': []}
timeline = json.loads((source/'creative-timeline.json').read_text())
for v in timeline['versions']:
    previous = 0
    facts = set()
    shots = []
    for i, s in enumerate(v['shots']):
        assert s[1] == previous and s[2] > s[1]
        previous = s[2]
        facts.update(s[4])
        p = out / (v['id'] + '-' + s[0] + '.png')
        frame(s, i, len(v['shots']), v['id']).save(p)
        shots.append((s, p))
    assert previous == v['duration'] and set(timeline['facts']) <= facts
    # Stream exact repeated RGB frames: no concat demuxer rounding at cut boundaries.
    movie = out / (v['id'] + '.mp4')
    cmd = ['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-preset','veryfast',str(movie)]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as process:
        for s, p in shots:
            pixels = Image.open(p).convert('RGB').tobytes()
            for _ in range((s[2]-s[1])*FPS):
                process.stdin.write(pixels)
        process.stdin.close()
        assert process.wait() == 0
    info = json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(movie)]))
    stream = info['streams'][0]
    assert len(info['streams']) == 1 and stream['codec_type'] == 'video'
    assert int(stream['nb_frames']) == v['duration']*FPS
    assert abs(float(info['format']['duration'])-v['duration']) < .01
    # Decode at each shot midpoint; compare the frame against the intended image.
    import numpy as np
    deltas = []
    for s, p in shots:
        mid = (s[1]+s[2])/2
        decoded = subprocess.check_output(['ffmpeg','-v','error','-ss',str(mid),'-i',str(movie),'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'])
        actual = np.frombuffer(decoded, dtype=np.uint8).reshape(H,W,3).astype(float)
        target = np.array(Image.open(p).convert('RGB'), dtype=float)
        delta = float(np.abs(actual-target).mean())
        assert delta < 8, (s[0],delta)
        deltas.append({'shot':s[0],'midpoint':mid,'mean_absolute_rgb_difference':round(delta,4)})
    report['video'].append({'id':v['id'],'duration':float(info['format']['duration']),'frames':int(stream['nb_frames']),'fps':FPS,'dimensions':[W,H],'audio':False,'facts':sorted(facts),'midpoint_checks':deltas,'sha256':sha(movie)})
    sheet = Image.new('RGB',(360*3,240*((len(shots)+2)//3)),'#e9eee7')
    for i,(_,p) in enumerate(shots):
        sheet.paste(Image.open(p).resize((360,240)),((i%3)*360,(i//3)*240))
    sheet.save(out/(v['id']+'-contact.png'))
svg = source/'silhouette-study.svg'
for width in (660,330,132):
    p = out / f'silhouette-{width}.png'
    cairosvg.svg2png(url=str(svg),write_to=str(p),output_width=width)
    with Image.open(p) as im:
        report.setdefault('svg',[]).append({'width':im.width,'height':im.height,'sha256':sha(p)})
(out/'render-result.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
