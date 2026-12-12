# -*- coding: utf-8 -*-
"""改善のサンプル(確認用)を /sample/ に書き出す。  python3 scripts/site/build_sample.py
gen.py --sample の試作用の出力(相対パス)を、本番で動く絶対パスに直す。検索には出さない(noindex)。"""
import os, re, subprocess, sys, glob
G = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(G)); TMP = '/tmp/smp_build'; OUT = ROOT + '/sample'
subprocess.run(['rm', '-rf', TMP]); subprocess.run([sys.executable, G + '/gen.py', 'ja', '--out', TMP, '--sample'], check=True)
os.makedirs(OUT, exist_ok=True)
for f in glob.glob(OUT + '/*.html'): os.remove(f)
for f in sorted(glob.glob(TMP + '/*.html')):
    t = open(f, encoding='utf-8').read()
    t = re.sub(r'href="(?:en|zh-cn|zh-tw|ko)/[^"]*"', 'href="#"', t)                       # サンプルは日本語のみ
    t = re.sub(r'href="index\.html(#[^"]*)?"', lambda m: 'href="/sample/' + (m.group(1) or '') + '"', t)
    t = re.sub(r'href="([A-Za-z0-9${}._-]+\.html)(#[^"]*)?"', lambda m: 'href="/sample/' + m.group(1) + (m.group(2) or '') + '"', t)
    t = re.sub(r'(?<=["\'`(])(?:\.\./)?images/', '/images/', t).replace('/images/zz/', '/images/hp/')
    open(OUT + '/' + os.path.basename(f), 'w', encoding='utf-8').write(t)
print('sample pages:', len(glob.glob(OUT + '/*.html')))
