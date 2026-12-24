# -*- coding: utf-8 -*-
"""2026-12-15 表示の速さ(PageSpeed): 携帯に大きすぎる写真を送らないよう、<img> に小さい版(.w800 / .w1200)の srcset を足す。
見た目は変えない(画面の幅と画素の細かさに合わせて、ブラウザが近い大きさの版を選ぶ)。小さい版は images/ に元の写真と並べて置く。"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_W = {}
def _width(p):
    if p not in _W:
        try:
            from PIL import Image
            _W[p] = Image.open(p).size[0]
        except Exception:
            _W[p] = 0
    return _W[p]
def add(t):
    def fix(m):
        tag = m.group(0)
        if 'srcset=' in tag: return tag
        src = m.group(2)
        p = ROOT + src
        if not os.path.exists(p): return tag
        vs = [(w, src[:-5] + f'.w{w}.webp') for w in (800, 1200) if os.path.exists(ROOT + src[:-5] + f'.w{w}.webp')]
        if not vs: return tag
        full = _width(p)
        if not full: return tag
        ss = ', '.join(f'{u} {w}w' for w, u in vs) + f', {src} {full}w'
        return tag[:-1].rstrip('/').rstrip() + f' srcset="{ss}" sizes="100vw">'
    return re.sub(r'<img\b([^>]*?)\ssrc="(/images/[A-Za-z0-9_./-]+\.webp)"[^>]*>', fix, t)
def fonts_async(t):
    """2026-12-15 表示の速さ: Googleの文字(フォント)の読み込みで表示が止まらないようにする。文字の形は同じで、読み込みの順番だけ変える。"""
    def fix(m):
        u = m.group(1)
        return (f'<link rel="preload" as="style" href="{u}" onload="this.onload=null;this.rel=\'stylesheet\'">'
                f'<noscript><link href="{u}" rel="stylesheet"></noscript>')
    return re.sub(r'<link href="(https://fonts\.googleapis\.com/css2\?[^"]+)" rel="stylesheet">', fix, t)

_S = {}
def _size(p):
    if p not in _S:
        try:
            from PIL import Image
            _S[p] = Image.open(p).size
        except Exception:
            _S[p] = None
    return _S[p]
def dims(t):
    """2026-12-24 施設長の了承: 写真に元の幅・高さを書いておき、読み込みの途中で下の文章が動かないようにする。
    見た目は変えない: いちばん先頭に img{height:auto} を置くので、高さはこれまでどおり CSS が決める(属性は縦横の比だけに使われる)。"""
    def fix(m):
        tag = m.group(0)
        if re.search(r'\s(width|height)=', tag): return tag
        sz = _size(ROOT + m.group(1))
        if not sz: return tag
        return tag[:-1].rstrip('/').rstrip() + f' width="{sz[0]}" height="{sz[1]}">'
    t2 = re.sub(r'<img\b[^>]*?\ssrc="(/images/[^"?#]+)"[^>]*>', fix, t)
    if t2 != t and '<style id="imgdim">' not in t2:
        t2 = re.sub(r'(<head[^>]*>)', r'\1<style id="imgdim">img{height:auto}</style>', t2, count=1)
    return t2
