import bisect, heapq, itertools, os, re, subprocess, tempfile, json, unicodedata
from pathlib import Path
import numpy as np
import pandas as pd
import cv2
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import GroupKFold
from scipy.stats import bootstrap

results = []
def check(name, value, expected):
    assert value == expected, (name, value, expected)
    results.append(name)
    print(name, 'PASS', flush=True)

# Exhaustive small cases, independent sorted oracle.
cases = list(itertools.product(range(3), repeat=4))
check('top_k_oracle', all(heapq.nlargest(2, a) == sorted(a, reverse=True)[:2] for a in cases), True)
check('bisect_duplicate_boundary', (bisect.bisect_left([1,2,2,3],2), bisect.bisect_right([1,2,2,3],2)), (1,3))
with tempfile.TemporaryDirectory() as d:
    p = Path(d)
    (p/'old').write_text('old'); (p/'new').write_text('new')
    with (p/'old').open() as reader:
        os.replace(p/'new', p/'old')
        check('open_handle_identity', reader.read(), 'old')
        check('new_path_identity', (p/'old').read_text(), 'new')
    # Fixed data, no inference about population.
    check('weighted_mean', float(np.average([10,90], weights=[9,1])), 18.0)
    x = np.arange(1., 11.)
    ci = bootstrap((x,), np.mean, n_resamples=999, method='percentile', rng=np.random.default_rng(11)).confidence_interval
    check('bootstrap_nonzero_interval', bool(ci.low < 5.5 < ci.high), True)
    train = np.array([[0.],[2.]])
    held = np.array([[100.]])
    scaler = StandardScaler().fit(train)
    check('train_only_scaler', float(scaler.transform(held)[0,0]), 99.0)
    groups = np.array([1,1,2,2,3,3])
    splits = list(GroupKFold(3).split(np.zeros((6,1)), groups=groups))
    check('group_disjoint', all(not(set(groups[a]) & set(groups[b])) for a,b in splits), True)
    left = pd.DataFrame({'id':[1,2], 'amount':[100,100]})
    right = pd.DataFrame({'id':[1,1,2]})
    check('merge_fanout', int(left.merge(right,on='id').amount.sum()), 300)
    try:
        left.merge(right,on='id',validate='one_to_one')
    except pd.errors.MergeError:
        rejected = True
    else:
        rejected = False
    check('merge_cardinality_guard', rejected, True)
    check('null_merge_matches', len(pd.DataFrame({'k':[None]}).merge(pd.DataFrame({'k':[None]}),on='k')), 1)
    image = np.zeros((40,80),np.uint8); image[10:20,20:40]=255
    resized = cv2.resize(image,(40,20),interpolation=cv2.INTER_NEAREST)
    ys,xs = np.where(resized==255)
    check('resize_box', (int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1), (10,5,20,10))
    fig,ax = plt.subplots(); ax.ecdf([1,2,2,10]); fig.savefig(p/'ecdf.png'); plt.close(fig)
    check('ecdf_png_render', (p/'ecdf.png').read_bytes()[:8], b'\x89PNG\r\n\x1a\n')
    # Generated media only, no real video or audio.
    subprocess.run(['ffmpeg','-v','error','-f','lavfi','-i','testsrc2=size=64x48:rate=10:duration=1','-c:v','ffv1',str(p/'source.mkv')],check=True)
    subprocess.run(['ffmpeg','-v','error','-i',str(p/'source.mkv'),'-c','copy',str(p/'copy.mkv')],check=True)
    def probe(path):
        r=subprocess.check_output(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=codec_name,width,height,nb_read_frames','-of','json',str(path)])
        return json.loads(r)['streams'][0]
    check('streamcopy_probe',probe(p/'copy.mkv'),probe(p/'source.mkv'))
    def decoded(path):
        return subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-f','rawvideo','-pix_fmt','yuv420p','-'])
    check('streamcopy_decoded_equal',decoded(p/'copy.mkv')==decoded(p/'source.mkv'),True)
# TDD oracle catches one intentionally incorrect implementation.
check('oracle_rejects_mutant', sum([100,100]) != sum(set([100,100])), True)
check('unicode_fullmatch', bool(re.fullmatch(r'\d{2}', '１２')), True)
check('ascii_fullmatch', bool(re.fullmatch(r'\d{2}', '１２', re.ASCII)), False)
check('unicode_normalized', unicodedata.normalize('NFC','e\u0301') == 'é', True)
print('TOTAL',len(results))
