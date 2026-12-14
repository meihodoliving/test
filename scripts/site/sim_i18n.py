# -*- coding: utf-8 -*-
"""旅のしおり(鳴鳳堂での一日・プランのページ・旅の始まり)の5言語化。 2026-12-14 施設長の指示
- 元は日本語。sample.py の文字列を、ここにある対訳で言語ごとに置き換える(tr)。
- 繁体字は簡体字から OpenCC(s2tw) で作る(周辺情報のページと同じやり方)。
- 日付・泊数・人数など並びが言語で変わるものは、HELP の小さな関数にまとめてある。
- /*NT*/ … /*TN*/ で囲んだ所(料金表の区分名など、プログラムが照合に使う文字)は訳さない。"""
import re

LANGS = ('ja', 'en', 'zh-cn', 'zh-tw', 'ko')
_cc = None
def s2t(x):
    global _cc
    if _cc is None:
        from opencc import OpenCC
        _cc = OpenCC('s2tw')
    return _cc.convert(x).replace('武士體驗', '侍體驗')   # 繁体字のページの体験名に合わせる

HELP = {
 'ja': 'const KJ=["一","二","三","四","五","六","七","八","九","十","十一","十二","十三","十四","十五"],ND=n=>n+"泊"+(n+1)+"日",NN=n=>n+"泊",NSUF=n=>"泊"+(n+1)+"日",NUN=n=>"泊",DAYN=d=>KJ[d]+"日目",DAYN2=d=>(d+1)+"日目",ADDTO=d=>(d<0?"":KJ[d]+"日目に")+"予定を足す",WKS=[..."日月火水木金土"],MD=(m,d,w)=>m+"/"+d+"（"+WKS[w]+"）",MDL=(m,d,w)=>m+"月"+d+"日（"+WKS[w]+"）",YM=(y,m)=>y+"年"+m+"月",YD=(y,l)=>y+"年"+l,DUR=(m,b)=>m>60&&m%60==0?(b?"":"約")+m/60+"時間":m+"分",WHO=(a,c,i,s)=>[a?"大人"+a+"名":"",c?"子ども"+(s?"（小学生）":"")+c+"名":"",i?"7歳未満"+i+"名":""].filter(Boolean).join("・"),MAXP=n=>"最大"+n+"名様",UPTO=n=>n+"名様まで",U7="7歳未満",PNT=(p,n,d)=>"金額は、大人"+p+"名・"+n+"泊の税込の目安です"+(d?"":"（日にち未定のため通常の日の料金）")+"。";',
 'en': 'const WD=["Sun","Mon","Tue","Wed","Thu","Fri","Sat"],MN=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"],MNL=["January","February","March","April","May","June","July","August","September","October","November","December"],ND=n=>n+(n>1?" nights":" night"),NN=n=>n+(n>1?" nights":" night"),NSUF=n=>n>1?"nights":"night",NUN=n=>n>1?" nights":" night",DAYN=d=>"Day "+(d+1),DAYN2=d=>"Day "+(d+1),ADDTO=d=>d<0?"Add an activity":"Add to Day "+(d+1),WKS=["S","M","T","W","T","F","S"],MD=(m,d,w)=>WD[w]+", "+MN[m-1]+" "+d,MDL=(m,d,w)=>WD[w]+", "+MN[m-1]+" "+d,YM=(y,m)=>MNL[m-1]+" "+y,YD=(y,l)=>l+", "+y,DUR=(m,b)=>m>60&&m%60==0?(b?"":"about ")+m/60+" hours":m+" min",WHO=(a,c,i,s)=>[a?a+(a>1?" adults":" adult"):"",c?c+(c>1?" children":" child")+(s?" (ages 7-12)":""):"",i?i+" under 7":""].filter(Boolean).join(", "),MAXP=n=>"up to "+n+" guests",UPTO=n=>"Up to "+n+" guests",U7="Under 7",PNT=(p,n,d)=>"Estimates are for "+p+(p>1?" adults":" adult")+", "+n+(n>1?" nights":" night")+", tax included"+(d?"":" (standard-day rate, as no dates are chosen)")+".";',
 'zh-cn': 'const ND=n=>n+"晚"+(n+1)+"天",NN=n=>n+"晚",NSUF=n=>"晚"+(n+1)+"天",NUN=n=>"晚",DAYN=d=>"第"+(d+1)+"天",DAYN2=d=>"第"+(d+1)+"天",ADDTO=d=>(d<0?"":"第"+(d+1)+"天：")+"添加行程",WKS=[..."日一二三四五六"],MD=(m,d,w)=>m+"/"+d+"（周"+WKS[w]+"）",MDL=(m,d,w)=>m+"月"+d+"日（周"+WKS[w]+"）",YM=(y,m)=>y+"年"+m+"月",YD=(y,l)=>y+"年"+l,DUR=(m,b)=>m>60&&m%60==0?(b?"":"约")+m/60+"小时":m+"分钟",WHO=(a,c,i,s)=>[a?"成人"+a+"名":"",c?"儿童"+(s?"（小学生）":"")+c+"名":"",i?"7岁以下"+i+"名":""].filter(Boolean).join("、"),MAXP=n=>"最多"+n+"名",UPTO=n=>"最多"+n+"名",U7="7岁以下",PNT=(p,n,d)=>"金额为成人"+p+"名、"+n+"晚的含税参考价"+(d?"":"（未选日期，按平日价格计算）")+"。";',
 'ko': 'const ND=n=>n+"박 "+(n+1)+"일",NN=n=>n+"박",NSUF=n=>"박 "+(n+1)+"일",NUN=n=>"박",DAYN=d=>(d+1)+"일차",DAYN2=d=>(d+1)+"일차",ADDTO=d=>(d<0?"":(d+1)+"일차에 ")+"일정 추가",WKS=[..."일월화수목금토"],MD=(m,d,w)=>m+"/"+d+"("+WKS[w]+")",MDL=(m,d,w)=>m+"월 "+d+"일("+WKS[w]+")",YM=(y,m)=>y+"년 "+m+"월",YD=(y,l)=>y+"년 "+l,DUR=(m,b)=>m>60&&m%60==0?(b?"":"약 ")+m/60+"시간":m+"분",WHO=(a,c,i,s)=>[a?"성인 "+a+"명":"",c?"어린이"+(s?"(초등학생)":"")+" "+c+"명":"",i?"7세 미만 "+i+"명":""].filter(Boolean).join(", "),MAXP=n=>"최대 "+n+"명",UPTO=n=>"최대 "+n+"명",U7="7세 미만",PNT=(p,n,d)=>"금액은 성인 "+p+"명, "+n+"박 기준의 세금 포함 예상 금액입니다"+(d?"":"(날짜 미정으로 평일 요금 기준)")+".";',
}
def helper(lang):
    return s2t(HELP['zh-cn']) if lang == 'zh-tw' else HELP[lang]

# 対訳は sim_i18n_t.py (ja, en, zh-cn, ko)。繁体字は簡体字から作る。
def _load():
    import sim_i18n_t as M
    D = {}
    for row in M.T:
        ja, en, zh, ko = row
        D[ja] = {'en': en, 'zh-cn': zh, 'ko': ko}
    return D
_D = None
_RUN = re.compile(r'[^\x00-\x7f][^"\'<>+{}=;`\n]*[^\x00-\x7f]|[^\x00-\x7f]')
_JP = re.compile(r'[぀-ヿ㐀-鿿０-ｚ々]')
# 記号だけの並び: 言語ごとの置き換え(なければそのまま)
PUNC = {
 'en': {'（': ' (', '）': ')', '：': ': ', '。': '.', '、': ', ', '・': ' · ', '「': '“', '」': '”', '〜': '–', '　': ' ', '＋': '+', '／': ' / ', '…': '…', '？': '?', '％': '%'},
 'ko': {'（': '(', '）': ')', '：': ': ', '。': '.', '、': ', ', '・': ' · ', '「': '“', '」': '”', '〜': '~', '　': ' ', '＋': '+', '／': ' / ', '？': '?', '％': '%'},
 'zh-cn': {'・': '・'},
}
MISSING = {}
def tr(text, lang, where=''):
    """text の中の日本語の並び(文字列ひとつ分)を、対訳で置き換える。対訳がないものは MISSING に記録して日本語のまま。"""
    global _D
    if lang == 'ja': return text
    if _D is None: _D = _load()
    base = 'zh-cn' if lang == 'zh-tw' else lang
    pm = PUNC.get(base, {})
    def one(m):
        r = m.group(0)
        if r in _D:
            v = _D[r][base]
        elif not _JP.search(r):
            v = ''.join(pm.get(c, c) for c in r)
        else:
            MISSING.setdefault(r, where); return r
        return s2t(v) if lang == 'zh-tw' else v
    out = []
    for i, part in enumerate(re.split(r'(/\*NT\*/.*?/\*TN\*/)', text, flags=re.S)):
        if i % 2: out.append(part); continue
        lines = part.split('\n')
        out.append('\n'.join(l if l.lstrip().startswith('//') else _RUN.sub(one, l) for l in lines))
    return ''.join(out)
def t1(s, lang, where=''):
    """文ひとつ(データの名前など)をそのまま引く。"""
    global _D
    if lang == 'ja' or not s: return s
    if _D is None: _D = _load()
    base = 'zh-cn' if lang == 'zh-tw' else lang
    if s in _D:
        v = _D[s][base]; return s2t(v) if lang == 'zh-tw' else v
    return tr(s, lang, where)
