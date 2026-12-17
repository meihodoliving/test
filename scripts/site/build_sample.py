# -*- coding: utf-8 -*-
"""改善のサンプル(確認用)を /sample/ に書き出す。  python3 scripts/site/build_sample.py
gen.py --sample の試作用の出力(相対パス)を、本番で動く絶対パスに直す。検索には出さない(noindex)。
2026-12-14 施設長の指示: 旅のしおりを5言語で確かめられるよう、/sample/en/ /sample/zh-cn/ /sample/zh-tw/ /sample/ko/ も出す。"""
import os, re, subprocess, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import imgset as IMGSET
G = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(G)); TMP = '/tmp/smp_build'; OUT = ROOT + '/sample'
LANGS = ['ja', 'en', 'zh-cn', 'zh-tw', 'ko']
subprocess.run(['rm', '-rf', TMP]); subprocess.run([sys.executable, G + '/gen.py'] + LANGS + ['--out', TMP, '--sample'], check=True)
os.makedirs(OUT, exist_ok=True)
# 2026-12-14 ほかの作業で /sample/ に置いたページ(guest-tablet.html など)は消さない。作り直すページだけを消す
for lang in LANGS:
    src = TMP if lang == 'ja' else f'{TMP}/{lang}'; dst = OUT if lang == 'ja' else f'{OUT}/{lang}'
    for f in glob.glob(src + '/*.html'):
        q = dst + '/' + os.path.basename(f)
        if os.path.exists(q): os.remove(q)
BTN6 = """<style>@media (min-width:901px){.access nav.acc6{gap:28px;background:none;margin-top:calc(-.5 * clamp(520px,84vh,900px) - 428px)}
.access nav.acc6 a{width:300px;height:118px;justify-content:center;gap:12px;border:1px solid rgba(194,161,101,.7);background:rgba(11,14,23,.55);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);font-size:20px;letter-spacing:.3em;transition:background .4s,border-color .4s}
.access nav.acc6 a:hover{background:rgba(194,161,101,.22);border-color:#d8b97a}
.access nav.acc6 span{padding-bottom:0;background:none}
html[lang="en"] .access nav.acc6 a{font-size:16px;letter-spacing:.15em}}
@media (min-width:901px) and (max-width:1240px){.access nav.acc6 a{width:250px;font-size:17px}}</style>"""
n = 0
for lang in LANGS:
    src = TMP if lang == 'ja' else f'{TMP}/{lang}'; dst = OUT if lang == 'ja' else f'{OUT}/{lang}'; base = '/sample/' if lang == 'ja' else f'/sample/{lang}/'
    os.makedirs(dst, exist_ok=True)
    for f in sorted(glob.glob(src + '/*.html')):
        t = open(f, encoding='utf-8').read()
        # 言語の切り替え: ほかの言語の同じページへ
        t = re.sub(r'href="(?:\.\./)?(en|zh-cn|zh-tw|ko)/([^"]*)"', lambda m: f'href="/sample/{m.group(1)}/{m.group(2)}"', t)
        if lang != 'ja': t = re.sub(r'href="\.\./([A-Za-z0-9._-]+\.html)(#[^"]*)?"', lambda m: 'href="/sample/' + m.group(1) + (m.group(2) or '') + '"', t)
        t = re.sub(r'href="index\.html(#[^"]*)?"', lambda m: f'href="{base}' + (m.group(1) or '') + '"', t)
        t = re.sub(r'href="([A-Za-z0-9${}._-]+\.html)(#[^"]*)?"', lambda m: f'href="{base}' + m.group(1) + (m.group(2) or '') + '"', t)
        # 旅のしおりの中のリンク(プログラムが作るもの)
        t = t.replace('href="taiken-\'+', f'href="{base}taiken-\'+').replace('href="yado-\'+', f'href="{base}yado-\'+').replace("b.href='ichinichi.html#sim'", f"b.href='{base}ichinichi.html#sim'")
        t = re.sub(r'(?<=["\'`(])(?:\.\./)*images/', '/images/', t).replace('/images/zz/', '/images/hp/')
        t = IMGSET.fonts_async(IMGSET.add(t))   # 2026-12-15 表示の速さ: 携帯には小さい版の写真・文字の読み込みで表示を止めない
        # 2026-12-17 試作(サンプルだけ): トップの案内6つをボタンの形にした場合。了承されたら tpl/index.html に移す
        if os.path.basename(f) == 'index.html': t = t.replace('</head>', BTN6 + '</head>', 1)
        open(dst + '/' + os.path.basename(f), 'w', encoding='utf-8').write(t); n += 1
print('sample pages:', n)
