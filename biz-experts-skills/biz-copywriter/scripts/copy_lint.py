#!/usr/bin/env python3
"""Lexical signals only; never verifies truth, readability or a real CTA."""
import re
import sys

WE=['we','our','ours','us','저희','우리']
YOU=['you','your','yours','당신','고객님','여러분']
HEDGE=['maybe','kind of','sort of','innovative','revolutionary','leading','world-class','best-in-class','synergy','cutting-edge','seamless','혁신적','최고의','최첨단','획기적']
CTA_VERBS=['start','get','try','buy','join','download','sign up','book','claim','see','시작','받기','가입','신청','구매','보기','다운로드']
DEMO='Innovative platform. We built our engine. Learn more.'


def matches(text,needle):
    pattern=re.escape(needle.strip())
    if needle.strip().isascii(): pattern=r'(?<!\w)'+pattern+r'(?!\w)'
    return re.findall(pattern,text,flags=re.IGNORECASE)


def count_any(text,needles): return sum(len(matches(text,n)) for n in needles)


def analyze(text):
    sents=[s for s in re.split(r'[.!?\n]+',text) if s.strip()]
    return {'we':count_any(text,WE),'you':count_any(text,YOU),'digits':len(re.findall(r'\d',text)),'hedges':[h for h in HEDGE if matches(text,h)],'avg_words':sum(len(s.split()) for s in sents)/len(sents) if sents else 0,'cta':[v for v in CTA_VERBS if matches(text,v)]}


def report(text,name):
    print('copy lexical signals:',name,analyze(text))
    print('Numbers require evidence; uncertainty can be necessary. No quality or truth verdict. Korean substring and whitespace heuristics are approximate.')


if __name__=='__main__':
    if len(sys.argv)==1: report(DEMO,'DEMO')
    elif sys.argv[1]=='-': report(sys.stdin.read(),'<stdin>')
    else:
        with open(sys.argv[1],encoding='utf-8') as f: report(f.read(),sys.argv[1])
