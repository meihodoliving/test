# -*- coding: utf-8 -*-
"""心武道 滝行（滝行部の活動）のページを本番の住所 /<lang>/takigyo/ に書き出す。

2026-12-18 施設長の指示で公開。元は sample/takigyo-bu.html（日本語）と
sample/<lang>/takigyo-bu.html（英語・中国語・韓国語）。直すときは元のファイルを直し、
`python3 scripts/site/gen.py ja en zh-cn zh-tw ko --repo` と `python3 scripts/build_seo.py` で作り直す。
本番の /<lang>/takigyo/index.html は手で直さない。
"""
import os, re

SRC = {'ja': 'sample/takigyo-bu.html'}
LANGS = ('ja', 'en', 'zh-cn', 'zh-tw', 'ko')


def build(lang, repo_root, rurl):
    src = SRC.get(lang, f'sample/{lang}/takigyo-bu.html')
    t = open(os.path.join(repo_root, src), encoding='utf-8').read()

    def fix(m):
        L, name, frag = m.group(1) or 'ja', m.group(2), m.group(3) or ''
        if name is None:
            return f'href="{rurl(L, "index")}{frag}"'
        if name == 'takigyo-bu':
            return f'href="/{L}/takigyo/{frag}"'
        return f'href="{rurl(L, name)}{frag}"'
    t = re.sub(r'href="/sample/(?:(en|zh-cn|zh-tw|ko)/)?(?:([a-z0-9-]+)\.html)?(#[^"]*)?"', fix, t)
    left = re.findall(r'(?:href|src|action|content)="[^"]*/sample/[^"]*"', t)
    assert not left, left[:3]
    # 確認用のしるしと、検索に出さない設定を外す
    t = re.sub(r'<meta name="robots"[^>]*>\n?', '', t)
    t = re.sub(r'<div class="smp-tag"[^>]*>[^<]*</div>', '', t)
    # 検索・SNS 用の説明は build_seo.py が入れる
    t = re.sub(r'<meta name="description"[^>]*>\n?|<meta property="og:[a-z]+"[^>]*>\n?|<meta name="twitter:card"[^>]*>\n?', '', t)
    assert 'noindex' not in t and 'smp-tag"' not in t
    # build_head_meta.py は JSON-LD の行の頭に検索用のまとまりを入れる。</head> の前で必ず改行しておかないと、
    # 2回目の実行で <style> の途中に入ってしまう(2026-12-18 英語などで起きた)
    t = t.replace('</head>', '\n</head>', 1)
    dest = os.path.join(repo_root, lang, 'takigyo', 'index.html')
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    import imgset as _IM; t = _IM.dims(t)   # 2026-12-24 写真に幅・高さを書く(読み込み中に文章が動かないように)
    open(dest, 'w', encoding='utf-8').write(t)
    return dest
