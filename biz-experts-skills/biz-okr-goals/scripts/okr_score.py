#!/usr/bin/env python3
"""Descriptive KR arithmetic; not a performance or guardrail verdict."""
import json
import math
import sys


def score_objective(krs):
    if any(k is not None and (not math.isfinite(k) or not 0<=k<=1) for k in krs): raise ValueError('scores must be 0..1 or unknown')
    if not krs or any(k is None for k in krs): return None
    return math.fsum(krs)/len(krs)


def progress(baseline,target,actual):
    if not all(math.isfinite(x) for x in (baseline,target,actual)): raise ValueError('finite values required')
    return (actual-baseline)/(target-baseline) if target!=baseline else None


def assess(o_type,o_score):
    if o_type not in ('commit','aspirational','learning'): raise ValueError('unknown objective type')
    if o_score is None: return 'unknown'
    if not math.isfinite(o_score) or not 0<=o_score<=1: raise ValueError('invalid score')
    if o_type=='commit': return 'all scored KRs at target; guardrails separate' if o_score==1 else 'incomplete against commitment'
    return 'descriptive progress; review evidence and learning'


def run(okrs):
    for name,data in okrs.items():
        score=score_objective(data.get('krs',[]))
        print(name,score,assess(data.get('type','aspirational'),score))
    print('No mixed-objective success verdict. Check mandatory KRs and guardrails separately.')


if __name__=='__main__':
    if len(sys.argv)==1: run({'demo':{'type':'commit','krs':[1,.9]}})
    else:
        with open(sys.argv[1],encoding='utf-8') as f: run(json.load(f))
