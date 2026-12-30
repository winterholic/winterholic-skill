"""Local synthetic SDK, language runtime and tensor inference pilot; no network or mobile device."""
import json, subprocess, sys, tempfile, hashlib
from pathlib import Path
import torch

out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
checks=[]; detail={}
def check(name,actual,expected):
    assert actual==expected,(name,actual,expected)
    checks.append(dict(id=name,actual=actual,expected=expected))
def cmd(args,cwd=None,ok=True):
    p=subprocess.run(args,cwd=cwd,text=True,capture_output=True,timeout=120)
    if ok and p.returncode:raise RuntimeError((args,p.returncode,p.stdout,p.stderr))
    return p
with tempfile.TemporaryDirectory(prefix='sdk-native-') as tmp:
    root=Path(tmp); packages={}
    for version,code in [('1.0.0','exports.list=()=>[1,2,3,4];'),('1.1.0','exports.list=()=>[1,2];'),('1.2.0','exports.list=(options={})=>options.limit===undefined?[1,2,3,4]:[1,2,3,4].slice(0,options.limit);')]:
        d=root/version;d.mkdir();(d/'package.json').write_text(json.dumps({'name':'pilot-local-sdk','version':version,'main':'index.cjs','files':['index.cjs']}));(d/'index.cjs').write_text(code+'\n')
        p=cmd(['npm','pack','--offline','--ignore-scripts','--json'],d);tgz=d/json.loads(p.stdout)[0]['filename'];packages[version]=tgz
    old="const assert=require('node:assert/strict');assert.deepEqual(require('pilot-local-sdk').list(),[1,2,3,4]);console.log('old consumer OK');"
    new="const assert=require('node:assert/strict');const s=require('pilot-local-sdk');assert.deepEqual(s.list({limit:2}),[1,2]);assert.deepEqual(s.list(),[1,2,3,4]);console.log('new consumer OK');"
    results=[]
    for version,tgz in packages.items():
        d=root/('consumer-'+version);d.mkdir();(d/'package.json').write_text('{"name":"consumer","version":"1.0.0","private":true}');(d/'old.cjs').write_text(old);(d/'new.cjs').write_text(new)
        cmd(['npm','install','--offline','--ignore-scripts','--no-audit','--no-fund',str(tgz)],d)
        installed=json.loads((d/'node_modules/pilot-local-sdk/package.json').read_text())['version'];check('installed-'+version,installed,version)
        a=cmd(['node','old.cjs'],d,ok=False);b=cmd(['node','new.cjs'],d,ok=False)
        check('old-consumer-'+version,a.returncode,1 if version=='1.1.0' else 0);check('new-consumer-'+version,b.returncode,0 if version=='1.2.0' else 1)
        results.append({'version':version,'tarball_sha256':hashlib.sha256(tgz.read_bytes()).hexdigest(),'old_exit':a.returncode,'new_exit':b.returncode,'old_stderr':a.stderr,'new_stderr':b.stderr})
    detail['sdk']=results
    swift=root/'Race.swift';swift.write_text('''import Foundation
actor Store {
    var result = "none"
    var generation = 0
    var waiting: CheckedContinuation<Void, Never>?
    func refresh(_ value: String, slow: Bool, guarded: Bool) async {
        generation += 1
        let id = generation
        if slow { await withCheckedContinuation { waiting = $0 } }
        if !guarded || id == generation { result = value }
    }
    func ready() -> Bool { waiting != nil }
    func release() { waiting?.resume(); waiting = nil }
    func read() -> String { result }
}
@main struct Main {
    static func trial(_ guarded: Bool) async -> String {
        let s = Store()
        let old = Task { await s.refresh("A", slow: true, guarded: guarded) }
        while !(await s.ready()) { await Task.yield() }
        await s.refresh("B", slow: false, guarded: guarded)
        await s.release()
        await old.value
        return await s.read()
    }
    static func main() async { print(await trial(false)); print(await trial(true)) }
}
''');cmd(['swiftc','-swift-version','6','-parse-as-library',str(swift),'-o',str(root/'race')]);v=cmd([str(root/'race')]).stdout.splitlines();check('swift-actor-stale-result',v,['A','B']);detail['swift']=v
    kt=root/'Restore.kt';kt.write_text('''import java.io.File
fun main(args: Array<String>) {
    val f = File(args[1])
    if (args[0] == "save") { f.writeText("accountA|item2"); return }
    val (account, id) = f.readText().split("|")
    val current = args[2]
    val ids = args.drop(3)
    println(if (account != current || id !in ids) "NONE" else id)
}
''');jar=root/'restore.jar';cmd(['kotlinc',str(kt),'-include-runtime','-d',str(jar)]);state=root/'state';cmd(['java','-jar',str(jar),'save',str(state)])
    for name,account,ids,expected in [('restored','accountA',['item1','item2'],'item2'),('removed','accountA',['item1'],'NONE'),('account-changed','accountB',['item2'],'NONE')]:
        v=cmd(['java','-jar',str(jar),'restore',str(state),account,*ids]).stdout.strip();check('jvm-'+name,v,expected)
    detail['jvm_saved_bytes']=state.stat().st_size
# Actual tensor computations, synthetic untrained single-head causal attention.
torch.set_num_threads(1);torch.manual_seed(19)
with torch.inference_mode():
    x=torch.randn(1,32,16);w=[torch.randn(16,16)/4 for _ in range(3)];q,k,v=[x@a for a in w];mask=torch.ones(32,32,dtype=torch.bool).tril()
    full=(q@k.transpose(-1,-2)/4).masked_fill(~mask,float('-inf')).softmax(-1)@v
    cache_k=k[:,:0,:];cache_v=v[:,:0,:];parts=[]
    for i in range(32):
        cache_k=torch.cat((cache_k,k[:,i:i+1]),1);cache_v=torch.cat((cache_v,v[:,i:i+1]),1)
        parts.append((q[:,i:i+1]@cache_k.transpose(-1,-2)/4).softmax(-1)@cache_v)
    incremental=torch.cat(parts,1);err=(full-incremental).abs().max().item();check('cached-attention-equivalence',err<1e-5,True)
    cache_bytes=sum(t.numel()*t.element_size() for t in (cache_k,cache_v));check('kv-storage-bytes',cache_bytes,4096)
    scale=k.abs().max()/127;k8=(k/scale).round().clamp(-127,127).to(torch.int8);scalev=v.abs().max()/127;v8=(v/scalev).round().clamp(-127,127).to(torch.int8)
    approx=(q@(k8.float()*scale).transpose(-1,-2)/4).masked_fill(~mask,float('-inf')).softmax(-1)@(v8.float()*scalev)
    error=(full-approx).abs().max().item();check('int8-not-exact',error>0,True);check('int8-payload-plus-scales',k8.numel()+v8.numel()+scale.element_size()+scalev.element_size(),1032)
    detail['attention']={'max_cached_error':err,'max_quantized_error':error,'fp32_cache_tensor_bytes':cache_bytes,'int8_payload_and_scale_bytes':1032,'tokens':32,'head_dim':16,'scope':'Untrained synthetic attention only; no actual LLM, optimized kernel, peak RSS or mobile benchmark.'}
report={'checks':checks,'detail':detail,'versions':{'node':cmd(['node','--version']).stdout.strip(),'npm':cmd(['npm','--version']).stdout.strip(),'swift':cmd(['swift','--version']).stdout.strip(),'kotlin':cmd(['kotlinc','-version']).stderr.strip(),'torch':torch.__version__},'limits':['No iOS/Android SDK, UI or device execution; Swift Linux and JVM console only.','Local npm packages are artificial and not published; no ABI or real external consumer test.','Tensor cache payload is not peak memory, inference speed or model quality.','No independent A/B/C or acceptance.']}
(out/'result.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
