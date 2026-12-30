"""Read-only audit of retained synthetic pilot artifacts; no deployment or approval."""
import hashlib, json, subprocess, sys, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET
from datetime import date

ROOT=Path(sys.argv[1]); OUT=Path(sys.argv[2]); OUT.mkdir(parents=True,exist_ok=True)
checks=[]
def check(id,actual,expected):
    assert actual==expected,(id,actual,expected)
    checks.append({'id':id,'actual':actual,'expected':expected})
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text())
def git(p):return subprocess.check_output(['git','hash-object',str(p)],text=True).strip()
sources={'a':['render_design.py'],'b':['world.cjs','replay.cjs','index.html'],'c':['render.py'],'d':['learning.py'],'e':['pilot.py']}
blobs={n:{f:git(ROOT/f'pilot_{n}'/f) for f in fs} for n,fs in sources.items()}
# Expected hashes taken from the prior committed result manifests, not generated from these files.
expected={'a':{'render_design.py':'b191e9df62a6a23259cc71ad8aa14991a6227587'},'b':{'world.cjs':'a6682ce380c1f82086e0e627f9c0aa3319e5a48e','replay.cjs':'1e8445fb243ea6fca24a5cef5db310acda98300b','index.html':'2006a27e14ccbcbdc677c8dd876e59b87f92391e'},'c':{'render.py':'371fad6efa5fa85170d031f319fb67592695bc15'},'d':{'learning.py':'c270cb518adf88e068d707dd3a1c2449a6088a07'},'e':{'pilot.py':'7a1f0e70beb98c6588623720afac1c4cf677c378'}}
for n,fs in blobs.items():
    for f,h in fs.items():check('source-'+n+'-'+f,h,expected[n][f])
a=ROOT/'pilot_a/out'; ar=read(a/'result.json'); artifacts={}
for r in ar['renders']:
    for ext in ('svg','png'):
        f=a/(r['name']+'.'+ext);h=sha(f);check('a-'+f.name,h,r[ext+'_sha256']);artifacts['a/'+f.name]=h
check('a-eight-renders',len(ar['renders']),8)
b=ROOT/'pilot_b';br=read(b/'result.json');replay=read(b/'result.json')
for r in replay['frames']:
    f=b/'out'/(r['name']+'.svg');h=sha(f);check('b-'+f.name,h,r['sha256']);artifacts['b/'+f.name]=h
check('b-recorded-checks',len(br['checks']),14)
c=ROOT/'pilot_c/out';cr=read(c/'result.json');media={}
for n,duration,frames in [('short',20,480),('long',50,1200)]:
    r=cr[n]; f=c/(n+'.mp4');w=c/(n+'-mix.wav');check('c-'+n+'-mp4',sha(f),r['sha256']);check('c-'+n+'-wav',sha(w),r['wav_sha256']);artifacts['c/'+f.name]=sha(f);artifacts['c/'+w.name]=sha(w)
    p=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(f)])); v=next(s for s in p['streams'] if s['codec_type']=='video'); au=next(s for s in p['streams'] if s['codec_type']=='audio');check('c-'+n+'-frames',int(v['nb_frames']),frames);check('c-'+n+'-duration',round(float(p['format']['duration']),2),duration);check('c-'+n+'-rate',int(au['sample_rate']),48000)
    decode=subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(f),'-f','null','-'],capture_output=True);check('c-'+n+'-decode-exit',decode.returncode,0);media[n]={'video_codec':v['codec_name'],'audio_codec':au['codec_name'],'frames':frames,'duration':duration,'decode_exit':decode.returncode}
d=ROOT/'pilot_d/out';dr=read(d/'result.json');xml={};ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
for n,h in dr['files'].items():check('d-'+n,sha(d/n),h);artifacts['d/'+n]=h
for n,expected_sheets,expected_formulas in [('practice.xlsx',3,0),('solutions.xlsx',6,81)]:
    with zipfile.ZipFile(d/n) as z:
        check('d-'+n+'-zip',z.testzip(),None);sheets=[ET.fromstring(z.read(p)) for p in z.namelist() if p.startswith('xl/worksheets/sheet') and p.endswith('.xml')]; cells=[c for s in sheets for c in s.findall('.//s:c',ns)];formulas=[c for c in cells if c.find('s:f',ns) is not None];errors=[c for c in cells if c.attrib.get('t')=='e'];check('d-'+n+'-sheets',len(sheets),expected_sheets);check('d-'+n+'-formulas',len(formulas),expected_formulas);check('d-'+n+'-errors',len(errors),0);xml[n]={'sheets':len(sheets),'formulas':len(formulas),'errors':len(errors)}
e=read(ROOT/'pilot_e/out/result.json');check('e-recorded-checks',len(e['checks']),17);check('e-recorded-match',all(x['actual']==x['expected'] for x in e['checks']),True)
# Release policy fixture. Required IDs are frozen separately. PASS/FAIL only apply to same digest and scope.
def decide(required,observations,digest,scope,conditions=(),asof='2026-12-30'):
    if not required or len(set(required))!=len(required):return 'INSUFFICIENT_EVIDENCE'
    rows={};duplicates=set()
    for r in observations:
        if r.get('id') in rows:duplicates.add(r['id'])
        rows[r.get('id')]=r
    known_blocker=False;missing=[]
    for id in required:
        r=rows.get(id,{})
        if id in duplicates or r.get('digest')!=digest or r.get('scope')!=scope or not r.get('evidence') or r.get('fresh') is not True:missing.append(id);continue
        state=r.get('state')
        if state=='FAIL':known_blocker=True
        elif state=='PASS':pass
        elif state=='N/A' and r.get('reason') and r.get('independent_review') is True:pass
        else:missing.append(id)
    if known_blocker:return 'NO_GO'
    if missing:return 'INSUFFICIENT_EVIDENCE'
    for x in conditions:
        if not all(x.get(k) for k in ('scope','owner','mitigation','rollback','approval_ref','expires')) or x.get('scope')!=scope:return 'INSUFFICIENT_EVIDENCE'
        try:
            if date.fromisoformat(x['expires'])<date.fromisoformat(asof):return 'INSUFFICIENT_EVIDENCE'
        except (TypeError,ValueError):return 'INSUFFICIENT_EVIDENCE'
    return 'CONDITIONAL_GO' if conditions else 'GO'
R=['save','restore'];D='rc-demo';S='limited-web'
def row(id,state='PASS',**kw):return dict(id=id,state=state,digest=D,scope=S,evidence='fixture-receipt',fresh=True,**kw)
good=[row('save'),row('restore')];cond={'scope':S,'owner':'fixture-owner','mitigation':'bounded exposure','rollback':'stop pilot','approval_ref':'fictional-approval','expires':'2027-01-05'}
fixtures=[('all-required',R,good,[],'GO'),('empty-required',[],[],[],'INSUFFICIENT_EVIDENCE'),('missing-restore',R,good[:1],[],'INSUFFICIENT_EVIDENCE'),('known-fail-plus-missing',R,[row('save','FAIL')],[],'NO_GO'),('wrong-build',R,[good[0],{**good[1],'digest':'old'}],[],'INSUFFICIENT_EVIDENCE'),('wrong-surface',R,[good[0],{**good[1],'scope':'desktop-only'}],[],'INSUFFICIENT_EVIDENCE'),('stale-evidence',R,[good[0],{**good[1],'fresh':False}],[],'INSUFFICIENT_EVIDENCE'),('duplicate-contradiction',R,[*good,row('restore','FAIL')],[],'INSUFFICIENT_EVIDENCE'),('unjustified-na',R,[good[0],row('restore','N/A')],[],'INSUFFICIENT_EVIDENCE'),('reviewed-na',R,[good[0],row('restore','N/A',reason='feature absent',independent_review=True)],[],'GO'),('condition-approved',R,good,[cond],'CONDITIONAL_GO'),('condition-no-approval',R,good,[{**cond,'approval_ref':''}],'INSUFFICIENT_EVIDENCE'),('condition-expired',R,good,[{**cond,'expires':'2026-12-29'}],'INSUFFICIENT_EVIDENCE'),('condition-no-rollback',R,good,[{**cond,'rollback':''}],'INSUFFICIENT_EVIDENCE')]
for id,required,observations,conditions,want in fixtures:check('gate-'+id,decide(required,observations,D,S,conditions),want)
# Prior artifact evidence is narrower than each full product acceptance contract.
requirements={'A':['static-render','working-flow','accessibility','independent-quality'],'B':['scripted-movement','actual-play','device-performance','independent-quality'],'C':['encoded-media','listening-sync','comprehension','independent-quality'],'D':['generated-formulas','native-app','learner-transfer','independent-quality'],'E':['local-runtime','actual-model-device','external-consumer','independent-quality']}
judgments={k:decide(req,[dict(id=req[0],state='PASS',digest='pilot-'+k,scope='artifact-only',evidence='retained-artifact-receipt',fresh=True)],'pilot-'+k,'full-pilot') for k,req in requirements.items()}
check('full-pilots-not-accepted',judgments,{k:'INSUFFICIENT_EVIDENCE' for k in requirements})
report={'checks':checks,'source_blobs':blobs,'artifact_sha256':artifacts,'media':media,'xlsx':xml,'pilot_judgments':judgments,'limits':['Prior result hashes checked locally; no claim of independent source provenance.','No regeneration of A–E, no actual model/skill A/B/C, no actual release or authorization.','Gate is a toy policy, fresh and approval are supplied labels, not authenticated.','Ambiguous duplicate observations require review; this gate is not a production release controller.']}
(OUT/'result.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({'checks':len(checks),'artifacts':len(artifacts),'source_blobs':blobs,'media':media,'xlsx':xml,'pilot_judgments':judgments},indent=2))
