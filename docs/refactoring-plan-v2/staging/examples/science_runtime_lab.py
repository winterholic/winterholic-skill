"""Local synthetic lab: actual library, process, and runtime behavior, not skill A/B/C."""
import json, os, shutil, subprocess, tempfile, threading, http.client
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from importlib.metadata import version
import numpy as np
import pandas as pd
import cv2
from sklearn.model_selection import GroupKFold, StratifiedKFold, cross_val_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler

checks = []
observations = {}
def check(name, condition, actual=None):
    checks.append(dict(name=name, passed=bool(condition), actual=actual))
    if not condition:
        raise AssertionError(name)

def command(args, cwd=None):
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True, timeout=90).stdout.strip()

# Repeated measurements of the same entity. Labels are assigned independently
# of coordinates; a row-level holdout can memorize entity identity.
rng = np.random.default_rng(20261230)
centers = rng.normal(size=(60, 5)) * 10
labels = np.tile([0, 1], 30)
rng.shuffle(labels)
groups = np.repeat(np.arange(60), 8)
X = centers[groups] + rng.normal(scale=.002, size=(480, 5))
y = labels[groups]
row = list(StratifiedKFold(5, shuffle=True, random_state=11).split(X, y))
held = list(GroupKFold(5).split(X, y, groups))
overlap = lambda folds: [len(set(groups[a]) & set(groups[b])) for a, b in folds]
row_overlap, group_overlap = overlap(row), overlap(held)
row_scores = cross_val_score(KNeighborsClassifier(1), X, y, cv=row)
group_scores = cross_val_score(KNeighborsClassifier(1), X, y, cv=held)
check('row_split_has_entity_overlap', all(x > 0 for x in row_overlap), row_overlap)
check('group_split_no_entity_overlap', group_overlap == [0]*5, group_overlap)
check('row_score_optimistic_in_fixture', row_scores.mean() > group_scores.mean()+.2, [float(row_scores.mean()),float(group_scores.mean())])
observations['ml'] = dict(row_scores=row_scores.tolist(), group_scores=group_scores.tolist(), rows=len(X), entities=60, seed=20261230)
s = StandardScaler().fit([[0.],[2.]])
check('fit_train_only', s.transform([[100.]])[0,0] == 99., float(s.transform([[100.]])[0,0]))
check('heldout_fit_changes_transform', abs(StandardScaler().fit([[0.],[2.],[100.]]).transform([[100.]])[0,0]-99)>1)

# Actual dataframe behavior and pixel-coordinate transform.
a = pd.DataFrame({'id':[1,2], 'amount':[100,100]})
b = pd.DataFrame({'id':[1,1,2]})
check('merge_fanout', a.merge(b,on='id').amount.sum()==300, int(a.merge(b,on='id').amount.sum()))
try:
    a.merge(b,on='id',validate='one_to_one')
except pd.errors.MergeError:
    check('merge_cardinality_guard', True)
else:
    check('merge_cardinality_guard', False)
check('missing_not_zero', pd.Series([10,None,0]).mean()==5, 5)
img = np.zeros((40,80), np.uint8)
img[10:20,20:40] = 255
resized = cv2.resize(img,(40,20), interpolation=cv2.INTER_NEAREST)
yy,xx = np.where(resized==255)
box = [int(xx.min()),int(yy.min()),int(xx.max())+1,int(yy.max())+1]
check('resize_half_open_bbox', box==[10,5,20,10], box)

# Local readiness/liveness behavior, not Kubernetes implementation.
class Handler(BaseHTTPRequestHandler):
    ready = False
    def do_GET(self):
        status = 503 if self.path == '/ready' and not self.ready else 200
        self.send_response(status)
        self.end_headers()
        self.wfile.write(b'fixture')
    def log_message(self,*args): pass
try:
    server = ThreadingHTTPServer(('127.0.0.1',0),Handler)
except OSError as exc:
    observations['local_http'] = dict(status='NOT_RUN', reason=str(exc))
else:
    thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
    def get(path):
        c=http.client.HTTPConnection('127.0.0.1',server.server_port,timeout=3)
        try:
            c.request('GET',path); r=c.getresponse();r.read();return r.status
        finally:c.close()
    try:
        check('live_while_not_ready', get('/live')==200)
        check('readiness_rejects_unavailable', get('/ready')==503)
        Handler.ready=True
        check('readiness_recovers', get('/ready')==200)
        observations['local_http']=dict(status='PASS')
    finally:
        server.shutdown();server.server_close();thread.join(timeout=3)

# Real runtimes in a temporary directory. No packages downloaded.
with tempfile.TemporaryDirectory(prefix='skill-runtime-') as tmp:
    p=Path(tmp)
    if shutil.which('javac') and shutil.which('java'):
        (p/'Lab.java').write_text('''import java.math.BigDecimal;
import java.util.concurrent.*;
public class Lab {
 public static void main(String[] args) throws Exception {
  if (new BigDecimal("1.015").setScale(2, java.math.RoundingMode.HALF_UP).compareTo(new BigDecimal("1.02")) != 0) throw new AssertionError();
  try (var pool = Executors.newFixedThreadPool(2)) {
   var gate = new CountDownLatch(1);
   var job = pool.submit(() -> { gate.await(); return 7; });
   var failed = pool.submit(() -> { throw new IllegalStateException("fixture"); });
   try { failed.get(); throw new AssertionError(); } catch (ExecutionException expected) { if (!(expected.getCause() instanceof IllegalStateException)) throw expected; }
   if (job.isDone()) throw new AssertionError();
   gate.countDown(); if (job.get() != 7) throw new AssertionError();
  }
  System.out.println("java_decimal_and_independent_future PASS");
 }
}''')
        command(['javac','Lab.java'],tmp)
        out=command(['java','Lab'],tmp)
        check('java_compiled_runtime',out=='java_decimal_and_independent_future PASS',out)
    else: observations['java']='NOT_RUN: missing runtime'
    if shutil.which('node'):
        out=command(['node','-e', '''const assert=require('node:assert/strict');
(async()=>{let release,done=false;const s=new Promise(r=>release=r).then(()=>done=true);
await assert.rejects(Promise.all([Promise.reject(Error('fixture')),s]),/fixture/);
assert.equal(done,false);release();await s;assert.equal(done,true);
assert.equal(Number.isSafeInteger(Number.MAX_SAFE_INTEGER+1),false);
console.log('node_promise_and_integer PASS')})().catch(e=>{console.error(e);process.exitCode=1});'''],tmp)
        check('node_actual_runtime',out=='node_promise_and_integer PASS',out)
    else: observations['node']='NOT_RUN: missing runtime'
    if shutil.which('go'):
        (p/'lab.go').write_text('''package main
import ("context"; "fmt"; "sync")
func main(){ctx,cancel:=context.WithCancel(context.Background()); var wg sync.WaitGroup; done:=make(chan struct{}); wg.Add(1)
 go func(){defer wg.Done(); <-ctx.Done(); close(done)}(); cancel(); wg.Wait()
 select {case <-done: fmt.Println("go_cancel_join PASS"); default: panic("not cleaned")}}
''')
        out=command(['go','run','lab.go'],tmp)
        check('go_compiled_runtime',out=='go_cancel_join PASS',out)
    else: observations['go']='NOT_RUN: missing runtime'

print(json.dumps(dict(checks=checks,observations=observations,versions={p:version(p) for p in ['numpy','pandas','opencv-python','scikit-learn']},limits=['synthetic group identity, not general model performance','HTTP only on loopback, no Kubernetes or deployment','actual language runtime, not framework integrations','no independent skill effect evaluation']),indent=2))
