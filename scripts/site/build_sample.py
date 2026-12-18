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
# 2026-12-18 試作(サンプルだけ): 携帯の上の帯は1段のまま、体験・宿泊・料亭・周辺を戻す(文字とロゴを少し小さく、7つを等間隔に)。2段は不可。了承されたら gen.py の帯のCSSに移してここは消す
GN2 = """<style>@media (max-width:760px){html body .gn{gap:0!important;padding-left:12px;padding-right:12px;justify-content:space-between}
html body .gn .lg{margin-right:0}html body .gn .lg img{height:32px!important}
html body .gn>a:not(.lg):not(.tp2){display:block!important;font-size:12.5px!important;letter-spacing:.1em!important;padding:12px 0}
html body .gn .glc{display:none}html body .gn button.glb svg{width:15px;height:15px}
html body .gn .rsvw button.rsv{font-size:12.5px!important;padding:6px 9px!important;letter-spacing:.1em!important}
html:not([lang="ja"]) body .gn>a:not(.lg):not(.tp2){font-size:11.5px!important;letter-spacing:.02em!important}html:not([lang="ja"]) body .gn .lg img{height:28px!important}html:not([lang="ja"]) body .gn .rsvw button.rsv{font-size:11.5px!important;padding:6px 7px!important}}
@media (max-width:1024px){html body .gn button.glb{padding:14px 10px!important;margin:-6px -8px;touch-action:manipulation;-webkit-tap-highlight-color:transparent}html body .gn button.rsv,html body .gn a{touch-action:manipulation}}</style>"""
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
        t = t.replace('</head>', GN2 + '</head>', 1)
        open(dst + '/' + os.path.basename(f), 'w', encoding='utf-8').write(t); n += 1
print('sample pages:', n)
