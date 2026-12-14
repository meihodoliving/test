#!/usr/bin/env python3
"""GitHub Pages を「www.meihodo.com への案内だけ」にする。

2026-12-15 施設長の指示(技術面の改善): GitHub Pages(https://meihodoliving.github.io/test/)は
ホームページの丸ごとの控えになっていて、同じサイトが2つあるうえ、作業用のファイル
(scripts/ の Python や Apps Script の写しなど)まで誰でも開ける状態だった。
古いリンクが残っていても困らないよう、控えは消さずに、どのページも
www.meihodo.com の同じページへ自動で移るだけの小さなページに置き換える。

  python3 scripts/build_pages_redirect.py --out _pages

_pages/ にだけ書き出し、リポジトリの中身は変えない(CI の中でだけ使う)。
HTML 以外のファイル(画像・CSS・JS・作業用ファイル)は載せない。
知らない住所は 404.html が同じ住所の www.meihodo.com へ案内する。
検索エンジンが案内を読めるよう、robots.txt で止めることはしない(noindex と canonical で控えを検索に出さない)。
"""
import argparse
import html
import os
import shutil

SITE = 'https://www.meihodo.com'
SKIP_DIRS = {'.git', '.github', '.claude', 'node_modules', 'meihodo-rebuild', 'scripts', 'portfolio', '_pages'}

STUB = """<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8">
<meta name="robots" content="noindex">
<link rel="canonical" href="{u}">
<meta http-equiv="refresh" content="0; url={u}">
<script>location.replace({js}+location.search+location.hash)</script>
<title>鳴鳳堂 Meihodo</title></head>
<body><p><a href="{u}">{u}</a></p></body></html>
"""

NOTFOUND = ("<!DOCTYPE html>\n<html lang=\"ja\"><head><meta charset=\"utf-8\">\n<meta name=\"robots\" content=\"noindex\">\n"
            "<script>(function(){var p=location.pathname.replace(/^\\/[^\\/]+/,'')||'/';"
            "location.replace('" + SITE + "'+p+location.search+location.hash)})()</script>\n"
            "<title>鳴鳳堂 Meihodo</title></head>\n<body><p><a href=\"" + SITE + "/\">" + SITE + "/</a></p></body></html>\n")


def target(rel):
    """リポジトリ内の HTML の場所 → www.meihodo.com の住所"""
    rel = rel.replace(os.sep, '/')
    if rel == 'index.html':
        return SITE + '/'
    if rel.endswith('/index.html'):
        return SITE + '/' + rel[:-len('index.html')]
    return SITE + '/' + rel[:-len('.html')]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='_pages')
    a = ap.parse_args()
    n = 0
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith('.')]
        for f in files:
            if not f.endswith('.html'):
                continue
            rel = os.path.relpath(os.path.join(root, f), '.')
            dst = os.path.join(a.out, rel)
            os.makedirs(os.path.dirname(dst) or a.out, exist_ok=True)
            if rel.startswith('google') and '/' not in rel:   # Google Search Console の所有確認ファイルはそのまま載せる
                shutil.copyfile(rel, dst); n += 1
                continue
            u = target(rel)
            with open(dst, 'w', encoding='utf-8') as fh:
                fh.write(STUB.format(u=html.escape(u), js=repr(u)))
            n += 1
    with open(os.path.join(a.out, '404.html'), 'w', encoding='utf-8') as fh:
        fh.write(NOTFOUND)
    with open(os.path.join(a.out, '.nojekyll'), 'w') as fh:
        fh.write('')
    print(f'pages redirect stubs: {n} (+404.html) -> {a.out}/')


if __name__ == '__main__':
    main()
