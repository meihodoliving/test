#!/usr/bin/env python3
"""鳴鳳堂 公式サイトのページを言語ごとに作る。

  python3 scripts/site/gen.py ja en zh-cn zh-tw ko --repo   # 本番の住所に書き出す
  python3 scripts/build_seo.py                              # 必ず続けて実行する

文章は content_<言語>.py、入口・一覧の形は tpl/ にある。書き出したHTMLを直接直さないこと。
--repo を付けないと、--out <フォルダ> の試作用（相対パス）に書き出す。
"""
import json, html, os, sys, re, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import imgset as IMGSET
E = html.escape
G = os.path.dirname(os.path.abspath(__file__))
ROOT = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else '/tmp/site_preview'
REPO = '--repo' in sys.argv
PREVIEW = '--sample' in sys.argv   # 2026-12-13 改善のサンプル(確認用)。noindex と「サンプル（確認用）」の札を付ける
# 2026-12-14 施設長の指示: サンプルの内容をすべて本番へ。本番(--repo)でも sample.py の内容を出す(札・noindex・仮の指導者欄は出さない)
SAMPLE = PREVIEW or REPO
BTN_CSS = """<style id="btn">
/* 2026-12-14 施設長の指示: 「鳴鳳堂について」の敷地内の施設は、スマホでは施設名と説明を写真の上に置く */
@media (max-width:760px){html body .fac{display:flex;flex-direction:column}html body .fac>div,html body .fac:nth-child(even)>div{order:-1;margin:0 0 22px;padding:0 26px}html body .fac figure::after,html body .fac:nth-child(even) figure::after{background:linear-gradient(180deg,var(--yami) 0%,rgba(11,14,23,0) 22%,rgba(11,14,23,0) 80%,var(--yami) 100%)}}
/* 2026-12-14 施設長の指示: ボタンだと分かるよう、すべてのボタンを見本A(細い金の線の札)にそろえる。トップの「ご案内」の一覧だけは前の形のまま(同日の指示) */
html body :is(.ma .go,a.go,.back,.back2,.lk2,.lk3,.book .lk,.also .row a,.book .bka .m,a.more,.sim .rmd){display:inline-flex!important;align-items:center;justify-content:center;gap:14px;min-height:0!important;padding:13px 30px!important;border:1px solid rgba(194,161,101,.75)!important;background:rgba(11,14,23,.45)!important;-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px);font-weight:300!important;letter-spacing:.3em;color:var(--kami);text-decoration:none;white-space:nowrap;transition:background .4s,border-color .4s!important}
html body :is(.ma .go,a.go,.lk2,.lk3,.book .lk,.also .row a,.book .bka .m,a.more,.sim .rmd)::after{content:""!important;display:block!important;position:static!important;flex:none;width:22px!important;height:1px!important;margin:0!important;border:0!important;background:#c2a165!important;transform:none!important;transition:width .4s}
html body :is(.ma .go,a.go,.back,.back2,.lk2,.lk3,.book .lk,.also .row a,a.more,.sim .rmd):hover,html body .book .bka:hover .m{background:rgba(194,161,101,.18)!important;border-color:#c2a165!important}
html body :is(.ma .go,a.go,.lk2,.lk3,.book .lk,.also .row a,a.more,.sim .rmd):hover::after,html body .book .bka:hover .m::after{width:34px!important}
html body .ma .go{font-size:17px!important;margin-top:22px}html body .ma .go i{display:none}html body :is(a.more,a.go,.lk2,.lk3,.back) i{display:none!important}html body a.more[href$="faq.html"]::after{display:none!important}
html body .book .bka .m{margin-bottom:10px}
/* 2026-12-15 全ページ点検(携帯): 英語などで横にはみ出していた所を直す
   ・ボタン形のリンク(「See the Samurai Experience」など)が長いと画面の外へ出ていた → 折り返す
   ・上の帯(体験・宿泊・料亭・周辺・ご予約)が英語だと幅に入りきらず、ページが横に揺れていた → 帯の中で縮める
   ・宿の比べる表は横にずらして見る作りなので、携帯ではその案内を出す */
.cmp .sch{display:none}
@media (max-width:760px){.cmp .sch{display:block;text-align:center;font-size:12px;letter-spacing:.12em;color:#8e8676;margin:-14px 0 14px}}
@media (max-width:600px){
html body :is(.lk2,.lk3,.book .lk,.also .row a,a.more,.sim .rmd){white-space:normal!important;max-width:100%;text-align:center;letter-spacing:.12em!important;padding:12px 18px!important}
/* 2026-12-18: iPhone(Safari・アプリ内ブラウザ)では overflow-x:clip が縦にも効いて、言語とご予約の開くメニューが帯の下で切れて押せなかった。帯では切らない(横の揺れは body の overflow-x:clip で止まる) */
html body .gn{overflow:visible;max-width:100vw}
html:not([lang="ja"]) body .gn{gap:9px!important}
html:not([lang="ja"]) body .gn a{letter-spacing:.04em!important;font-size:12.5px!important}
html:not([lang="ja"]) body .gn button.rsv{padding:7px 10px!important;letter-spacing:.06em!important}
html:not([lang="ja"]) body .gn .lg img{height:32px}
}
/* 体験のページの最初の2行(「日本の伝統武道である弓道を通じて、」など)が、幅の狭い携帯で2px はみ出していた */
@media (max-width:420px){html body .lead p,html body .also>p{letter-spacing:.02em}}
/* さらに狭い携帯(幅360pxなど)では、ひとまとまりの句が画面に入りきらないことがある。その時だけ句の中でも折り返す */
@media (max-width:400px){html body .nw{white-space:normal!important;max-width:100%;word-break:auto-phrase}}
/* 2026-12-15 施設長の指示(外部からの指摘への対応): パソコンで下へ送ると、上のメニューの文字が写真に重なって読みにくかった。
   携帯と同じ暗いぼかしの帯を敷く。また上の帯と左下の丸いメニューが同時に出て重複していたので、
   帯が出ている間は丸いメニューを隠し、帯の右端の「≡」から同じメニューを開く(開いている間は丸い×を出して閉じられる)。 */
.gn .gmn{display:none}
@media (min-width:1025px){
html body .gn{background:linear-gradient(rgba(11,14,23,.92),rgba(11,14,23,.72) 68%,rgba(11,14,23,0));-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px)}
html body:has(.gn.s) .hm:not(.open){opacity:0!important;pointer-events:none!important}
.gn .gmn{display:flex;flex-direction:column;justify-content:center;gap:6px;width:40px;height:40px;margin-left:-14px;padding:0 9px;border:0;background:transparent;cursor:pointer}
.gn.s .gmn{pointer-events:auto}
.gn .gmn i{display:block;height:1px;background:#ece4d3}
@media (hover:hover){.gn .gmn:hover i{background:#c2a165}}
}
/* 2026-12-14 施設長の指示: 体験の一覧の「侍体験」の札の「くわしく見る」も、ほかのボタンと同じ形に */
html body .sam em{display:inline-flex!important;align-items:center;justify-content:center;gap:14px;margin-top:6px;padding:13px 30px!important;border:1px solid rgba(194,161,101,.75)!important;background:rgba(11,14,23,.45)!important;-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px);font-style:normal;font-weight:300!important;letter-spacing:.3em;color:var(--kami);white-space:nowrap;transition:background .4s,border-color .4s!important}
html body .sam em i{display:none!important}html body .sam em::after{content:"";display:block;flex:none;width:22px;height:1px;background:#c2a165;transition:width .4s}
html body .sam:hover em{background:rgba(194,161,101,.18)!important;border-color:#c2a165!important}html body .sam:hover em::after{width:34px}
@media (max-width:600px){html body .sam em{padding:12px 22px!important;letter-spacing:.22em;font-size:15px!important}}
html body .gn button.rsv{padding:8px 20px!important;border:1px solid rgba(194,161,101,.75)!important;background:rgba(11,14,23,.45)!important;transition:background .4s!important}
html body .gn button.rsv:hover{background:rgba(194,161,101,.18)!important}
@media (max-width:600px){html body :is(.ma .go,a.go,.back,.back2,.lk2,.lk3,.book .lk,.also .row a,.book .bka .m,a.more,.sim .rmd){padding:12px 22px!important;letter-spacing:.22em;font-size:15px!important}html body :is(a.go,a.more){max-width:100%;white-space:normal;letter-spacing:.12em;padding:12px 18px!important;text-align:center}html body .gn button.rsv{padding:7px 12px!important}}
</style>"""
import sample as SMP
REPO_ROOT = os.path.dirname(os.path.dirname(G))
import posixpath, re
TITLES = {}
SEC = {'index': '', 'michi': 'experiences/', 'yado': 'accommodations/', 'shoku': 'restaurant/', 'access': 'access/', 'faq': 'faq/', 'about': 'about/', 'privacy': 'privacy/', 'plans': 'plans/', 'contact': 'contact/', 'company': 'company/', 'around': 'around/',
       'oshirase': 'information/', 'takigyo-bu': 'takigyo/', 'ichinichi': 'ichinichi/', 'plan-yukkuri': 'ichinichi/yukkuri/', 'plan-sukoshi': 'ichinichi/sukoshi/', 'plan-jikkuri': 'ichinichi/jikkuri/', 'oshirase-fukkowari': 'information/kyushu-fukkowari-reservations/',
       'oshirase-aso-level2': 'information/aso-nakadake-alert-level-2/'}
# 2026-12-12 施設長の指示: 当日の流れの下に、内容が変わる場合があることを書く
FLOW_NOTE = {'ja': '※ 状況により、体験の内容や順番が一部変わる場合があります。', 'en': '* Depending on circumstances, parts of the content or order may change.', 'zh-cn': '※ 视情况，体验的内容或顺序可能会有部分调整。', 'zh-tw': '※ 視情況，體驗的內容或順序可能會有部分調整。', 'ko': '※ 상황에 따라 체험 내용이나 순서가 일부 바뀔 수 있습니다.'}

def rurl(L, name):
    if name.startswith('taiken-'): p = 'experiences/' + name[7:] + '/'
    elif name.startswith('yado-'): p = name[5:] + '/'
    else: p = SEC[name]
    if L == 'ja' and p == '': return '/'
    return f'/{L}/{p}'
def rpath(L, name):
    u = rurl(L, name)
    return 'index.html' if u == '/' else u.lstrip('/') + 'index.html'
def to_repo(t, lang, fname):
    base = '' if lang == 'ja' else lang + '/'
    def fix(m):
        h, frag = m.group(1), m.group(2) or ''
        n = posixpath.normpath(base + h)
        parts = n.split('/')
        L = parts[0] if len(parts) == 2 else 'ja'
        return f'href="{rurl(L, parts[-1][:-5])}{frag}"'
    t = re.sub(r'href="((?:\.\./)?(?:[a-z-]+/)?[A-Za-z0-9${}._-]+\.html)((?:\?[^"#]*)?(?:#[^"]*)?)"', fix, t)
    # 2026-12-14 旅のしおり(プログラムが作るリンク)も本番の住所に
    t = t.replace('href="taiken-\'+e.k+\'.html"', f'href="/{lang}/experiences/\'+e.k+\'/"').replace('href="yado-\'+r.k+\'.html"', f'href="/{lang}/\'+r.k+\'/"')
    t = t.replace("mk('ichinichi.html#sim'", f"mk('/{lang}/ichinichi/#sim'")
    t = re.sub(r'(?<=["\'`(])(?:\.\./)?images/', '/images/', t)
    t = t.replace('/images/zz/', '/images/hp/')
    t = re.sub(r'<span class="nt">\s*</span>', '', t)
    dest = rpath(lang, fname[:-5])
    old = None
    if os.path.exists(f'{REPO_ROOT}/{dest}'):
        m0 = re.search(r'<title>(.*?)</title>', open(f'{REPO_ROOT}/{dest}', encoding='utf-8').read(), re.S)
        old = m0.group(1).strip() if m0 else None
    if old:
        old = old.replace('阿蘇の心で迎える本格的な会席料理', '割烹料理と鮨｜熊本県阿蘇市')
        for a_, b_ in TITLE_FIX: old = old.replace(a_, b_)   # 2026-12-21 増元: 宿の題名にも「武道と日本文化を体験して泊まる」を入れる
        t = re.sub(r'<title>.*?</title>', '<title>' + old + '</title>', t, count=1, flags=re.S)
    return t, dest
# 2026-12-21 増元: よくある質問に足す2問(泊まって体験できるか / 希望の日時に必ず体験できるか)
FAQ_ADD = {
 'ja': (('宿泊して、体験に参加できますか？', '敷地の中に一棟貸しの宿泊棟が6棟あり、ご宿泊とあわせて体験にご参加いただけます。体験は事前のご予約が必要ですので、ご宿泊のご予約とあわせて、お早めにご相談ください。'),
        ('希望した日時に、必ず体験できますか？', '体験は講師が指導いたします。講師やご予約の状況に応じて、日時をご相談させていただく場合や、お受けできない場合があります。ご希望の日程が決まりましたら、お早めにご相談ください。')),
 'en': (('Can I stay overnight and take part in the experiences?', 'Yes. There are six private villas on the grounds, and you can join the experiences during your stay. Experiences need to be booked in advance, so please contact us early, together with your room booking.'),
        ('Can I always take an experience on the date and time I ask for?', 'Each experience is taught by an instructor. Depending on our instructors\' schedules and other bookings, we may suggest another date or time, or may not be able to accept a request. Please contact us early once your dates are decided.')),
 'zh-cn': (('可以住宿并参加体验吗？', '可以。园内有6栋整栋包租的住宿，住宿期间可以参加体验。体验需要提前预约，请在预约住宿时尽早与我们联系。'),
           ('一定能在希望的日期和时间体验吗？', '体验由讲师指导。视讲师及预约情况，我们可能与您商量调整日期或时间，也可能无法受理。日程确定后，请尽早与我们联系。')),
 'zh-tw': (('可以住宿並參加體驗嗎？', '可以。園內有6棟整棟包租的住宿，住宿期間可以參加體驗。體驗需要提前預約，請在預約住宿時儘早與我們聯繫。'),
           ('一定能在希望的日期和時間體驗嗎？', '體驗由講師指導。視講師及預約情況，我們可能與您商量調整日期或時間，也可能無法受理。日程確定後，請儘早與我們聯繫。')),
 'ko': (('숙박하면서 체험에 참가할 수 있나요?', '네. 부지 안에 독채 숙소가 6동 있어, 숙박과 함께 체험에 참가하실 수 있습니다. 체험은 사전 예약이 필요하므로, 숙박 예약과 함께 일찍 문의해 주세요.'),
        ('원하는 날짜와 시간에 반드시 체험할 수 있나요?', '체험은 강사가 지도합니다. 강사와 예약 상황에 따라 일시를 조정해 드리거나, 접수가 어려운 경우가 있습니다. 일정이 정해지면 일찍 문의해 주세요.'))}
TITLE_FIX = [('｜阿蘇の一棟貸しの宿 - 鳴鳳堂', '｜武道と日本文化を体験して泊まる阿蘇の一棟貸し - 鳴鳳堂'),
             ('宿泊 - 阿蘇の一棟貸し宿泊棟｜', '宿泊 - 武道と日本文化を体験して泊まる阿蘇の一棟貸し｜'),
             (' – Private Villa in Aso, Kumamoto | Meihodo', ' – Private Villa with Martial Arts and Culture Experiences, Aso | Meihodo'),
             ('Stay - Whole-Building Lodging in Aso, Kumamoto | Meihodo', 'Stay - Private Villas with Martial Arts and Culture Experiences, Aso | Meihodo'),
             ('｜阿苏的独栋包租住宿 - ', '｜体验武道与日本文化的阿苏独栋住宿 - '), ('住宿 - 阿苏整栋包租住宿｜', '住宿 - 体验武道与日本文化的阿苏整栋住宿｜'),
             ('｜阿蘇的獨棟包租住宿 - ', '｜體驗武道與日本文化的阿蘇獨棟住宿 - '), ('住宿 - 阿蘇一棟包棟住宿｜', '住宿 - 體驗武道與日本文化的阿蘇整棟住宿｜'),
             ('｜아소의 독채 숙소｜메이호도', '｜무도와 일본 문화를 체험하며 묵는 아소의 독채 숙소｜메이호도')]
# 2026-12-18 増元: 棟のページの予約ボタンは、選んだタブのプランを開く(それまでは常に割烹の2食付き L2979886 を開いていた)。
# 行き先の形は「宿泊のご予約」(plans.py の BOOK)と同じ。部屋数は必ず1(1棟=1部屋の在庫。2にすると全日「満」になる)。
HD_PLANS = ['L2979881', 'L2978694', 'L2979885', 'L2979886']   # タブの順: 素泊まり / 朝食付き / 夕食付き / 2食付
HDBASE = 'https://www.hpdsp.net/meihodo/hw/hwp3200/hww3201init.do?stayYear=&stayMonth=&stayDay=&roomCount=1&dateUndecided=1&adultNum=2&roomCrack=200000&yadNo=309467&screenId=HWW3101'
HDURL = HDBASE + '&planCd=' + HD_PLANS[0] + '&roomTypeCd={}'   # & はそのまま(以前と同じ。JSON-LD がこの href を読むため)
OPL_T = {'ja': 'ほかのプランを見る', 'en': 'See other plans', 'zh-cn': '查看其他方案', 'zh-tw': '查看其他方案', 'ko': '다른 플랜 보기'}
LANGS = [('ja','JP'),('en','EN'),('zh-cn','简'),('zh-tw','繁'),('ko','한')]
BU = ['kyudo','iaido','kendo','karate']; GEI = ['bonseki','chado','kado','taiko','takigyo']
LISTPOS = {'kyudo':'50% 40%','iaido':'50% 50%','kendo':'50% 45%','karate':'50% 35%','bonseki':'50% 50%','chado':'50% 50%','kado':'50% 50%','taiko':'50% 50%','takigyo':'50% 60%'}
HEAD = '''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>{title}｜{site}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+JP:wght@200;300;500&family=Cormorant+Garamond:wght@400;500&display=swap" rel="stylesheet">
<style>
/* VOICE  静か。事実を一つずつ
   IDEA   案内状。写真、名、説明、料金、予約の順にめくる
   PICTURE 冒頭の大きな写真
   COLOUR 墨に近い藍 #0b0e17、和紙色 #ece4d3、くすんだ金 #c2a165
   TYPE   Noto Serif JP、欧文 Cormorant Garamond */
:root{{--yami:#0b0e17;--kami:#ece4d3;--kami2:#a79d89;--kin:#c2a165;--line:rgba(194,161,101,.2);color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
html,body{{margin:0;background:var(--yami);color:var(--kami)}}
body{{font:16px/1.9 "Noto Serif JP",serif;overflow-x:clip}}
a{{color:inherit;text-decoration:none}}
button{{font:inherit;color:inherit}}
.nw{{white-space:nowrap;display:inline-block}}
html:not([lang="ja"]) .nw{{white-space:normal;display:inline}}
.f{{opacity:0;filter:blur(6px);transform:translateY(14px);transition:opacity 1.1s ease,filter 1.2s ease,transform 1.2s cubic-bezier(.2,.7,.2,1)}}
.f.in{{opacity:1;filter:none;transform:none}}
.top{{position:absolute;inset:0 0 auto;z-index:5;display:flex;justify-content:space-between;align-items:center;padding:20px max(4vw,18px)}}
.top img{{display:block;height:40px;width:auto;filter:drop-shadow(0 1px 10px rgba(0,0,0,.6))}}
.back{{font-size:13px;letter-spacing:.2em;color:var(--kami);padding:10px 0;text-shadow:0 1px 10px rgba(0,0,0,.7)}}
.hero{{position:relative;height:78vh;height:78svh;min-height:460px;overflow:hidden}}
.hero img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:var(--p,center);filter:saturate(.92) brightness(.82);transform:scale(1.04);animation:zoom 9s cubic-bezier(.2,.6,.2,1) forwards}}
@keyframes zoom{{to{{transform:none}}}}
.hero::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,14,23,.55),rgba(11,14,23,0) 25%,rgba(11,14,23,0) 55%,var(--yami) 100%)}}
.ttl{{position:absolute;left:0;right:0;bottom:clamp(30px,7vh,70px);z-index:2;text-align:center;padding:0 20px}}
.ttl small{{display:block;font:500 11px/1 "Cormorant Garamond",serif;letter-spacing:.55em;padding-left:.55em;color:var(--kin);margin-bottom:16px}}
.ttl h1{{margin:0;font-weight:300;font-size:clamp(40px,5.4vw,64px);line-height:1.2;letter-spacing:.3em;padding-left:.3em;text-shadow:0 2px 24px rgba(0,0,0,.6)}}
.ttl p{{margin:14px 0 0;font-size:14px;letter-spacing:.14em;color:#ddd4c2}}
.wrap{{max-width:820px;margin:0 auto;padding:0 22px}}
.lead{{text-align:center;padding:clamp(40px,7vh,80px) 0 10px}}
.lead p{{margin:0 0 .4em;font-size:16px;line-height:2.2;letter-spacing:.08em;color:#ddd4c2}}
.sen{{display:block;width:1px;height:56px;margin:34px auto;background:linear-gradient(transparent,rgba(194,161,101,.7),transparent)}}
.h{{display:flex;align-items:center;justify-content:center;gap:16px;margin:clamp(50px,9vh,90px) 0 30px;font-size:15px;letter-spacing:.5em;padding-left:.5em;color:var(--kin)}}
.h::before,.h::after{{content:"";width:46px;height:1px;background:linear-gradient(90deg,transparent,rgba(194,161,101,.6))}}
.h::after{{transform:scaleX(-1)}}
/* 2026-12-13 施設長の指示: 英語の見出し(How Meihodo began など)がスマホで2行に折れて左寄りに見える → 字間を詰めて中央にそろえる */
html[lang="en"] .h{{letter-spacing:.24em;padding-left:.24em;text-align:center;line-height:1.7}}
.h::before,.h::after{{flex:0 0 auto}}
@media (max-width:600px){{html[lang="en"] .h{{font-size:14.5px;letter-spacing:.14em;padding-left:.14em;gap:12px}}html[lang="en"] .h::before,html[lang="en"] .h::after{{width:34px}}}}
.body p{{margin:0 0 1.1em;font-size:15px;line-height:2.15;letter-spacing:.05em;color:#d9d0be}}
.learn{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0 34px;counter-reset:mn;margin-top:8px}}
.learn div{{position:relative;padding:0 6px;text-align:center;counter-increment:mn}}
.learn div::before{{content:counter(mn,cjk-ideographic);display:block;font:400 30px/1 "Noto Serif JP",serif;color:var(--kin);opacity:.9;margin-bottom:16px}}
.learn div+div::after{{content:"";position:absolute;left:-17px;top:8px;bottom:8px;width:1px;background:linear-gradient(180deg,transparent,var(--line) 25%,var(--line) 75%,transparent)}}
.learn b{{display:block;font-weight:500;font-size:16.5px;letter-spacing:.2em;padding-left:.2em;margin-bottom:14px}}
.learn b::after{{content:"";display:block;width:26px;height:1px;background:var(--kin);margin:14px auto 0;opacity:.7}}
.learn span{{display:block;font-size:13.5px;line-height:2.05;color:#cfc6b4}}
@media (max-width:760px){{.learn{{grid-template-columns:1fr;gap:0;margin-top:0;border-top:1px solid var(--line)}}.learn div+div::after{{display:none}}
 .learn div{{display:grid;grid-template-columns:40px 1fr;column-gap:16px;align-items:start;text-align:left;padding:20px 4px;border-bottom:1px solid var(--line)}}
 .learn div::before{{grid-row:1/3;margin:3px 0 0;font-size:23px;text-align:center}}
 .learn b{{margin:0 0 6px;padding-left:0;font-size:16px;letter-spacing:.14em}}.learn b::after{{display:none}}
 .learn span{{font-size:14px;line-height:1.9}}}}
.flow{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1px;margin:0;padding:0;list-style:none;background:var(--line);border:1px solid var(--line)}}
.flow li{{background:var(--yami);padding:18px 6px;text-align:center;font-size:13.5px;letter-spacing:.04em;white-space:nowrap}}
.flow2{{margin:0;padding:0;list-style:none;border-top:1px solid var(--line)}}
.flow2 li{{display:grid;grid-template-columns:54px 1fr;gap:6px 18px;align-items:baseline;padding:22px 4px;border-bottom:1px solid var(--line)}}
.flown{{margin:14px 4px 0;font-size:12.5px;line-height:1.9;color:rgba(255,255,255,.62)}}
.flow2 b{{font:500 26px/1 "Cormorant Garamond",serif;color:var(--kin);text-align:center}}
.flow2 strong{{display:block;font-weight:500;font-size:17px;letter-spacing:.14em;margin-bottom:6px}}
.flow2 span{{display:block;font-size:14px;line-height:1.95;color:rgba(255,255,255,.78)}}
.flow b{{display:block;font:500 12px/1 "Cormorant Garamond",serif;color:var(--kin);margin-bottom:8px}}
.price{{border-top:1px solid var(--line)}}
.price div{{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:16px;align-items:baseline;padding:16px 4px;border-bottom:1px solid var(--line)}}
.price dt{{font-size:14px;letter-spacing:.08em;color:#ddd4c2}}
.price dd{{margin:0;font-size:20px;letter-spacing:.06em;white-space:nowrap}}
.price dd small{{font-size:12px;color:var(--kami2);margin-left:6px}}
.facts{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-top:18px}}
.facts div{{border:1px solid var(--line);padding:14px 16px;text-align:center}}
.facts dt{{font-size:12px;letter-spacing:.2em;color:var(--kin)}}
.facts dd{{margin:4px 0 0;font-size:16px;letter-spacing:.1em}}
.notes{{margin:26px 0 0;padding:0;list-style:none}}
.notes li{{position:relative;padding:8px 0 8px 1.4em;font-size:14px;line-height:1.95;color:#cfc6b4;border-bottom:1px dashed rgba(194,161,101,.12)}}
.notes li::before{{content:"";position:absolute;left:.2em;top:1.15em;width:6px;height:6px;border:1px solid var(--kin);transform:rotate(45deg)}}
.book{{text-align:center;margin:clamp(50px,9vh,90px) 0 20px;padding:clamp(20px,4vh,36px) 0}}   /* 2026-12-13 施設長の指示: 予約・お問い合わせの欄は四角で囲わない */
.book p{{margin:0 0 22px;font-size:14px;line-height:2;letter-spacing:.06em;color:#d6cdbb}}
.bk{{display:inline-flex;align-items:center;justify-content:center;gap:14px;min-height:54px;min-width:min(100%,300px);padding:0 30px;border:1px solid var(--kin);background:rgba(194,161,101,.12);font-size:15px;letter-spacing:.3em;color:var(--kami);transition:background .6s}}
.bk i{{display:block;width:28px;height:1px;background:var(--kin);transition:width .6s}}
.bk:hover{{background:rgba(194,161,101,.22)}}.bk:hover i{{width:44px}}
.book small{{display:block;margin-top:14px;font-size:12px;color:var(--kami2);letter-spacing:.06em}}
.book .bk.bka{{display:inline-flex;flex-direction:column;align-items:center;gap:10px;min-width:0;min-height:0;max-width:100%;padding:14px 8px 16px;border:0;background:none;color:var(--kami);touch-action:manipulation}}
.book .bka .m{{font-size:18px;line-height:1.6;letter-spacing:.3em;padding:0 0 14px .3em;background:linear-gradient(#c2a165,#c2a165) 50% 100%/100% 1px no-repeat;transition:color .3s}}
.book .bka .s{{font-size:11.5px;letter-spacing:.2em;color:#c2a165}}
.book .bka:hover .m{{color:#c2a165}}
@media (min-width:1025px){{.book .bk.bka{{border:0;padding:14px 8px 16px;min-height:0}}.book .bka .m{{font-size:21px}}.book .bka .s{{font-size:13px}}}}
.book .qd{{display:flex;align-items:center;justify-content:center;gap:14px;margin:30px auto 24px}}
.book .qd i{{display:block;width:60px;height:1px;background:linear-gradient(90deg,transparent,rgba(194,161,101,.55))}}.book .qd i:last-child{{transform:scaleX(-1)}}
.book .qd b{{display:block;width:7px;height:7px;border:1px solid #c2a165;transform:rotate(45deg)}}
.book .qa p{{margin:0 0 20px;font-size:13.5px;line-height:2.1;letter-spacing:.12em;color:#cfc6b4}}
.book .qr{{display:flex;justify-content:center;align-items:center}}
.book .qr a{{display:flex;flex-direction:column;align-items:center;gap:10px;min-width:118px;padding:8px 22px;color:var(--kami);font-size:13.5px;letter-spacing:.22em;transition:color .3s;touch-action:manipulation}}
.book .qr a:hover{{color:#c2a165}}
.book .qr svg{{width:26px;height:26px;fill:none;stroke:#c2a165;stroke-width:1;stroke-linejoin:round}}
.book .qr .sep{{width:1px;height:46px;background:rgba(194,161,101,.35)}}
.book .qa small{{margin-top:14px;letter-spacing:.14em}}
.others{{display:flex;flex-wrap:wrap;justify-content:center;gap:0;margin:40px auto 0}}
.others a{{padding:10px 14px;font-size:14px;letter-spacing:.2em;color:var(--kami2)}}
.others a:hover{{color:var(--kami)}}
.others a+a{{border-left:1px solid var(--line)}}
.foot{{text-align:center;padding:50px 18px 60px;font-size:12px;letter-spacing:.1em;color:rgba(167,157,137,.7);line-height:2}}
.foot .note{{display:block;font-size:11px;opacity:.7}}
@media (max-width:600px){{
 .learn{{grid-template-columns:minmax(0,1fr)}}
 .price dd{{font-size:18px}}
 .ttl h1{{font-size:40px}}
 .lead p{{font-size:15px;letter-spacing:.05em}}
}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
</style>
</head>
<body>
'''

# 2026-12-18 施設長の指示: お宿の各ページに「ご宿泊の方は滝行に無料で参加できます」を入れ、滝行のページへつなぐ(時間は書かない。滝行のページで案内する)
TKN_T = {'ja': ('ご宿泊のお客様は、毎週金曜日の朝6時半から敷地内のお滝場で行う滝行に、無料でご参加いただけます（前日までにお知らせください）。', '滝行について見る'),
         'en': ('Guests staying at Meihodo can join the Friday morning takigyo (waterfall practice, from 6:30 a.m.) at the waterfall on the grounds free of charge. Please let us know by the day before.', 'About takigyo'),
         'zh-cn': ('住宿的客人可免费参加每周五早上6点半开始、在园内瀑布场进行的瀑布修行（请于前一天告知）。', '查看瀑布修行'),
         'zh-tw': ('住宿的客人可免費參加每週五早上6點半開始、在園內瀑布場進行的瀑布修行（請於前一天告知）。', '查看瀑布修行'),
         'ko': ('숙박 고객은 매주 금요일 아침 6시 30분부터 부지 안 폭포장에서 진행하는 폭포 수행에 무료로 참여하실 수 있습니다(전날까지 알려 주세요).', '폭포 수행 보기')}
# 2026-12-21 増元: 棟のページでも、鳴鳳堂が武道と日本文化の体験施設で、その敷地に泊まれることを最初に伝える
YCTX_T = {'ja': '鳴鳳堂は、武道と日本文化を体験できる施設です。その敷地の中に建つ、一棟貸しの宿です。',
          'en': 'Meihodo is a place to practise Japanese martial arts and traditional culture. This is a private villa on its grounds.',
          'zh-cn': '鸣凤堂是可以体验武道与日本文化的设施。这是建在园内的整栋包租住宿。',
          'zh-tw': '鳴鳳堂是可以體驗武道與日本文化的設施。這是建在園內的整棟包租住宿。',
          'ko': '메이호도는 무도와 일본 문화를 체험할 수 있는 시설입니다. 그 부지 안에 있는 독채 숙소입니다.'}
YADO_CSS = '''<style>
.yctx span{display:inline-block}
.yctx{margin:0 auto 26px;max-width:34em;text-align:center;font-size:14px;line-height:2.1;letter-spacing:.08em;color:#c2a165}
.tkn{margin:34px 0 0;padding:18px 20px;border:1px solid rgba(194,161,101,.28);font-size:14px;line-height:2;letter-spacing:.05em;color:#cfc6b4;text-align:center}
.tkn a{display:inline-block;margin-top:6px;padding:2px 2px 6px;letter-spacing:.2em;color:var(--kami);background:linear-gradient(#c2a165,#c2a165) 50% 100%/100% 1px no-repeat}
.gal{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.gal button{position:relative;aspect-ratio:3/2;padding:0;border:0;background:#05070c;cursor:zoom-in;overflow:hidden}
.gal img{width:100%;height:100%;object-fit:cover;display:block;filter:saturate(.92) brightness(.92);transition:transform 1.2s ease,filter .8s}
.gal button:hover img{transform:scale(1.04);filter:none}
.gal button:focus-visible{outline:1px solid var(--kin);outline-offset:2px}
.info{border-top:1px solid var(--line)}
.info div{display:grid;grid-template-columns:5.5em minmax(0,1fr);gap:14px;padding:13px 2px;border-bottom:1px solid var(--line)}
.info dt{font-size:12px;letter-spacing:.2em;color:var(--kin);padding-top:3px}
.info dd{margin:0;font-size:14.5px;line-height:1.85;color:#ddd4c2}
.madori{display:block;background:#f4f1ea;padding:14px;margin:8px 0 6px;cursor:zoom-in}.madori img{display:block;width:100%;max-height:620px;object-fit:contain}
.mnote{font-size:12px;color:var(--kami2,#a79d89);margin:0 0 10px}
.tags{display:flex;flex-wrap:wrap;gap:8px;margin:0;padding:0;list-style:none}
.tags li{padding:6px 12px;border:1px solid var(--line);font-size:13px;letter-spacing:.06em;color:#d6cdbb}
.sub{margin:28px 0 12px;font-size:13px;letter-spacing:.24em;color:var(--kin)}
.plans{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border:1px solid var(--line)}
.plans button{min-height:48px;padding:6px 4px;border:0;border-right:1px solid var(--line);background:none;font-size:13.5px;letter-spacing:.08em;color:var(--kami2);cursor:pointer}
.plans button:last-child{border-right:0}
.plans button[aria-selected=true]{color:var(--kami);background:rgba(194,161,101,.12);box-shadow:inset 0 -1px 0 var(--kin)}
.pv{padding:28px 6px 6px;text-align:center}
.pv b{display:block;font-weight:300;font-size:clamp(30px,4vw,40px);letter-spacing:.06em}
.pv span{display:block;margin-top:4px;font-size:12px;color:var(--kami2)}
.pv p{margin:16px auto 0;max-width:34em;font-size:14px;line-height:2;color:#d6cdbb}
.lb{position:fixed;inset:0;z-index:50;display:none;align-items:center;justify-content:center;background:rgba(5,7,12,.94)}
.lb.on{display:flex}
.lb img{max-width:94vw;max-height:84vh;object-fit:contain}
.lb button{position:absolute;min-width:48px;min-height:48px;border:0;background:none;font-size:26px;color:var(--kami);cursor:pointer}
.lb .x{top:12px;right:12px}.lb .pr{left:6px;top:50%}.lb .nx{right:6px;top:50%}
@media (max-width:600px){.gal{grid-template-columns:repeat(2,minmax(0,1fr))}.plans{grid-template-columns:repeat(2,minmax(0,1fr))}.plans button:nth-child(2){border-right:0}.plans button:nth-child(-n+2){border-bottom:1px solid var(--line)}}
</style>
'''

PAGE_CSS = '''<style>
.ph2{padding:clamp(110px,18vh,170px) 22px clamp(30px,5vh,50px);text-align:center}
.ph2 small{display:block;font:500 11px/1 "Cormorant Garamond",serif;letter-spacing:.55em;padding-left:.55em;color:var(--kin);margin-bottom:16px}
.ph2 h1{margin:0;font-weight:300;font-size:clamp(30px,4vw,44px);letter-spacing:.3em;padding-left:.3em}
.nl{margin:0;padding:0;list-style:none;border-top:1px solid var(--line)}
.nl a{display:block;padding:26px 6px;border-bottom:1px solid var(--line);transition:background .5s}
.nl a:hover{background:rgba(194,161,101,.05)}
.nl .m{display:flex;gap:14px;align-items:center;font-size:12px;letter-spacing:.12em;color:var(--kami2)}
.nl .m span{padding:2px 10px;border:1px solid rgba(194,161,101,.4);color:var(--kin)}
.nl b{display:block;margin:10px 0 8px;font-weight:400;font-size:17px;line-height:1.7;letter-spacing:.06em}
.nl p{margin:0;font-size:13.5px;line-height:1.95;color:#cfc6b4}
.ar h1{margin:14px 0 30px;font-weight:300;font-size:clamp(22px,2.8vw,30px);line-height:1.7;letter-spacing:.08em}
.ar .m{font-size:12.5px;letter-spacing:.12em;color:var(--kami2)}
.ar p{margin:0 0 1.1em;font-size:15px;line-height:2.1;letter-spacing:.04em;color:#d9d0be}
.ar h3{margin:40px 0 14px;font-weight:500;font-size:16px;letter-spacing:.16em;color:var(--kami)}
.ar a{text-decoration:underline;text-underline-offset:4px;text-decoration-color:rgba(194,161,101,.6)}
.kv{margin:0 0 1.2em;border-top:1px solid var(--line)}
.kv div{display:grid;grid-template-columns:minmax(0,13em) minmax(0,1fr);gap:14px;padding:12px 4px;border-bottom:1px solid var(--line)}
.kv dt{font-size:13px;color:var(--kin);letter-spacing:.06em}.kv dd{margin:0;font-size:14px;color:#ddd4c2}
.back2{display:inline-flex;margin-top:40px;min-height:44px;align-items:center;font-size:13px;letter-spacing:.2em;color:var(--kami2)}
.fq h2{margin:54px 0 10px;font-weight:400;font-size:15px;letter-spacing:.3em;color:var(--kin)}
.fq details{border-bottom:1px solid var(--line)}
.fq details:first-of-type{border-top:1px solid var(--line)}
.fq summary{position:relative;list-style:none;cursor:pointer;padding:18px 40px 18px 2.2em;font-size:15px;line-height:1.8;letter-spacing:.04em}
.fq summary::-webkit-details-marker{display:none}
.fq summary::before{content:"問";position:absolute;left:0;top:18px;font-size:13px;color:var(--kin)}
.fq summary::after{content:"";position:absolute;right:8px;top:28px;width:9px;height:9px;border-right:1px solid var(--kin);border-bottom:1px solid var(--kin);transform:rotate(45deg);transition:transform .5s}
.fq details[open] summary::after{transform:rotate(-135deg);top:32px}
.fq .a{position:relative;padding:0 8px 22px 2.2em;font-size:14px;line-height:2;color:#d6cdbb}
.fq .a::before{content:"答";position:absolute;left:0;top:0;font-size:13px;color:var(--kami2)}
.fq .a a{text-decoration:underline;text-underline-offset:4px;text-decoration-color:rgba(194,161,101,.6)}
.toc{display:flex;flex-wrap:wrap;justify-content:center;gap:0;margin:0 auto}
.toc a{padding:8px 12px;font-size:13px;letter-spacing:.14em;color:var(--kami2)}
.toc a:hover{color:var(--kami)}
@media (max-width:600px){.kv div{grid-template-columns:minmax(0,1fr);gap:2px}}
</style>
'''


def load(lang):
    C = {}
    exec(open(f'{G}/content_ja.py').read(), C)
    if lang != 'ja':
        T = {}
        exec(open(f'{G}/content_{lang.replace("-","")}.py').read(), T)
        for k, v in T.items():
            if k.startswith('__'): continue
            if k == 'EXP_T':
                for o in C['EXP']: o.update(v.get(o['s'], {}))
            elif k == 'ROOMS_T':
                for o in C['ROOMS']: o.update(v.get(o['k'], {}))
            elif k == 'EQ_MAP':
                for o in C['ROOMS']: o['eq'] = [v.get(x, x) for x in o['eq']]
            elif isinstance(v, dict) and isinstance(C.get(k), dict) and k in ('S','L','SHOKU','SHORT','ROOM_ALT','PLAN_DESC'):
                C[k] = {**C[k], **v}
            else:
                C[k] = v
    C['LANGKEY'] = lang
    return C

def ph(text, cjk):
    if not cjk: return E(text)
    parts = [p for p in re.split(r'(?<=[、，])', text) if p]
    return ''.join(f'<span class="nw">{E(p)}</span>' for p in parts)

import legal as LEGAL
import plans as PLANSM
import extra as EXTRAM
import near as NEARM
import photo_alt as PALT

# Google アナリティクス(GA4)。測定IDは公開情報。プライバシーポリシーの「アクセス解析」と対で入れている。
# 2026-12-15 施設長の指示: 自分たちの訪問をHP分析から外す。業務管理(同じ meihodo.com)を開いた端末に付く印 mh_staff、または ?staff=1 で印を付けた端末、meihodo.com 以外(手元の確認)では数えない。?staff=0 で印を消す
GA_TAG = """<script async src="https://www.googletagmanager.com/gtag/js?id=G-2VZCDHKERH"></script>
<script>(function(){try{var q=new URLSearchParams(location.search).get('staff'),s=localStorage;if(q==='1')s.setItem('mh_staff','1');if(q==='0')s.removeItem('mh_staff');if(s.getItem('mh_staff')==='1'||!/meihodo\\.com$/.test(location.hostname))window['ga-disable-G-2VZCDHKERH']=true}catch(e){}})()</script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-2VZCDHKERH');</script>
"""

# 戻ったときに、元のスクロール位置へ戻す(「← 入口へ」などの戻るリンクと、ブラウザの戻るの両方)。
KEEP_Y = """<script>
(function(){try{
var N=function(p){return 'mh-y:'+p.replace(/\\/(index\\.html)?$/,'').replace(/\\.html$/,'')},K=N(location.pathname),S=sessionStorage;
var e=performance.getEntriesByType&&performance.getEntriesByType('navigation')[0],bf=e&&e.type==='back_forward';
var want=S.getItem('mh-back')===K;S.removeItem('mh-back');
var sv=function(){S.setItem(K,String(Math.round(scrollY)))};
if(bf||want){var y=+S.getItem(K)||0;if(y>0){if(want&&'scrollRestoration' in history)history.scrollRestoration='manual';
var n=0,go=function(){scrollTo({top:y,left:0,behavior:'instant'});if(++n<15&&Math.abs(scrollY-y)>2)setTimeout(go,70)};go();addEventListener('load',go)}}
addEventListener('pagehide',sv);
document.addEventListener('click',function(ev){var a=ev.target.closest&&ev.target.closest('a[href]');if(!a)return;sv();
if(a.classList.contains('back')||a.id==='hb'||(a.closest('header.top')&&!a.closest('.lang'))){try{var T=N(new URL(a.href).pathname);if(T!==K)S.setItem('mh-back',T)}catch(x){}}},true);
}catch(x){}})();
</script>
"""
TAP_CSS = """<style>
a,button,summary,label,select{-webkit-tap-highlight-color:rgba(194,161,101,.2);touch-action:manipulation}
a:active,button:active,summary:active{opacity:.55!important;transition:none!important}
.sf .fl a,.lang a,.sf .nt a,a.tl,a.back{position:relative}
.sf .fl a::before,.lang a::before,.sf .nt a::before,a.tl::before,a.back::before{content:"";position:absolute;inset:-13px -9px}
.nr-ln a{min-height:44px}
</style>
"""
_HOV = re.compile(r'([^{}]+:hover[^{}]*\{[^{}]*\})')
def _split_sel(sel):
    out, d, cur = [], 0, ''
    for ch in sel:
        if ch == '(': d += 1
        elif ch == ')': d -= 1
        if ch == ',' and d == 0: out.append(cur); cur = ''
        else: cur += ch
    out.append(cur); return out
def _hov1(h):
    # 2026-12-14 施設長: スマホでボタンを2回押さないと進まない。:hover はマウスのある端末だけに効かせる(混ざった指定も分ける)
    r = h.group(1); sel, body = r.split('{', 1)
    pre = ''
    if '*/' in sel: i = sel.rindex('*/') + 2; pre, sel = sel[:i], sel[i:]
    if sel.lstrip().startswith('@'): return r
    parts = _split_sel(sel); hv = [x for x in parts if ':hover' in x]; nh = [x for x in parts if ':hover' not in x]
    w = '@media (hover:hover){' + ','.join(x.strip() for x in hv) + '{' + body + '}'
    return pre + (','.join(nh) + '{' + body + w if nh else w)
def hover_only(t):
    """:hover は、マウスのある端末だけに効かせる(スマホで押した後に色が残る・反応が鈍く感じるのを防ぐ)"""
    return re.sub(r'(<style[^>]*>)(.*?)(</style>)', lambda m: m.group(1) + _HOV.sub(_hov1, m.group(2)) + m.group(3), t, flags=re.S)
def cancel_block(C):
    K = LEGAL.CANCEL[C['LANGKEY']]
    ans = next((a for _, qs in C['FAQ'] for q, a in qs if K['q'].lower() in q.lower()), None)
    assert ans, 'cancellation FAQ entry not found for ' + C['LANGKEY']
    rows = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % tuple(re.split(r'[：:]\s*', r, maxsplit=1)) for r in ans.split('<br>'))
    return ('<section class="cxl f" id="cancel"><small>%s</small><h2>%s</h2><p>%s</p><dl>%s</dl>'
            '<a class="more" href="faq.html">%s →</a></section>') % (K['small'], E(K['h']), E(K['lead']), rows, E(K['more']))

def page_parts(C, P):
    def fill(s):
        S = C['S']
        for k, v in S.items(): s = s.replace('{{'+k+'}}', v)
        s = s.replace('{{acc_foot}}', C['ACCESS']['foot'])
        s = s.replace('{{privacy_foot}}', LEGAL.PRIVACY[C['LANGKEY']]['foot']).replace('{{cancel_block}}', cancel_block(C))
        s = s.replace('{{contact_foot}}', EXTRAM.T[C['LANGKEY']]['c_foot']).replace('{{company_foot}}', EXTRAM.T[C['LANGKEY']]['co_foot']).replace('{{youtube}}', EXTRAM.YOUTUBE).replace('{{around_foot}}', NEARM.T[C['LANGKEY']]['foot'])
        s = s.replace('{{about_go}}', C['ABOUT']['go']).replace('{{about_alt}}', C['ABOUT']['alt']).replace('{{about_txt}}', C['ABOUT']['top_txt']).replace('{{about_h}}', C['ABOUT']['top_h']).replace('{{about_note}}', C['ABOUT']['top_note'])
        s = s.replace('{{takigyo_guide}}', {'ja': '滝行部の活動', 'en': 'Takigyo group', 'zh-cn': '瀑布修行部的活动', 'zh-tw': '瀑布修行部的活動', 'ko': '폭포 수행부 활동'}[C['LANGKEY']])   # 2026-12-18 施設長の指示: ご案内に滝行部の活動・Instagram・YouTube
        return s.replace('{{aso}}', C['ASO']).replace('{{P}}', P).replace('{{livelang}}', C['LIVELANG'])
    foot = fill(open(f'{G}/tpl/foot.html').read())
    bb = fill(open(f'{G}/tpl/bookbar.html').read())
    return fill, foot, bb

TEL_RE = re.compile(r'0967-24-5090')
MAIL_RE = re.compile(r'meihodoliving@gmail\.com')
def linkify(t):
    """Make the phone number and email tappable wherever they appear as visible text."""
    out, skip, n = [], 0, 0
    for tok in re.split(r'(<[^>]+>)', t):
        if tok.startswith('<'):
            m = re.match(r'<(/?)(script|style|title|a|head|textarea|button|select)\b', tok, re.I)
            if m: skip += -1 if m.group(1) else 1
        elif skip <= 0 and tok:
            k = tok
            tok = TEL_RE.sub('<a class="tl" href="tel:+81967245090">0967-24-5090</a>', tok)
            tok = MAIL_RE.sub('<a class="tl" href="mailto:meihodoliving@gmail.com">meihodoliving@gmail.com</a>', tok)
            n += tok != k
        out.append(tok)
    t = ''.join(out)
    if n: t = t.replace('</head>', '<style>a.tl{color:inherit;text-decoration:underline;text-underline-offset:4px;text-decoration-color:rgba(194,161,101,.5)}</style></head>', 1)
    return t

FONTS = {'zh-cn': 'Noto Serif SC', 'zh-tw': 'Noto Serif TC', 'ko': 'Noto Serif KR'}
def post(t, lang, fname):
    if lang in FONTS:
        f = FONTS[lang]
        t = t.replace('family=Noto+Serif+JP:wght@200;300;500', 'family=' + f.replace(' ', '+') + ':wght@200;300;500&family=Noto+Serif+JP:wght@200;300;500')
        t = t.replace('"Noto Serif JP",serif', '"' + f + '","Noto Serif JP",serif')
    if lang in ('zh-cn', 'zh-tw', 'ko'):
        t = t.replace('・', '·')
    if lang != 'ja':
        for w in ['道', '宿', '食', '鳴鳳堂']:
            t = t.replace(f'<h2>{w}</h2>', f'<h2 lang="ja">{w}</h2>').replace(f'<h1 class="f">{w}</h1>', f'<h1 class="f" lang="ja">{w}</h1>')
        t = t.replace('</head>', '<style>[lang="ja"]{font-family:"Noto Serif JP",serif}' + ('body{word-break:keep-all;overflow-wrap:anywhere}' if lang == 'ko' else '') + '</style></head>', 1)
    t = linkify(t)
    t = t.replace('</head>', '<link rel="icon" href="/favicon.ico?v=2" sizes="48x48"><link rel="icon" type="image/png" sizes="192x192" href="/images/hp/favicon-192.png?v=2"><link rel="apple-touch-icon" href="/apple-touch-icon.png?v=2"></head>', 1)
    a = []
    for code, lab in LANGS:
        if code == lang: a.append(f'<a aria-current="true">{lab}</a>')
        else:
            p = ('' if lang == 'ja' else '../') + ('' if code == 'ja' else code + '/') + fname
            a.append(f'<a href="{p}" hreflang="{code}">{lab}</a>')
    t = t.replace('<span class="nt">', '<span class="fl">' + ''.join(a) + '</span><span class="nt">', 1)
    if '.fl a' not in t:
        t = t.replace('</head>', '<style>.sf .fl{display:flex;justify-content:center;gap:18px;margin:0 0 14px;font-size:12px;letter-spacing:.12em}.sf .fl a{color:inherit;text-decoration:none;opacity:.7}.sf .fl a[aria-current]{opacity:1;border-bottom:1px solid currentColor}</style></head>', 1)
    return t

# ---- 左下の ≡ メニュー（owner, 2026-12-11: 予約ボタンと同じタイミングで出す。開いていてもページはスクロールできる）
SIDE_T = {
 'ja':    dict(home='トップページへ', n_exp='体験', n_stay='宿泊', n_dine='料亭', n_book='ご予約', up='上へ', a_up='ページの上へ戻る', menu='メニュー', about='鳴鳳堂について', exp='体験について', stay='宿泊について', dine='料亭について', acc='アクセスのご案内', gmap='Googleマップで開く'),
 'en':    dict(home='Home', n_exp='Experiences', n_stay='Stay', n_dine='Dining', n_book='Book', up='Top', a_up='Back to top', menu='Menu', about='About Meihodo', exp='Experiences', stay='Stay', dine='Dining', acc='Access', gmap='Open in Google Maps'),
 'zh-cn': dict(home='返回首页', n_exp='体验', n_stay='住宿', n_dine='料亭', n_book='预约', up='顶部', a_up='返回页面顶部', menu='菜单', about='关于鸣凤堂', exp='体验', stay='住宿', dine='料亭', acc='交通指南', gmap='在Google地图中打开'),
 'zh-tw': dict(home='返回首頁', n_exp='體驗', n_stay='住宿', n_dine='料亭', n_book='預約', up='頂部', a_up='返回頁面頂部', menu='選單', about='關於鳴鳳堂', exp='體驗', stay='住宿', dine='料亭', acc='交通指南', gmap='在Google地圖中開啟'),
 'ko':    dict(home='홈으로', n_exp='체험', n_stay='숙박', n_dine='요정', n_book='예약', up='위로', a_up='페이지 맨 위로', menu='메뉴', about='메이호도 소개', exp='체험', stay='숙박', dine='요정', acc='오시는 길', gmap='Google 지도에서 열기'),
}
SIDE_CSS = """<style id="hmcss">
.hm{position:fixed;left:max(16px,env(safe-area-inset-left));bottom:max(18px,env(safe-area-inset-bottom));z-index:42;width:60px;height:60px;padding:0;border-radius:50%;border:1px solid rgba(236,228,211,.6);background:rgba(11,14,23,.55);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;opacity:0;pointer-events:none;transition:opacity .45s,background .3s,border-color .3s;touch-action:manipulation;-webkit-tap-highlight-color:transparent}
.hm::before{content:"";position:absolute;inset:-12px}
.hm.on{opacity:1;pointer-events:auto}.hm i{display:block;width:22px;height:1px;background:#ece4d3;transition:transform .3s,opacity .3s}
.hm.open{background:rgba(11,14,23,.9);border-color:#ece4d3}.hm.open i:nth-child(1){transform:translateY(7px) rotate(45deg)}.hm.open i:nth-child(2){opacity:0}.hm.open i:nth-child(3){transform:translateY(-7px) rotate(-45deg)}
.hmd{position:fixed;left:0;top:0;bottom:0;z-index:41;width:min(76vw,320px);padding:34px 0 110px;overflow-y:auto;overscroll-behavior:contain;background:rgba(11,14,23,.66);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);border-right:1px solid rgba(194,161,101,.3);transform:translateX(-102%);visibility:hidden;transition:transform .35s ease,visibility 0s .35s;font-family:"Noto Serif JP",serif;text-align:left}
.hmd.open{transform:none;visibility:visible;transition:transform .35s ease}
.hmd b{display:block;margin:0 0 6px;padding:0 26px;font:400 11.5px/1 "Cormorant Garamond",serif;letter-spacing:.42em;color:#c2a165}
.hmd b+a{border-top:1px solid rgba(194,161,101,.22)}
.hmd a{display:flex;align-items:center;justify-content:space-between;gap:14px;min-height:54px;padding:0 26px;border-bottom:1px solid rgba(194,161,101,.16);font-size:15px;line-height:1.4;letter-spacing:.14em;color:#ece4d3;text-decoration:none;touch-action:manipulation}
.hmd a small{flex:none;font:400 11px/1 "Cormorant Garamond","Noto Serif JP",serif;letter-spacing:.3em;color:rgba(194,161,101,.85)}
.hmd a:hover,.hmd a:active{background:rgba(194,161,101,.1)}
.hmd .gap{height:26px}
@media (min-width:1025px){.hm{width:84px;height:84px;gap:8px}.hm i{width:30px}.hm.open i:nth-child(1){transform:translateY(9px) rotate(45deg)}.hm.open i:nth-child(3){transform:translateY(-9px) rotate(-45deg)}.hmd{width:360px;padding-top:44px}.hmd a{min-height:62px;font-size:18px;padding:0 34px}.hmd b{padding:0 34px;font-size:13px}}
@media (prefers-reduced-motion:reduce){.hm,.hmd,.hm i{transition:none}}
/* 2026-12-13 施設長の指示: トップ以外のページは、スマホで右下(≡の反対側)に丸い「トップ」ボタンを出す */
.hb{display:none}
@media (max-width:1024px){
.hb{display:flex;position:fixed;right:max(16px,env(safe-area-inset-right));bottom:max(18px,env(safe-area-inset-bottom));z-index:42;width:60px;height:60px;border-radius:50%;border:1px solid rgba(236,228,211,.6);background:rgba(11,14,23,.55);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);flex-direction:column;align-items:center;justify-content:center;gap:3px;color:#ece4d3;text-decoration:none;font-family:"Noto Serif JP",serif;opacity:0;pointer-events:none;transition:opacity .45s;touch-action:manipulation;-webkit-tap-highlight-color:transparent}
.hb::before{content:"";position:absolute;inset:-12px}
.hb.on{opacity:1;pointer-events:auto}
.hb svg{display:block;width:22px;height:16px;fill:none;stroke:#ece4d3;stroke-width:1.1}
.hb span{font-size:10px;line-height:1;letter-spacing:.12em;white-space:nowrap}
.hb:active{background:rgba(11,14,23,.9)}
}
@media (prefers-reduced-motion:reduce){.hb{transition:none}}
.gn{display:none}
/* 2026-12-12 施設長の指示: スマホも理念を過ぎたら上に帯(ロゴ・体験・宿泊・料亭・ご予約)を出す。右下の丸い予約ボタンは出さない */
@media (max-width:1024px){
.bb{display:none!important}
.gn{display:flex;position:fixed;left:0;right:0;top:0;z-index:39;align-items:center;justify-content:flex-end;gap:16px;padding:calc(env(safe-area-inset-top) + 8px) 14px 10px 12px;font-family:"Noto Serif JP",serif;pointer-events:none;opacity:0;transition:opacity .5s;background:linear-gradient(rgba(11,14,23,.88),rgba(11,14,23,.62) 72%,rgba(11,14,23,0));-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px)}
.gn.s{opacity:1}
.gn .lg{margin-right:auto;padding:0}.gn .lg img{display:block;height:38px;width:auto}
.gn a{display:block;color:#ece4d3;text-decoration:none;font-weight:200;font-size:13.5px;letter-spacing:.14em;padding:10px 0;white-space:nowrap}
.gn.s a{pointer-events:auto}
.gn>a.tp2{display:none}
.gn .lf{display:none}
.gn .gl{display:none}
.gn .rsvw{position:relative}
.gn button.rsv{display:block;font:inherit;font-weight:200;font-size:13px;letter-spacing:.16em;color:#c2a165;padding:8px 12px;border:1px solid rgba(194,161,101,.5);background:rgba(11,14,23,.5);cursor:pointer;white-space:nowrap}
.gn.s button.rsv{pointer-events:auto}
.gn button.rsv{border:0;padding:8px 2px 9px;background:linear-gradient(#c2a165,#c2a165) 50% 100%/0 1px no-repeat;transition:background-size .4s}.gn .rsvw.open button.rsv{background-size:100% 1px}
.gn .rsvm{display:none;position:absolute;right:0;top:calc(100% + 8px);flex-direction:column;border:1px solid rgba(194,161,101,.4);background:rgba(11,14,23,.95)}
.gn.s .rsvw.open .rsvm{display:flex}
.gn .rsvm a{padding:15px 20px;font-size:14px;letter-spacing:.14em}
.gn .rsvm a+a{border-top:1px solid rgba(194,161,101,.2)}
}
@media (max-width:400px){.gn{gap:12px;padding-left:10px;padding-right:10px}.gn a{letter-spacing:.08em}.gn .lg img{height:34px}.gn button.rsv{padding:8px 9px;letter-spacing:.1em}}
@media (max-width:374px){.gn{gap:9px}.gn a{font-size:12.5px;letter-spacing:.04em}.gn .lg img{height:30px}}
html[lang="en"] .gn a,html[lang="en"] .gn button.rsv{letter-spacing:.02em}@media (max-width:420px){html[lang="en"] .gn a{font-size:12px}html[lang="en"] .gn{gap:9px}}
/* 2026-12-18 施設長の指示: 携帯(〜760px)の上の帯は ロゴ・言語・ご予約 だけにする(7つ並ぶと窮屈で押し間違えるため)。体験・宿泊・料亭・周辺は左下の≡メニューから。タブレット(761〜1024px)は今までどおり */
/* 2026-12-18 2回目の決定: 携帯の帯に 体験・宿泊・料亭・周辺 を戻す(1段のまま。2段は不可)。ロゴと文字を少し小さくして7つを等間隔に。言語は地球のマークだけにし、押せる範囲を広げる */
@media (max-width:760px){html body .gn{gap:0!important;padding-left:12px;padding-right:12px;justify-content:space-between}
html body .gn .lg{margin-right:0}html body .gn .lg img{height:32px!important}
html body .gn>a:not(.lg):not(.tp2){display:block!important;font-size:12.5px!important;letter-spacing:.1em!important;padding:12px 0}
html body .gn .glc{display:none}html body .gn button.glb svg{width:15px;height:15px}
html body .gn .rsvw button.rsv{font-size:12.5px!important;padding:6px 9px!important;letter-spacing:.1em!important}
html:not([lang="ja"]) body .gn>a:not(.lg):not(.tp2){font-size:11.5px!important;letter-spacing:.02em!important}html:not([lang="ja"]) body .gn .lg img{height:28px!important}html:not([lang="ja"]) body .gn .rsvw button.rsv{font-size:11.5px!important;padding:6px 7px!important}}
@media (max-width:1024px){html body .gn button.glb{padding:14px 10px!important;margin:-6px -8px;touch-action:manipulation;-webkit-tap-highlight-color:transparent}html body .gn button.rsv,html body .gn a{touch-action:manipulation}}

@media (min-width:1025px){
.bb{display:none!important}
.gn .ls{display:none}.gn .lg{margin-right:auto;padding:0}.gn .lg img{display:block;height:54px;width:auto;filter:drop-shadow(0 0 6px rgba(5,7,12,.9))}
.gn{display:flex;position:fixed;left:0;right:0;top:0;z-index:39;height:72px;align-items:center;justify-content:flex-end;gap:38px;padding:0 44px;font-family:"Noto Serif JP",serif;pointer-events:none;opacity:0;transition:opacity .5s}
.gn.s{opacity:1}
.gn a{display:block;color:#ece4d3;text-decoration:none;font-weight:200;font-size:15px;letter-spacing:.42em;padding:10px 2px;text-shadow:0 0 8px rgba(5,7,12,.95),0 1px 14px rgba(5,7,12,.9);transition:color .25s}
.gn.s a{pointer-events:auto}
.gn a:hover{color:#c2a165}
.gn .gl{display:flex;align-items:center;margin:0 -10px 0 -6px}.gn .gl a{font-size:13.5px;letter-spacing:.12em;padding:10px 7px;opacity:.82}.gn .gl a[aria-current]{color:#c2a165;opacity:1}
.gn .rsvw{position:relative}
.gn button.rsv{display:block;font:inherit;font-weight:200;font-size:14.5px;letter-spacing:.36em;color:#c2a165;padding:9px 20px;border:1px solid rgba(194,161,101,.45);background:transparent;cursor:pointer;transition:color .25s,background .25s}
.gn.s button.rsv{pointer-events:auto}
.gn button.rsv{border:0;padding:9px 0 11px .36em;background:linear-gradient(#c2a165,#c2a165) 50% 100%/0 1px no-repeat;text-shadow:0 0 8px rgba(5,7,12,.95),0 1px 14px rgba(5,7,12,.9);transition:background-size .5s}.gn button.rsv:hover,.gn .rsvw.open button.rsv{background-size:100% 1px}
.gn .rsvm{display:none;position:absolute;right:0;top:calc(100% + 8px);flex-direction:column;min-width:100%;border:1px solid rgba(194,161,101,.4);background:rgba(11,14,23,.92);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
.gn.s .rsvw.open .rsvm{display:flex}
.gn .rsvm a{white-space:nowrap;padding:16px 22px;font-size:14.5px;letter-spacing:.18em;text-shadow:none}
.gn .rsvm a+a{border-top:1px solid rgba(194,161,101,.2)}
.gn .rsvm a:hover{background:rgba(194,161,101,.12);color:#ece4d3}
.mei img{height:68px!important}.top img{height:56px!important}.lang{font-size:18.5px!important}.lang a{padding:12px 10px!important}
}
@media (prefers-reduced-motion:reduce){.gn{transition:none}}
</style>"""
SIDE_JS = """<script>{const h=document.getElementById('hm'),d=document.getElementById('hmd'),g=document.getElementById('gn');
// 2026-12-12 施設長の指示: 丸い≡ボタンは上の帯と同じタイミングで出す(動画と理念のところでは出さない)
const hb=document.getElementById('hb');const sync=()=>{h.classList.toggle('on',g.classList.contains('s')||d.classList.contains('open'));if(hb)hb.classList.toggle('on',g.classList.contains('s')&&!d.classList.contains('open'))};
new MutationObserver(sync).observe(g,{attributes:true,attributeFilter:['class']});sync();
h.addEventListener('click',()=>{const o=d.classList.toggle('open');h.classList.toggle('open',o);h.setAttribute('aria-expanded',String(o));sync()});
addEventListener('keydown',e=>{if(e.key==='Escape'&&d.classList.contains('open'))h.click()});
d.addEventListener('click',e=>{const a=e.target.closest('a');if(a&&a.hash&&d.classList.contains('open'))h.click()});}</script>"""
SWIPE = {'ja': '← 横にずらすと続きが見られます →', 'en': '← Swipe sideways to see more →', 'zh-cn': '← 左右滑动查看更多 →', 'zh-tw': '← 左右滑動查看更多 →', 'ko': '← 옆으로 밀면 더 볼 수 있습니다 →'}   # 2026-12-15 全ページ点検: 比べる表は携帯では横にずらすことを示す
N_BACK = {'ja': '戻る', 'en': 'Back', 'zh-cn': '返回', 'zh-tw': '返回', 'ko': '뒤로'}   # 2026-12-14 施設長の指示: トップから一つ先のページは「トップ」、そこからさらに先のページは右下を「戻る」(一つ前のページへ)
HB_BACK = ("<script>(function(){try{var b=document.getElementById('hb'),r=document.referrer;if(!b||!r)return;var u=new URL(r);if(u.origin!==location.origin)return;"
           "var N=function(x){return x.replace(/\\.html$/,'').replace(/\\/index$/,'').replace(/\\/$/,'')},p=N(u.pathname);"
           "if(p===N(location.pathname)||/^(\\/sample)?(\\/(ja|en|zh-cn|zh-tw|ko))?$/.test(p))return;"
           "var L='@L@';b.querySelector('span').textContent=L;b.setAttribute('aria-label',L);b.querySelector('path').setAttribute('d','M13 2 7 8l6 6');"
           "b.addEventListener('click',function(e){e.preventDefault();if(history.length>1)history.back();else location.href=r})}catch(e){}})()</script>")
# 2026-12-15 HP分析(業務管理): ブラウザが日本語以外の人の多くが日本語のページで止まっている → 日本語のページに、その人の言語のページを小さく案内する(まずサンプルだけ)
LH = {'en': ('This page is in Japanese.', 'View in English', 'English', 'Close'),
      'zh-cn': ('本页面为日语。', '查看简体中文版', '简体中文', '关闭'),
      'zh-tw': ('本頁面為日文。', '查看繁體中文版', '繁體中文', '關閉'),
      'ko': ('이 페이지는 일본어입니다.', '한국어로 보기', '한국어', '닫기')}
def lang_hint(fname):
    cards = ''.join(
        f'<div class="lh-c" data-l="{c}" hidden><p>{E(v[0])}</p><a class="lh-go" href="{c}/{fname}" data-l="{c}">{E(v[1])}</a>'
        f'<span class="lh-o">' + ' · '.join(f'<a href="{o}/{fname}" data-l="{o}" lang="{o}">{E(LH[o][2])}</a>' for o in LH if o != c) + '</span>'
        f'<button type="button" class="lh-x" aria-label="{E(v[3])}">×</button></div>' for c, v in LH.items())
    css = ('<style id="lh">.lh{position:fixed;left:max(14px,env(safe-area-inset-left));right:max(14px,env(safe-area-inset-right));bottom:calc(max(18px,env(safe-area-inset-bottom)) + 74px);z-index:60;display:flex;justify-content:center;pointer-events:none}'
           '.lh-c{position:relative;pointer-events:auto;max-width:440px;width:100%;box-sizing:border-box;padding:16px 44px 14px 20px;background:rgba(11,14,23,.9);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);border:1px solid rgba(194,161,101,.75);color:#ece4d3;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;font-size:14px;line-height:1.5;letter-spacing:.02em;box-shadow:0 6px 24px rgba(0,0,0,.35)}'
           '.lh-c p{margin:0 0 10px}.lh-go{display:inline-block;padding:9px 18px;border:1px solid #c2a165;color:#ece4d3;text-decoration:none;font-size:15px;letter-spacing:.06em}'
           '.lh-o{display:block;margin-top:10px;font-size:13px;color:rgba(236,228,211,.7)}.lh-o a{color:rgba(236,228,211,.85);text-decoration:underline;text-underline-offset:3px}'
           '.lh-x{position:absolute;top:6px;right:6px;width:36px;height:36px;border:0;background:none;color:#ece4d3;font-size:22px;line-height:1;cursor:pointer}'
           '@media (min-width:1025px){.lh{bottom:calc(max(18px,env(safe-area-inset-bottom)) + 98px)}}'
           '@media (hover:hover){.lh-go:hover{background:rgba(194,161,101,.2)}}</style>')
    js = ("<script>(function(){try{var q=new URLSearchParams(location.search).get('hl'),K='mh_lang_hint',ls=null;try{ls=localStorage}catch(e){}"
          "var l=q||((navigator.languages&&navigator.languages[0])||navigator.language||'').toLowerCase();"
          "if(!q){if(!l||/^ja/.test(l))return;if(ls&&+ls.getItem(K)>Date.now())return}"
          "var c=/^zh-(tw|hk|mo)|hant/.test(l)?'zh-tw':/^zh/.test(l)?'zh-cn':/^ko/.test(l)?'ko':'en';"
          "var w=document.querySelector('.lh'),d=w&&w.querySelector('.lh-c[data-l=\"'+c+'\"]');if(!d)return;d.hidden=false;"
          "var off=function(){w.remove();try{ls&&ls.setItem(K,Date.now()+2592e6)}catch(e){}};"
          "d.querySelector('.lh-x').addEventListener('click',off);"
          "d.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){try{window.gtag&&gtag('event','lang_hint',{to:a.getAttribute('data-l'),from_page:location.pathname})}catch(e){}})})"
          "}catch(e){}})()</script>")
    return css + '<div class="lh" role="region" aria-label="Language">' + cards + '</div>' + js
GL_FULL = {'JP': '日本語', 'EN': 'English', '简': '简体中文', '繁': '繁體中文', '한': '한국어'}
GL_CSS = ('<style id="glm">.gn .glw{display:none;position:relative}'
          '@media (max-width:1024px){.gn .glw{display:block}'
          '.gn button.glb{display:flex;align-items:center;gap:4px;font:inherit;font-weight:300;font-size:12px;letter-spacing:.06em;color:#ece4d3;opacity:.85;padding:8px 2px;border:0;background:none;cursor:pointer;white-space:nowrap}'
          '.gn button.glb svg{width:14px;height:14px;flex:none}'
          '.gn .glm2{display:none;position:absolute;right:-10px;top:calc(100% + 8px);flex-direction:column;border:1px solid rgba(194,161,101,.4);background:rgba(11,14,23,.95);z-index:5}'
          '.gn.s .glw{pointer-events:auto}.gn.s .glw.open .glm2{display:flex}.gn .glm2 a{white-space:nowrap;padding:14px 22px;font-size:14px;letter-spacing:.08em}'
          '@media (max-width:400px){.gn .glc{display:none}}.gn .glm2 a+a{border-top:1px solid rgba(194,161,101,.2)}.gn .glm2 a[aria-current]{color:#c2a165}}</style>')
GL_JS = ("<script>(function(){var w=document.querySelector('.gn .glw');if(!w)return;var b=w.querySelector('.glb');"
         "b.addEventListener('click',function(e){e.stopPropagation();var o=w.classList.toggle('open');b.setAttribute('aria-expanded',o)});"
         "document.addEventListener('click',function(e){if(!w.contains(e.target)){w.classList.remove('open');b.setAttribute('aria-expanded','false')}});"
         "addEventListener('scroll',function(){w.classList.remove('open')},{passive:true})})()</script>")
def gl_mobile(t):
    m = re.search(r'<span class="gl" role="group" aria-label="Language">(.*?)</span>', t)
    if not m: return t
    links = re.findall(r'<a ([^>]*)>([^<]+)</a>', m.group(1))
    cur = next((x for a, x in links if 'aria-current' in a), 'JP')
    items = ''.join(f'<a {a}>{GL_FULL.get(x, x)}</a>' for a, x in links)
    btn = ('<div class="glw"><button class="glb" type="button" aria-label="Language" aria-expanded="false">'
           '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.8 2.6 15.2 0 18M12 3c-2.6 2.8-2.6 15.2 0 18"/></svg>'
           f'<span class="glc">{cur}</span></button><div class="glm2">{items}</div></div>')
    t = t.replace(m.group(0), m.group(0) + btn, 1)
    return t.replace('</body>', GL_CSS + GL_JS + '</body>', 1)
IG_DM = {'en': 'You can also message us on Instagram', 'zh-cn': '也可以通过 Instagram 私信联系我们', 'zh-tw': '也可透過 Instagram 私訊與我們聯繫', 'ko': 'Instagram DM으로도 문의하실 수 있습니다'}
N_TOP = {'ja': 'トップ', 'en': 'Home', 'zh-cn': '首页', 'zh-tw': '首頁', 'ko': '홈'}   # 2026-12-12 施設長の指示: トップページ以外は、上のボタンにトップへ戻るボタンを出す
N_AROUND_S = {'ja': '周辺', 'en': 'Around', 'zh-cn': '周边', 'zh-tw': '周邊', 'ko': '주변'}   # スマホの帯では短く
N_AROUND = {'ja': '周辺情報', 'en': 'Around', 'zh-cn': '周边信息', 'zh-tw': '周邊資訊', 'ko': '주변 정보'}   # 2026-12-12 施設長の指示: 上のボタンに周辺情報も入れる
TOP_JS = """<script>{const g=document.getElementById('gn'),r=document.getElementById('rinen'),w=g.querySelector('.rsvw'),b=w.querySelector('button'),lg=g.querySelector('.lg');
const lim=()=>r?r.offsetTop+r.offsetHeight-80:140;let q=false;
const shut=()=>{w.classList.remove('open');b.setAttribute('aria-expanded','false')};
const f=()=>{q=false;const on=scrollY>=lim();g.classList.toggle('s',on);if(!on)shut()};
addEventListener('scroll',()=>{if(!q){q=true;requestAnimationFrame(f)}},{passive:true});addEventListener('resize',f);f();
b.addEventListener('click',e=>{e.stopPropagation();b.setAttribute('aria-expanded',String(w.classList.toggle('open')))});
document.addEventListener('click',e=>{if(!w.contains(e.target))shut()});addEventListener('keydown',e=>{if(e.key==='Escape')shut()});
lg.addEventListener('click',e=>{try{if(new URL(lg.href).pathname.replace(/index\\.html$/,'')===location.pathname.replace(/index\\.html$/,'')){e.preventDefault();scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})}}catch(x){}})}</script>"""
N_GAL = {'ja': 'ギャラリー', 'en': 'Gallery', 'zh-cn': '图集', 'zh-tw': '圖集', 'ko': '갤러리'}
N_TAKI = {'ja': '滝行部の活動', 'en': 'Takigyo group', 'zh-cn': '瀑布修行部的活动', 'zh-tw': '瀑布修行部的活動', 'ko': '폭포 수행부 활동'}
def side_menu(t, C, fname='index.html'):
    if 'id="hm"' in t: return t
    k = C['LANGKEY']; T = SIDE_T[k]; X = EXTRAM.T[k]; top = 'id="rinen"' in t
    gm = 'https://www.google.com/maps/search/?api=1&amp;query=%E9%B3%B4%E9%B3%B3%E5%A0%82%20Meihodo&amp;query_place_id=ChIJT6rBIanfQDURDlUGnWXQybI'
    a = lambda href, label, tag='', ext=False: f'<a href="{href}"' + (' target="_blank" rel="noopener"' if ext else '') + f'>{E(label)}' + (f'<small>{tag}</small>' if tag else '') + '</a>'
    h = (SIDE_CSS + f'<button class="hm" id="hm" type="button" aria-label="{E(T["menu"])}" aria-expanded="false" aria-controls="hmd"><i></i><i></i><i></i></button>'
         f'<nav class="hmd" id="hmd" aria-label="{E(T["menu"])}"><b>MEIHODO</b>'
         + a('index.html', T['home']) + a('about.html', T['about']) + (a('ichinichi.html', SMP.I18.t1('鳴鳳堂での一日', k)) if SAMPLE else '') + a('michi.html', T['exp']) + a('yado.html', T['stay']) + a('shoku.html', T['dine']) + a('takigyo-bu.html', N_TAKI[k]) + a('index.html#gallery', N_GAL[k])   # 2026-12-25 施設長の指示: メニューに滝行部の活動も入れる
           # 2026-12-12 施設長の指示: ギャラリーも入れる。2026-12-12 施設長の指示: 右の小さい文字(TOP・ABOUT・道・宿・食)は出さない
        
         + '<div class="gap"></div><b>GUIDE</b>'
         + a('access.html', T['acc']) + a(gm, T['gmap'], ext=True) + a('around.html', NEARM.T[k]['foot']) + a('oshirase.html', C['S']['news']) + a('faq.html', C['S']['faq']) + a('contact.html', X['c_foot'])
         + '<div class="gap"></div><b>FOLLOW</b>'
         + a('https://www.instagram.com/meihodo_manor/', 'Instagram', ext=True) + a(EXTRAM.YOUTUBE, 'YouTube', ext=True)
         + '<div class="gap"></div>' + a('company.html', X['co_foot']) + '</nav>'
         # 2026-12-12 施設長の指示: パソコンは右上に透明のボタン(動画と理念の部分では出さない)。ボタンが出るときに左上にロゴも出す(押すと一番上の動画へ)。「上へ」ボタンはやめた。ご予約は押すと宿泊/体験を選べる。パソコンは上に「ご予約」があるので右下の丸い予約ボタンは出さない(スマホは今まで通り)。
         + f'<nav class="gn" id="gn" aria-label="{E(T["menu"])}"><a class="lg" href="index.html"><img src="{"" if k == "ja" else "../"}images/zz/logo-seal.webp" alt="{E(C["S"]["a_logo"])}" width="499" height="208"></a>' + ('' if top else f'<a class="tp2" href="index.html">{E(N_TOP[k])}</a>') + a('michi.html', T['n_exp']) + a('yado.html', T['n_stay']) + a('shoku.html', T['n_dine']) + f'<a href="around.html"><span class="lf">{E(N_AROUND[k])}</span><span class="ls">{E(N_AROUND_S[k])}</span></a>'
         + '<span class="gl" role="group" aria-label="Language">' + ''.join(
             (f'<a href="#" aria-current="true">{lb}</a>' if lk == k else f'<a href="{("" if k == "ja" else "../") + ("" if lk == "ja" else lk + "/") + fname}" hreflang="{lk}">{lb}</a>')
             for lk, lb in (('ja', 'JP'), ('en', 'EN'), ('zh-cn', '简'), ('zh-tw', '繁'), ('ko', '한'))) + '</span>'   # 2026-12-12 施設長の指示: 上のボタンに言語の切り替えも置く
         + f'<div class="rsvw"><button class="rsv" type="button" aria-expanded="false" aria-controls="gnrm">{E(T["n_book"])}</button><div class="rsvm" id="gnrm">'
         + a('plans.html', C['S']['bk_stay']) + a(f'https://www.asoview.com/channel/activities/ja/meihodo/offices/4369/courses?language_type={C["ASO"]}', C['S']['bk_exp'], ext=True) + '</div></div>'
         + f'<button class="gmn" type="button" aria-label="{E(T["menu"])}" onclick="var h=document.querySelector(\'.hm\');if(h)h.click()"><i></i><i></i><i></i></button></nav>'
         + ('' if top else f'<a class="hb" id="hb" href="index.html" aria-label="{E(T["home"])}"><svg viewBox="0 0 22 16" aria-hidden="true"><path d="M1 7.5 11 1.5l10 6M3.5 6.2V15h15V6.2M9 15v-4.5h4V15"/></svg><span>{E(N_TOP[k])}</span></a>' + HB_BACK.replace('@L@', N_BACK[k]))
         + SIDE_JS + TOP_JS)
    if k in FONTS: h = h.replace('"Noto Serif JP",serif', '"' + FONTS[k] + '","Noto Serif JP",serif')   # 中国語・韓国語は、その言葉の書体を先に(「体验」の片方だけ別の書体になるのを防ぐ)
    # 2026-12-12 施設長の指示: 各ページ右上の「← 入口へ」は出さない(上のボタンの「トップ」とロゴで戻れる)
    t = re.sub(r'(<header class="top">(?:(?!</header>).)*?)<a class="back" href="index\.html">[^<]*</a>', r'\1', t, count=1, flags=re.S)
    return t.replace('</body>', h + '</body>', 1)

PC_MIN = 1025  # パソコン表示: 小さい文字・ボタンを大きく（owner, 2026-12-11）
def pc_big(t):
    import re as _re
    if 'id="pcbig"' in t: return t
    css = _re.sub(r'/\*.*?\*/', '', '\n'.join(_re.findall(r'<style[^>]*>(.*?)</style>', t, _re.S)), flags=_re.S)
    out = []; i = 0; n = len(css); stack = []
    def scan(block, skip):
        pos = 0
        while pos < len(block):
            while pos < len(block) and block[pos] in ' \t\r\n;}': pos += 1
            if pos >= len(block): break
            if block.startswith('@', pos):
                j = block.find('{', pos); k = block.find(';', pos)
                if j < 0: break
                if 0 <= k < j: pos = k + 1; continue
                head = block[pos:j]; d = 1; q = j + 1
                while q < len(block) and d:
                    d += {'{': 1, '}': -1}.get(block[q], 0); q += 1
                inner = block[j+1:q-1]
                bad = skip or ('@media' in head and 'min-width' not in head) or head.startswith('@keyframes') or head.startswith('@font-face')
                if head.startswith('@media') or head.startswith('@supports'):
                    scan(inner, bad)
                pos = q; continue
            j = block.find('{', pos)
            if j < 0: break
            k = block.find('}', j)
            sel = block[pos:j].strip(); body = block[j+1:k]
            if not skip and sel:
                m = _re.search(r'font-size:\s*([\d.]+)px', body) or _re.search(r'font:[^;}]*?\s([\d.]+)px', body)
                if m:
                    fs = float(m.group(1))
                    if fs <= 16.5:
                        nv = max(14.0, round(fs * 1.18 * 2) / 2)
                        out.append(f'{sel}{{font-size:{nv:g}px}}')
            pos = k + 1
    scan(css, False)
    btn = ('.go,.more,.back,.bk{font-size:17px;min-height:60px;padding-left:32px;padding-right:32px;letter-spacing:.18em;border:1.5px solid rgba(214,182,120,.9);display:inline-flex;align-items:center;gap:14px;line-height:1.4}'
           '.bb .menu a{font-size:18px;min-height:62px;padding:0 26px}.bb>button{width:84px;height:84px;font-size:18px}'
           '.ma .txt{font-size:21px;line-height:2.1;max-width:30em}'
           # 2026-12-13 施設長の指示: トップの「鳴鳳堂について」「体験はこちら」などのボタンが文章より小さく見える → 文字を大きくし、金の下線を最初から見せて押せる所だと分かるようにする(太字にはしない)
           '.ma .go{font-size:28px;font-weight:300;min-height:0;padding:0 0 16px .42em;letter-spacing:.42em;background-image:linear-gradient(rgba(194,161,101,.85),rgba(194,161,101,.85));background-size:100% 1px}'
           '.ma .go:hover{background-image:linear-gradient(#c2a165,#c2a165);background-size:100% 2px}'
           'html[lang="en"] .ma .go{font-size:24px;letter-spacing:.22em}'
           '.back{border:0;min-height:0;padding:10px 0 12px;font-weight:200;font-size:17px;letter-spacing:.3em;background:linear-gradient(#c2a165,#c2a165) 50% 100%/0 1px no-repeat;transition:background-size .5s}.back:hover{background-size:100% 1px}'   # 2026-12-12 施設長の指示: 各ページ右上の「一覧へ戻る」も四角い枠をやめる
           '.ex .more{border:0;padding-left:0;padding-right:0;min-height:44px;font-size:16px;letter-spacing:.24em}')   # 2026-12-12 施設長の指示: 体験の一覧の「詳しく見る」は四角い枠をやめ、侍体験と同じ(文字+伸びる金色の線)にする
    return t.replace('</body>', f'<style id="pcbig">@media (min-width:{PC_MIN}px){{{"".join(out)}{btn}}}</style></body>', 1)

def build(lang):
    C = load(lang); L = C['L']; P = '' if lang == 'ja' else '../'
    _kq = C['FAQ'][2][1]; _kq[4] = (_kq[4][0], EXTRAM.T[lang]['kids'])  # 子どもの体験: 小学生以上（owner, 2026-12-08）
    C['FAQ'][0][1].append(FAQ_ADD[lang][0]); C['FAQ'][2][1].append(FAQ_ADD[lang][1])   # 2026-12-21 増元: 本番へ
    out = ROOT if lang == 'ja' else f'{ROOT}/{lang}'
    if REPO: out = '/tmp/repo_stage/' + lang
    os.makedirs(out, exist_ok=True)
    cjk = C['CJK_NOWRAP']
    def WR(path, t):
        t = post(t, lang, os.path.basename(path))
        t = hover_only(t)
        t = pc_big(t)
        t = side_menu(t, C, os.path.basename(path))
        t = t.replace('</body>', TAP_CSS + KEEP_Y + '</body>', 1)
        t = t.replace('</body>', BTN_CSS + '</body>', 1)
        # 2026-12-13 施設長の指示: デザインは変えずに軽く。フォントの接続を先に張る・最初の大きな写真を優先して読む・次に開きそうなページを先読み(対応ブラウザのみ)
        t = t.replace('<link rel="preconnect" href="https://fonts.googleapis.com">', '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>', 1)
        t = re.sub(r'(<section class="hero[^"]*"[^>]*><img )', r'\1fetchpriority="high" ', t, count=1)
        t = t.replace('</body>', '<script type="speculationrules">{"prefetch":[{"where":{"and":[{"href_matches":"/*"},{"not":{"href_matches":"/sample/*"}}]},"eagerness":"moderate"}]}</script></body>', 1)
        if lang != 'ja':   # 2026-12-15 施設長: 外国のお客様は InstagramのDM でも問い合わせできる(同日 本番へ)
            _ig = IG_DM[lang]
            t = t.replace('<small>TEL +81-967-24-5090</small>', '<small>TEL +81-967-24-5090</small><small class="igdm"><a href="https://ig.me/m/meihodo_manor" target="_blank" rel="noopener">' + _ig + ' ›</a></small>')
            t = t.replace('meihodoliving@gmail.com</a></p></main>', 'meihodoliving@gmail.com</a><br><a class="tl" href="https://ig.me/m/meihodo_manor" target="_blank" rel="noopener">' + _ig + ' ›</a></p></main>', 1)
            t = t.replace('</body>', '<style>.qa small.igdm{display:block;margin-top:10px}.qa small.igdm a{color:inherit;text-decoration:underline;text-underline-offset:3px}</style></body>', 1)
        if lang != 'ja': t = t.replace('www.hpdsp.net/meihodo/hw/', f'www.hpdsp.net/meihodo/{lang}/hw/')   # 2026-12-15 予約画面の外国語表示の点検: 宿泊の予約エンジンは /meihodo/en|zh-cn|zh-tw|ko/ に各言語版がある。外国語のページからはその言語の予約画面へ(同日 本番へ)
        t = gl_mobile(t)   # 2026-12-15 施設長: 案内の枠はやめる。携帯でも上の帯に小さな言語の切り替えを出す(同日 本番へ)
        if PREVIEW: t = t.replace('</head>', '<meta name="robots" content="noindex,nofollow"></head>', 1).replace('</body>', SMP.CSS + SMP.TRACK + SMP.I18.tr(SMP.BACK, lang, 'back') + '</body>', 1)
        elif SAMPLE: t = t.replace('</head>', GA_TAG + '</head>', 1).replace('</body>', SMP.CSS.replace(SMP.TAG, '') + SMP.TRACK + SMP.I18.tr(SMP.BACK, lang, 'back') + '</body>', 1)
        else: t = t.replace('</head>', GA_TAG + '</head>', 1)
        t = hover_only(t)  # 後から足したCSSも含めて、:hover をマウスの端末だけにする
        if REPO:
            t, dest = to_repo(t, lang, os.path.basename(path))
            t = IMGSET.dims(IMGSET.fonts_async(IMGSET.add(t)))   # 2026-12-15 表示の速さ(同日 本番へ): 携帯には小さい版の写真・文字の読み込みで表示を止めない
            path = f'{REPO_ROOT}/{dest}'
            os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, 'w').write(t)
    fill, footh, bb = page_parts(C, P)
    fade = open(f'{G}/fade.txt').read()
    FOOT = footh + bb + """<script>
{
  const els=[...document.querySelectorAll('.f')];
  if('IntersectionObserver' in window){
    const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
    els.forEach(el=>io.observe(el));
  }else els.forEach(el=>el.classList.add('in'));
  EXTRA
}
</script>
""" + fade + "</body>\n</html>\n"
    def H(title, extra_css=''):
        h = HEAD.format(title=title, site=L['site'], lang=C['HTMLLANG']).replace('src="images/', f'src="{P}images/').replace('url("images/', f'url("{P}images/')
        return h.replace('</head>', extra_css + '</head>') if extra_css else h
    def top(href, label):
        return f'<header class="top"><a href="index.html"><img src="{P}images/zz/logo-seal.webp" alt="{E(C["S"]["a_logo"])}" width="499" height="208"></a><a class="back" href="{href}">← {E(label)}</a></header>\n'
    def langnav():
        here = 'index.html'
        a = []
        for code, lab in LANGS:
            if code == lang: a.append(f'<a href="#" aria-current="true">{lab}</a>')
            else:
                base = '' if lang == 'ja' else '../'
                path = base + ('' if code == 'ja' else code + '/') + here
                a.append(f'<a href="{path}" hreflang="{code}">{lab}</a>')
        return '<nav class="lang" aria-label="Language">' + ''.join(a) + '</nav>'
    aso = f'https://www.asoview.com/channel/activities/ja/meihodo/offices/4369/courses?language_type={C["ASO"]}'
    EXP = C['EXP']; ROOMS = C['ROOMS']; byS = {o['s']: o for o in EXP}
    # 2026-12-24 施設長の了承: 体験ページの予約ボタンは、アソビューの体験一覧ではなく、その体験の予約カレンダーへ直接飛ばす(番号は sample.py の 'av' と同じ)
    ASO_AV = {'samurai': 24260, 'kyudo': 24261, 'iaido': 24304, 'karate': 24303, 'kendo': 24305, 'taiko': 24330, 'bonseki': 24328, 'chado': 24329, 'kado': 24378, 'takigyo': 24272}
    def aso_of(s): return (f'https://www.asoview.com/channel/activities/ja/meihodo/offices/4369/courses/{ASO_AV[s]}/calendars?language_type={C["ASO"]}' if s in ASO_AV else aso)
    # ---- 入口・一覧（テンプレート）
    def lpr(s):
        o = byS[s]; pr = [v for _, v in o['price']]; a, b = LPR_T[C['LANGKEY']]
        return (b if len(set(pr)) > 1 and s == 'kado' else a).format(dur=o.get('dur', L['dur_def']), p=format(min(pr) if s == 'kado' else pr[0], ',')) + ('\n' + C['TAKI_FREE']['list'] if s == 'takigyo' else '')
    def item(s):
        o = byS[s]; return [o['n'], o['r'], o['img'], C['SHORT'][s], s, LISTPOS[s], lpr(s)]
    for f in ['index.html', 'michi.html', 'yado.html']:
        t = open(f'{G}/tpl/{f}').read().replace('{{langnav}}', langnav()).replace('{{sitefoot}}', open(f'{G}/tpl/foot.html').read())
        t = t.replace('{{BU}}', json.dumps([item(s) for s in BU], ensure_ascii=False)).replace('{{GEI}}', json.dumps([item(s) for s in GEI], ensure_ascii=False))
        rooms = [dict(k=o['k'], n=o['n'], r=o['r'], max=o['max'], d=o['lead'], info=o['info'], alt=C['ROOM_ALT'][o['k']], slug=o['k'], **({'pr': {'ja': '1名 {}（素泊まり・税込）', 'en': '{} per person (room only, tax incl.)', 'zh-cn': '每人 {}（仅住宿・含税）', 'zh-tw': '每人 {}（僅住宿・含稅）', 'ko': '1인 {} (숙박만 · 세금 포함)'}[lang].format(o['prices'][0][1])} if SAMPLE else {})) for o in ROOMS]
        if f == 'michi.html':   # 2026-12-13 施設長の指示: 体験の一覧に、所要時間と料金を出す(本番・5言語)
            t = t.replace("const card=([n,r,img,d,slug,p])=>", "const card=([n,r,img,d,slug,p,pr])=>").replace("<a class=\"more\" href=\"taiken-${slug}.html\">", "<span class=\"lpr\">${esc(pr)}</span><a class=\"more\" href=\"taiken-${slug}.html\">")
            t = t.replace('<p>{{sam_txt}}</p><em>', '<p>{{sam_txt}}</p><span class="lpr" style="margin:8px 0 12px">' + E(lpr('samurai')) + '</span><em>')
            t = t.replace('</head>', '<style>.lpr{display:block;margin:2px 0 16px;font-size:13px;letter-spacing:.12em;color:#c2a165;white-space:pre-line}.ex .lpr{margin:10px 0 14px}</style></head>', 1)
        if SAMPLE and f == 'yado.html':
            # 2026-12-13 施設長: お宿の一覧からも「鳴鳳堂での一日」へ(案C)
            t = t.replace('<a class="go main" href="plans.html">', '<a class="go" href="ichinichi.html">鳴鳳堂での一日<i></i></a><a class="go main" href="plans.html">', 1)
            # 2026-12-13 施設長: 「予定を組み立てる」を宿のページの上にも出す(サンプル)
            t = t.replace('<nav class="idx f" id="idx" aria-label="{{a_rooms}}"></nav>\n</section>', '<nav class="idx f" id="idx" aria-label="{{a_rooms}}"></nav>\n</section>\n<a class="plan f" href="ichinichi.html#sim"><small>PLAN YOUR STAY</small><b>予定を組み立てる</b><span><span class="nw">日にちと人数、お泊まりの棟を選び、</span><span class="nw">体験や阿蘇の行き先を足して、</span><span class="nw">滞在の予定をつくれます。</span></span><em>はじめる</em></a><style>.plan{position:relative;display:block;max-width:880px;margin:0 auto clamp(70px,12vh,120px);padding:clamp(28px,5vw,44px) clamp(22px,5vw,48px);text-align:center;border:1px solid rgba(194,161,101,.35);background:linear-gradient(160deg,rgba(194,161,101,.09),rgba(194,161,101,0) 60%);color:var(--kami,#ece4d3);transition:border-color .4s,background .4s}.plan::before,.plan::after{content:"";position:absolute;width:18px;height:18px;border:1px solid #c2a165}.plan::before{left:-1px;top:-1px;border-right:0;border-bottom:0}.plan::after{right:-1px;bottom:-1px;border-left:0;border-top:0}.plan:hover{border-color:#c2a165;background:linear-gradient(160deg,rgba(194,161,101,.16),rgba(194,161,101,.02) 60%)}.plan small{display:block;font:500 11px/1 "Cormorant Garamond",serif;letter-spacing:.55em;padding-left:.55em;color:#c2a165}.plan b{display:block;margin:14px 0 12px;font-weight:300;font-size:clamp(20px,3.6vw,28px);letter-spacing:.34em;padding-left:.34em}.plan>span{display:block;font-size:14px;line-height:2;letter-spacing:.06em;color:#a79d89}.plan em{display:inline-flex;align-items:center;gap:12px;margin-top:20px;min-height:48px;padding:0 30px;font-style:normal;font-size:14px;letter-spacing:.26em;background:#c2a165;color:#14120d}.plan em::after{content:"→"}@media (max-width:600px){.plan{margin-left:16px;margin-right:16px}}</style>', 1)
            t = SMP.I18.tr(t, lang, 'pages')   # 2026-12-14 本番へ: 足した文を各言語に
        if SAMPLE:
            t = t.replace('<div class="btns"><a class="go" href="yado-${o.k}.html">', '<p class="lpr">${esc(o.pr)}</p><div class="btns"><a class="go" href="yado-${o.k}.html">')
            if f != 'michi.html': t = t.replace('</head>', '<style>.lpr{display:block;margin:2px 0 16px;font-size:13px;letter-spacing:.12em;color:#c2a165}</style></head>', 1)
            if f == 'index.html':
                # 2026-12-13 施設長: 「一日」の欄は「鳴鳳堂」の欄のすぐ下に置く(案A。まずサンプル)
                t = t.replace('{{about_go}}<i></i></a>\n  </div>\n</section>', SMP.I18.tr('{{about_go}}<i></i></a>\n  </div>\n</section>\n<i class="kin-line" aria-hidden="true"></i>\n<section class="ma ichi" id="ichinichi"><div class="bg" role="img" aria-label="石庭を歩く人"></div><div class="box"><small class="rv">A DAY</small><span class="en en2 rv" lang="ja-Latn">ICHINICHI</span><h2>一日</h2><div class="txt rv"><p><span class="nw">体験も、宿も、料亭も、</span><span class="nw">ひとつの敷地の中に。</span><br><span class="nw">その一日を、</span><span class="nw">ご自身で組み立てられます。</span></p></div><a class="go rv" href="ichinichi.html">鳴鳳堂での一日<i></i></a></div></section><style>@media (min-width:1025px){.ichi .box{align-items:flex-end;text-align:right}.ichi .go{align-self:flex-end!important}}@media (max-width:1024px){.ichi .go{align-self:flex-start}.ichi .box{justify-content:flex-end!important;padding-bottom:40px!important;background:linear-gradient(0deg,rgba(11,14,23,.78),rgba(11,14,23,0) 60%)}}.ichi .bg{background-image:url("' + P + 'images/hp/gal/05.webp?v=2");--p:50% 45%}@media (min-width:901px){.ma .bg{height:clamp(560px,66.8vw,1300px)!important;background-size:cover!important;-webkit-mask-image:linear-gradient(transparent,#000 5%,#000 90%,transparent)!important;mask-image:linear-gradient(transparent,#000 5%,#000 90%,transparent)!important}.meiho .box{padding-bottom:calc(clamp(560px,66.8vw,1300px) * .08)!important}}@media (min-width:901px){.maki{max-width:960px}.dan{font-size:clamp(21px,1.7vw,25px)!important;line-height:2.4!important}.midashi{font-size:clamp(46px,4.6vw,66px)!important}.mh-en{font-size:14px!important}.mh-yomi{font-size:15px!important}}html[lang="ja"] .maki>.dan:last-child .l:nth-child(n+2){display:inline}@media (max-width:600px){html[lang="ja"] .maki>.dan:last-child{font-size:min(14.5px,3.65vw)}html[lang="ja"] .maki>.dan:last-child .l:nth-child(n+2){letter-spacing:.02em}}@media (min-width:901px){.ma h2{font-size:clamp(110px,10.5vw,176px)!important}.meiho h2{font-size:clamp(44px,4.6vw,70px)!important}.ma .txt{max-width:30em;font-size:clamp(17px,1.35vw,21px)!important;line-height:2.1}.ma .go{font-size:clamp(17px,1.3vw,21px)!important;min-height:62px;padding:0 30px!important;margin-top:24px!important}.ma .go i{width:30px!important}.ma .box{gap:22px!important}.ma .txt{margin-top:10px}.michi .box{padding-bottom:clamp(150px,22vh,260px)!important}.access .acc-ph{height:clamp(560px,66.8vw,1300px)!important;-webkit-mask-image:linear-gradient(transparent,#000 5%,#000 88%,transparent)!important;mask-image:linear-gradient(transparent,#000 5%,#000 88%,transparent)!important}.access .acc6 a{font-size:clamp(24px,2vw,30px)!important}.access .acc6 em{font-size:13px!important}.gal .gst{width:100vw!important;max-width:none!important;margin-left:calc(50% - 50vw)!important;margin-right:0!important}.ma .en{font-size:clamp(14px,1vw,17px)!important}.ma .box>small{font-size:14px!important}}@media (min-width:901px){.ma .box{gap:24px!important}.ma .go{font-size:clamp(17px,1.35vw,22px)!important;min-height:62px!important;margin-top:22px!important;padding:0 6px!important;letter-spacing:.28em!important}.ma .go i{width:30px!important}.michi .box{padding-bottom:calc(clamp(560px,66.8vw,1300px) * .22)!important}.access .acc-ph{height:clamp(560px,66.8vw,1300px)!important;-webkit-mask-image:linear-gradient(transparent,#000 5%,#000 90%,transparent)!important;mask-image:linear-gradient(transparent,#000 5%,#000 90%,transparent)!important}.access .acc6 a{font-size:clamp(19px,1.5vw,24px)!important}.gal .gst{width:100%!important;max-width:none!important;aspect-ratio:auto!important;height:clamp(560px,66.8vw,1300px)!important;-webkit-mask-image:linear-gradient(transparent,#000 5%,#000 92%,transparent)!important;mask-image:linear-gradient(transparent,#000 5%,#000 92%,transparent)!important}}@media (max-width:1024px){.michi .box{align-items:flex-end!important;text-align:right!important}.michi .go{align-self:flex-end!important}.yado .box{align-items:flex-start!important;text-align:left!important}.yado .go{align-self:flex-start!important}.yado .bg{--p:26% 50%!important}.shoku .box{align-items:flex-end!important;text-align:right!important}.shoku .go{align-self:flex-end!important}.yado .box{padding-top:85px!important}}</style>', lang, 'top'), 1)
        t = t.replace('{{ROOMS}}', json.dumps(rooms, ensure_ascii=False)).replace('{{J}}', '' if cjk else ' ')
        if f == 'yado.html' and C.get('CMP_H') and all(len(o['info']) >= 6 for o in ROOMS):
            rows = ''.join(f'<tr><th><a href="yado-{o["k"]}.html">{E(o["n"])}</a></th><td>{E(o["max"])}</td>' + ''.join(f'<td>{E(o["info"][i][1])}</td>' for i in (2, 3, 4, 5)) + '</tr>' for o in ROOMS)
            cmp = ('<style>.cmp{max-width:1100px;margin:0 auto;padding:clamp(40px,7vh,80px) 22px 10px}.cmp h2{font-family:var(--serif,serif);font-weight:400;letter-spacing:.2em;font-size:clamp(18px,2.2vw,24px);text-align:center;margin:0 0 26px;color:var(--kami,#e8e0cf)}'
                   '.cmp .sc{overflow-x:auto}.cmp table{border-collapse:collapse;width:100%;min-width:760px;font-size:13.5px;line-height:1.7}.cmp th,.cmp td{border-bottom:1px solid var(--line,rgba(255,255,255,.12));padding:12px 10px;text-align:left;vertical-align:top;color:#ddd4c2}'
                   '.cmp thead th{font-size:12px;letter-spacing:.18em;color:var(--kin,#b89b5e);font-weight:400}.cmp tbody th a{color:var(--kami,#e8e0cf);text-decoration:none;border-bottom:1px solid var(--kin,#b89b5e);white-space:nowrap}.cmp td:nth-child(2),.cmp td:nth-child(3),.cmp td:nth-child(6){white-space:nowrap}</style>'
                   f'<section class="cmp f" id="compare" aria-label="{E(C["CMP_H"])}"><h2>{E(C["CMP_H"])}</h2><p class="sch">{E(SWIPE[lang])}</p><div class="sc"><table><thead><tr>' + ''.join(f'<th>{E(x)}</th>' for x in C['CMP_COLS']) + f'</tr></thead><tbody>{rows}</tbody></table></div></section>')
            t = t.replace('<div id="list"></div>', '<div id="list"></div>\n' + cmp, 1)
        t = fill(t)
        if not cjk:
            t = t.replace('</head>', '<style>html:not([lang="ja"]) .nw{white-space:normal!important;display:inline!important}html:not([lang="ja"]) .dan .l{white-space:normal}</style></head>', 1)
        WR(f'{out}/{f}', t)
    # ---- 体験
    for o in EXP:
        others = ''.join(f'<a href="taiken-{x["s"]}.html">{E(x["n"])}</a>' for x in EXP if x['s'] != o['s'])
        learn = ''.join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in o['learn'])
        price = ''.join(f'<div><dt>{E(a)}</dt><dd>¥{v:,}<small>{L["tax"]}</small></dd></div>' for a, v in o['price'])
        notes = ''.join(f'<li>{E(x)}</li>' for x in ([SMP.I18.t1(SMP.LANG_NOTE, lang, 'pages')] if SAMPLE and SMP.LANG_NOTE not in o['notes'] and lang in ('ja',) or (SAMPLE and lang != 'ja') else []) + o['notes'] + C['COMMON_NOTES'])
        dur = o.get('dur', L['dur_def'])
        img2 = ''
        if o.get('img2'):
            img2 = f'<figure class="f" style="margin:40px 0 0"><img src="{P}images/experience/{o["img2"]}" alt="{E(L["a_exp_photo"].format(n=o["n"]))}" loading="lazy" style="display:block;width:100%;height:auto;filter:saturate(.92) brightness(.9)"></figure>'
        if o.get('more'):
            mw = 'max-width:520px;margin-left:auto;margin-right:auto;' if len(o['more']) == 1 and o.get('more_tall') else ''
            img2 += f'<div class="f" style="display:grid;grid-template-columns:repeat({len(o["more"])},1fr);gap:12px;margin:12px 0 0;{mw}">' + ''.join(f'<img src="{P}images/experience/{x}" alt="{E(L["a_exp_photo"].format(n=o["n"]))}" loading="lazy" style="display:block;width:100%;height:100%;object-fit:cover;filter:saturate(.92) brightness(.9)">' for x in o['more']) + '</div>'
        if o.get('more4'):
            img2 += '<div class="f m4" style="display:grid;grid-template-columns:repeat(2,1fr);gap:12px;margin:40px 0 0">' + ''.join(f'<img src="{P}images/experience/{x}" alt="{E(L["a_exp_photo"].format(n=o["n"]))}" loading="lazy" style="display:block;width:100%;aspect-ratio:3/2;object-fit:cover;filter:saturate(.92) brightness(.9)">' for x in o['more4']) + '</div>'
        flow = ''
        if o.get('flow'):
            if not isinstance(o['flow'][0], tuple):
                flow = f'<h2 class="h f">{L["flow"]}</h2><ol class="flow f">' + ''.join(f'<li><b>{i+1}</b>{E(x)}</li>' for i, x in enumerate(o['flow'])) + '</ol>'
            else:   # 2026-12-12 施設長の指示: 当日の流れを、順番ごとに説明つきで丁寧に書く
                flow = f'<h2 class="h f">{L["flow"]}</h2><ol class="flow2 f">' + ''.join(f'<li><b>{i+1}</b><div><strong>{E(a)}</strong><span>{E(b)}</span></div></li>' for i, (a, b) in enumerate(o['flow'])) + '</ol>' + f'<p class="flown f">{E(FLOW_NOTE[lang])}</p>'
        s = H(o['n']) + top('michi.html', L['back_list_exp'])
        s += f"""<section class="hero" style="--p:{o['p']}"><img src="{P}images/experience/{o['img']}" alt="{E(L['a_exp_photo'].format(n=o['n']))}">
  <div class="ttl"><small>{o['r']}</small><h1>{E(o['n'])}</h1><p>{E(L['hero_fact'].format(dur=dur))}</p></div></section>
<main class="wrap">
  <section class="lead f">{''.join(f'<p>{ph(x, cjk)}</p>' for x in o['lead'])}</section>
  <i class="sen" aria-hidden="true"></i>
  {SMP.I18.tr(SMP.scene(o['s']), lang, 'pages') if SAMPLE else ''}<section class="body f">{''.join(f'<p>{E(x)}</p>' for x in o['body'])}</section>
  {img2}{SMP.more(o['s'], P, o['n']) if SAMPLE else ''}
  {flow}{SMP.I18.tr(SMP.place(o['s'], P, C['ABOUT']['items'], {'budojo': 'budojo2', 'kyudojo': 'kyudojo2', 'odaiko': 'odaiko2', 'daikodo': 'jujutsudo'}), lang, 'pages') if SAMPLE else ''}{SMP.sensei() if PREVIEW else ''}
  <h2 class="h f">{L['learn']}</h2>
  <div class="learn f">{learn}</div>
  <h2 class="h f">{L['price']}</h2>
  <dl class="price f">{price}</dl>{('<p class="f" style="margin:-6px 0 22px;text-align:center;font-size:14px;line-height:2;letter-spacing:.06em;color:#c2a165">' + '<br>'.join(E(x) for x in C['TAKI_FREE']['note']) + '</p>') if o['s'] == 'takigyo' else ''}
  <dl class="facts f"><div><dt>{L['f_dur']}</dt><dd>{E(dur)}</dd></div><div><dt>{L['f_ppl']}</dt><dd>{L['ppl']}</dd></div></dl>
  <ul class="notes f">{notes}</ul>
  <section class="book f">
    <p>{L['book_p']}</p>
    <a class="bk bka" href="{aso_of(o['s'])}"><span class="m">{E(L['book_btn'].format(n=o['n']))}</span><span class="s">{E(AV_T[C['LANGKEY']])}</span></a>
    <small>{L['book_aso']}</small>
    <div class="qa"><div class="qd" aria-hidden="true"><i></i><b></b><i></i></div><p>{QA_T[C['LANGKEY']]['p']}</p>{qa_row(C['LANGKEY'], 'contact.html#exp=' + urllib.parse.quote(o['n']), QA_T)}</div>
  </section>{SMP.I18.tr(SMP.also_exp(), lang, 'pages') if SAMPLE else ''}
  <h2 class="h f">{L['others_exp']}</h2>
  <nav class="others f" aria-label="{L['others_exp']}">{others}</nav>
</main>
"""
        WR(f'{out}/taiken-{o["s"]}.html', s + FOOT.replace('EXTRA', ''))
    # ---- 宿
    for o in ROOMS:
        others = ''.join(f'<a href="yado-{x["k"]}.html">{E(x["n"])}</a>' for x in ROOMS if x['k'] != o['k'])
        info = ''.join(f'<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a, b in [(L['l_kashi'], L['v_kashi']), (L['l_max'], o['max'])] + o['info'] + [(L['l_time'], L['v_time'])])
        palt = PALT.alts(o['k'], o['n'], C['LANGKEY'], len(o['photos'])) or [L["a_room_photo"].format(n=o["n"], i=i+1) for i in range(len(o['photos']))]
        gal = ''.join(f'<button type="button" data-i="{i}" aria-label="{E(L["a_room_photo"].format(n=o["n"], i=i+1))}"><img src="{P}images/{o["d"]}/{p}" alt="{E(palt[i])}" loading="lazy"></button>' for i, p in enumerate(o['photos']))
        plans = ''.join(f'<button type="button" role="tab" data-i="{i}" aria-selected="{str(i==0).lower()}">{E(C["PLAN_SHORT"][i] if "PLAN_SHORT" in C else a.replace("（朝・夕）",""))}</button>' for i, (a, b) in enumerate(o['prices']))
        names = C.get('PLAN_NAMES', [a for a, b in o['prices']])
        pdata = json.dumps([{'l': names[i], 'p': b, 'd': C['PLAN_DESC'][a]} for i, (a, b) in enumerate(o['prices'])], ensure_ascii=False)
        photos = json.dumps([f'{P}images/{o["d"]}/{p}' for p in o['photos']])
        palts = json.dumps(palt, ensure_ascii=False)
        madori = ''
        if o.get('madori') and L.get('madori_h'):
            mu = f'{P}images/{o["d"]}/{o["madori"]}'
            madori = f'  <p class="sub f">{E(L["madori_h"])}</p>\n  <a class="madori f" href="{mu}" target="_blank" rel="noopener"><img src="{mu}" alt="{E(o["n"])} {E(L["madori_h"])}" loading="lazy"></a>\n  <p class="mnote f">{E(L["madori_note"])}</p>\n'
        s = H(o['n'], YADO_CSS) + top('yado.html', L['back_list_room'])
        s += f"""<section class="hero"><img src="{P}images/{o['d']}/{o['photos'][0]}" alt="{E(o['n'])}">
  <div class="ttl"><small>{o['r']}</small><h1>{E(o['n'])}</h1><p>{E(L['r_hero'].format(max=o['max']))}</p></div></section>
<main class="wrap">
  <p class="yctx f">{''.join('<span>' + E(x) + '</span>' for x in re.findall(r'[^。.]+[。.]\s*', YCTX_T[C['LANGKEY']]))}</p>
  <section class="lead f">{''.join(f'<p>{ph(x, cjk)}</p>' for x in o['lead'])}</section>
  <i class="sen" aria-hidden="true"></i>
  <section class="body f">{''.join(f'<p>{E(x)}</p>' for x in o['body'])}<p>{L['bath_note']}</p></section>
  <h2 class="h f">{L['photos']}</h2>
  <div class="gal f" id="gal">{gal}</div>
  <h2 class="h f">{L['room']}</h2>
  <dl class="info f">{info}</dl>
{madori}  <p class="sub f">{L['eq']}</p>
  <ul class="tags f">{''.join(f'<li>{E(x)}</li>' for x in o['eq'])}</ul>
  <p class="sub f">{L['amen']}</p>
  <ul class="tags f">{''.join(f'<li>{E(x)}</li>' for x in C['AMEN'])}</ul>
  <p class="sub f">{L['amen_req']}</p>
  <ul class="tags f">{''.join(f'<li>{E(x)}</li>' for x in C['AMEN_REQ'])}</ul>
  <p class="tkn f">{E(TKN_T[C['LANGKEY']][0])}<br><a href="takigyo-bu.html">{E(TKN_T[C['LANGKEY']][1])}</a></p>
  <h2 class="h f">{L['price']}</h2>
  <div class="f">
    <div class="plans" role="tablist" aria-label="{L['a_plans']}">{plans}</div>
    <div class="pv" id="pv" aria-live="polite"></div>
  </div>
  <ul class="notes f"><li>{E(L['basis'].format(basis=o['basis']))}</li><li>{L['taxsvc']}</li><li>{L['season']}</li>{('<li>' + E(L['child_note']) + '</li>') if L.get('child_note') else ''}</ul>
  <section class="book f">
    <p>{L['book_room_p']}</p>
    <a class="bk bka" id="bkroom" data-rt="{o['rt']}" href="{HDURL.format(o['rt'])}"><span class="m">{E(L['book_btn'].format(n=o['n']))}</span><span class="s">{E(AV_T[C['LANGKEY']])}</span></a>
    <a class="opl" href="plans.html" style="display:inline-block;margin:14px 0 4px;padding:8px 4px;font-size:13.5px;letter-spacing:.12em;color:#c2a165;border-bottom:1px solid rgba(194,161,101,.45)">{E(OPL_T[C['LANGKEY']])}</a><br>
    <small>{L['book_hd']}</small>
    <div class="qa"><div class="qd" aria-hidden="true"><i></i><b></b><i></i></div><p>{QA_T[C['LANGKEY']]['p']}</p>{qa_row(C['LANGKEY'], 'contact.html#stay=' + urllib.parse.quote(o['n']), QA_T)}</div>
  </section>{SMP.I18.tr(SMP.also_room(), lang, 'pages') if SAMPLE else ''}
  <h2 class="h f">{L['others_room']}</h2>
  <nav class="others f" aria-label="{L['others_room']}">{others}</nav>
</main>
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="{L['a_photo']}"><img id="lbi" alt=""><button class="x" type="button" aria-label="{L['a_close']}">×</button><button class="pr" type="button" aria-label="{L['a_prev']}">‹</button><button class="nx" type="button" aria-label="{L['a_next']}">›</button></div>
"""
        extra = ("const P=" + pdata + ",PH=" + photos + ",PA=" + palts + ",PER=" + json.dumps(L['per'], ensure_ascii=False) + """;
  const pv=document.getElementById('pv'),tabs=[...document.querySelectorAll('.plans button')];
  const BKA=document.getElementById('bkroom'),BKP=""" + json.dumps(HD_PLANS) + """,BKB=""" + json.dumps(HDBASE) + """;
  const show=i=>{tabs.forEach((t,j)=>t.setAttribute('aria-selected',String(i===j)));pv.innerHTML='';const b=document.createElement('b');b.textContent=P[i].p;const sp=document.createElement('span');sp.textContent=P[i].l+'　'+PER;const p=document.createElement('p');p.textContent=P[i].d;pv.append(b,sp,p);if(BKA)BKA.href=BKB+'&planCd='+BKP[i]+'&roomTypeCd='+BKA.dataset.rt};
  tabs.forEach((t,i)=>t.addEventListener('click',()=>show(i)));show(0);
  const lb=document.getElementById('lb'),lbi=document.getElementById('lbi');let cur=0;
  const open=i=>{cur=(i+PH.length)%PH.length;lbi.src=PH[cur];lbi.alt=PA[cur]||'';lb.classList.add('on')};
  document.querySelectorAll('#gal button').forEach(b=>b.addEventListener('click',()=>open(+b.dataset.i)));
  lb.querySelector('.x').addEventListener('click',()=>lb.classList.remove('on'));
  lb.querySelector('.pr').addEventListener('click',e=>{e.stopPropagation();open(cur-1)});
  lb.querySelector('.nx').addEventListener('click',e=>{e.stopPropagation();open(cur+1)});
  lb.addEventListener('click',e=>{if(e.target===lb)lb.classList.remove('on')});
  addEventListener('keydown',e=>{if(!lb.classList.contains('on'))return;if(e.key==='Escape')lb.classList.remove('on');if(e.key==='ArrowLeft')open(cur-1);if(e.key==='ArrowRight')open(cur+1)});""")
        WR(f'{out}/yado-{o["k"]}.html', s + FOOT.replace('EXTRA', extra))
    # ---- 食
    K = C['SHOKU']; MT = MEAL_T[C['LANGKEY']]
    def course(c, img, yen, ex):
        name, alt, desc, cl = c
        return (f'<article class="course f"><figure{' class="tall"' if img.startswith('chef') else ''}><img src="{P}images/restaurant/{img}" alt="{E(alt)}" loading="lazy"></figure>'
                f'<div><h3>{E(name)}</h3><p class="yen">¥{yen:,}<small>{K["taxin"]}（{K["taxex"]} ¥{ex:,}）</small></p>'
                + (f'<p>{E(desc)}</p>' if desc else '') + (f'<p class="cl">{E(cl)}</p>' if cl else '') + '</div></article>')
    s = H(K['title'], SHOKU_CSS) + top('index.html', L['back_top'])
    s += f"""<section class="hero" style="--p:50% 50%"><img src="{P}images/zz/shoku.webp" alt="{E(K['alt_hero'])}">
  <div class="ttl"><small>DINING</small><h1>{E(K['h1'])}</h1><p>{E(K['sub'])}</p></div></section>
<main class="wrap">
  <section class="lead f">{K['lead']}</section>
  <i class="sen" aria-hidden="true"></i>
  <h2 class="h f">{K['dinner']}</h2>
  {course(K['c1'], 'chef.webp', 33000, 30000)}
  {course(K['c2'], 'kaiseki.jpg', 16500, 15000)}
  <h2 class="h f">{K['breakfast']}</h2>
  {course(K['c3'], 'breakfast.webp', 2750, 2500)}
  <h2 class="h f">{K['about']}</h2>
  <ul class="notes f">{''.join(f'<li>{E(x)}</li>' for x in K['notes'])}</ul>
  <section class="book f" id="meal">
    <b class="mh">{E(MT['h'])}</b>
    <p>{MT['p']}</p>
    <div class="qa">{qa_row(C['LANGKEY'], 'contact.html#meal', MEAL_T)}</div>
    <div class="qd" aria-hidden="true"><i></i><b></b><i></i></div><div class="st2"><p>{K['book_p']}</p><a class="lk" href="yado.html">{E(K['book_btn'])}</a></div>
  </section>
</main>
"""
    WR(f'{out}/shoku.html', s + FOOT.replace('EXTRA', ''))
    # ---- お知らせ
    NEWS = [n for n in C['NEWS'] if n['k'] != 'aso-fukkou']
    items = ''.join(f'<li><a class="f" href="oshirase-{n["k"]}.html"><span class="m">{n["d"]}<span>{E(n["c"])}</span></span><b>{E(n["t"])}</b><p>{E(n["sm"])}</p></a></li>' for n in NEWS)
    s = H(L['news_h'], PAGE_CSS) + top('index.html', L['back_top'])
    s += f'<section class="ph2"><small>INFORMATION</small><h1>{L["news_h"]}</h1></section><main class="wrap"><ul class="nl">{items}</ul></main>'
    WR(f'{out}/oshirase.html', s + FOOT.replace('EXTRA', ''))
    for n in NEWS:
        s = H(n['t'], PAGE_CSS) + top('oshirase.html', L['back_news'])
        s += f'<section class="ph2"><small>INFORMATION</small></section><main class="wrap ar"><p class="m">{E(n["dl"])}　{E(n["c"])}</p><h1>{E(n["t"])}</h1>{n["body"]}<a class="back2" href="oshirase.html">← {L["back_news2"]}</a></main>'
        WR(f'{out}/oshirase-{n["k"]}.html', s + FOOT.replace('EXTRA', ''))
    # ---- よくある質問
    FAQ = C['FAQ']
    toc = ''.join(f'<a href="#q{i}">{E(c)}</a>' for i, (c, _) in enumerate(FAQ))
    body = ''.join(f'<h2 id="q{i}">{E(c)}</h2>' + ''.join(f'<details><summary>{E(q)}</summary><div class="a">{a}</div></details>' for q, a in qs) for i, (c, qs) in enumerate(FAQ))
    s = H(L['faq_h'], PAGE_CSS) + top('index.html', L['back_top'])
    s += f'<section class="ph2"><small>FAQ</small><h1>{L["faq_h"]}</h1></section><nav class="toc" aria-label="{L["a_faq_toc"]}">{toc}</nav><main class="wrap fq">{body}</main>'
    WR(f'{out}/faq.html', s + FOOT.replace('EXTRA', ''))
    PV = LEGAL.PRIVACY[C['LANGKEY']]
    body = f'<p class="pv-lead">{E(PV["lead"])}</p>'
    for h2, ps in PV['secs']:
        body += f'<h2>{E(h2)}</h2>' + (f'<p>{E(ps[0])}</p>' if len(ps) == 1 else ('<ul>' + ''.join(f'<li>{E(x)}</li>' for x in ps) + '</ul>' if len(ps) > 2 else ''.join(f'<p>{E(x)}</p>' for x in ps)))
    body += f'<h2>{E(PV["contact_h"])}</h2><p>{PV["contact"]}</p><p class="pv-date">{LEGAL.DATE[C["LANGKEY"]]}</p>'
    s = H(PV['h'], PAGE_CSS + PRIV_CSS) + top('index.html', L['back_top'])
    s += f'<section class="ph2"><small>{PV["small"]}</small><h1>{E(PV["h"])}</h1></section><main class="wrap pv">{body}</main>'
    WR(f'{out}/privacy.html', s + FOOT.replace('EXTRA', ''))
    X = EXTRAM.T[C['LANGKEY']]
    nmax = sum(int(re.sub(r'\D', '', o['max'])) for o in C['ROOMS'])
    opts = ''.join(f'<option>{E(k)}</option>' for k in X['kinds'])
    form = (f'<form id="cf" action="{EXTRAM.ENDPOINT}" method="post" data-ok="{E(X["ok"])}" data-ng="{E(X["ng"])}" data-sending="{E(X["sending"])}">'
            f'<input type="hidden" name="form" value="hp-contact"><input type="hidden" name="lang" value="{lang}">'
            f'<div class="hp" aria-hidden="true"><input type="text" name="website" tabindex="-1" autocomplete="off"></div>'
            f'<div><label for="c-kind">{E(X["kind"])}</label><select id="c-kind" name="kind">{opts}</select></div>'
            f'<div><label for="c-name">{E(X["name"])}</label><input id="c-name" name="name" type="text" required maxlength="100" autocomplete="name"></div>'
            f'<div><label for="c-mail">{E(X["email"])}</label><input id="c-mail" name="email" type="email" required maxlength="200" autocomplete="email"></div>'
            f'<div><label for="c-tel">{E(X["tel"])}<small>{E(X["opt"])}</small></label><input id="c-tel" name="tel" type="tel" maxlength="40" autocomplete="tel"></div>'
            f'<div><label for="c-msg">{E(X["msg"])}</label><textarea id="c-msg" name="message" required maxlength="4000"></textarea></div>'
            f'<button type="submit">{E(X["send"])}</button><p class="st" id="cst" role="status" aria-live="polite"></p>'
            f'<p class="pvn">{E(X["pv"])}　<a href="privacy.html">{E(X["pv_link"])}</a></p></form>')
    body = (f'<p class="lead">{E(X["lead"])}</p><p class="ns">{E(X["ns"])}</p>{form}<h2 id="group">{E(X["g_h"])}</h2><p>{E(X["g_p"].format(n=len(C["ROOMS"]), max=nmax))}</p>'
            f'<h2>{E(X["direct"])}</h2><p>TEL 0967-24-5090<br>meihodoliving@gmail.com</p>')
    s = H(X['h'], PAGE_CSS + EXTRAM.CSS) + top('index.html', L['back_top'])
    s += f'<section class="ph2"><small>CONTACT</small><h1>{E(X["h"])}</h1></section><main class="wrap ct">{body}</main>'
    meal_js = ("<script>{const h=location.hash,k=document.getElementById('c-kind'),m=document.getElementById('c-msg');if(h==='#meal'){if(k)k.selectedIndex=2;if(m)m.placeholder=" + json.dumps(MEAL_T[C['LANGKEY']]['hint'], ensure_ascii=False) + "}"
               "else if(h.indexOf('#stay=')===0){if(k)k.selectedIndex=0;if(m){m.placeholder=" + json.dumps(QA_T[C['LANGKEY']]['hint'], ensure_ascii=False) + ";let n='';try{n=decodeURIComponent(h.slice(6))}catch(e){}if(n&&!m.value)m.value='【'+n.slice(0,40)+'】\\n'}}"
               "else if(h.indexOf('#exp=')===0){if(k)k.selectedIndex=1;if(m){m.placeholder=" + json.dumps(QA_T[C['LANGKEY']]['hint'], ensure_ascii=False) + ";let n='';try{n=decodeURIComponent(h.slice(5))}catch(e){}if(n&&!m.value)m.value='【'+n.slice(0,40)+'】\\n'}}}</script>")   # 2026-12-13 体験のページから来たら、ご用件を「体験について」にし、体験名を書き込んでおく   # 2026-12-13 料亭の「フォームで問い合わせる」から来たら、ご用件を「お食事について」にする
    if PREVIEW and lang == 'ja':
        meal_js += "<script>if(location.hash==='#dantai'){var k=document.getElementById('c-kind');if(k)k.selectedIndex=3;}</script>"
        s = s.replace(f'<h2 id="group">{E(X["g_h"])}</h2><p>{E(X["g_p"].format(n=len(C["ROOMS"]), max=nmax))}</p>', f'<h2 id="group">{E(X["g_h"])}</h2><p>{E(X["g_p"].format(n=len(C["ROOMS"]), max=nmax))}</p><p><a class="lk2" href="dantai.html">くわしく見る</a></p>', 1)
    WR(f'{out}/contact.html', s + EXTRAM.JS + meal_js + FOOT.replace('EXTRA', ''))
    rows = ''.join(f'<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a, b in X['co_rows'])
    s = H(X['co_h'], PAGE_CSS + EXTRAM.CSS) + top('index.html', L['back_top'])
    s += f'<section class="ph2"><small>COMPANY</small><h1>{E(X["co_h"])}</h1></section><main class="wrap co"><dl>{rows}</dl></main>'
    WR(f'{out}/company.html', s + FOOT.replace('EXTRA', ''))
    if PREVIEW and lang == 'ja':   # 2026-12-15 施設長: 団体・研修・旅行会社の方へのページを作る(まずサンプル・日本語)。事実だけで書く(料金・手数料は載せない)
        G_ROWS = [('ご宿泊', '一棟貸しの宿泊棟が6棟あり、あわせて約30名様がお泊まりいただけます。'),
                  ('日本文化の体験', '弓道・居合道・剣道・空手・茶道・華道・和太鼓・盆石・滝行、これらを組み合わせた侍体験。1回1名様から10名様まで承ります。それより多い人数は、組み分けなどをご相談ください。'),
                  ('研修・講話の場所', '武道場をお使いいただけます。座ってお話を聞く形で、約50名様が入れます。'),
                  ('お食事', '敷地内の料亭で、懐石・鮨をご用意します。人数と内容はご相談ください。'),
                  ('バス', '中型バス・マイクロバスは、2台まで敷地内に入れます。大型バスは入れません。'),
                  ('送迎', 'JR市ノ川駅・JR阿蘇駅まで、無料で送迎します。人数はご相談ください。'),
                  ('ご案内の言葉', '日本語・英語・中国語で体験をご案内できます。')]
        G_EX = [('企業研修', '武道場での研修のあと、弓道や茶道で心を整え、宿泊棟に分かれてお泊まりいただけます。'),
                ('修学旅行・教育旅行', '居合道・茶道・弓道・大太鼓を順に体験する侍体験で、日本の武道と文化にふれていただけます。'),
                ('海外からのツアー', '和太鼓や茶道など、短い時間の体験を組み合わせ、英語・中国語でご案内します。')]
        rows = ''.join(f'<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a, b in G_ROWS)
        exs = ''.join(f'<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a, b in G_EX)
        body = ('<p class="lead">鳴鳳堂では、団体でのご宿泊、企業研修、修学旅行・教育旅行、旅行会社様のツアーを承っています。宿泊・日本文化の体験・お食事を、一つの敷地の中で組み合わせていただけます。</p>'
                f'<figure class="gp-f"><img src="{P}images/top/budojo2.webp" alt="武道場" loading="lazy" width="1600" height="1067"><figcaption>武道場</figcaption></figure>'
                f'<h2>受け入れの目安</h2><dl>{rows}</dl>'
                f'<h2>組み合わせの例</h2><dl>{exs}</dl>'
                '<h2>旅行会社の方へ</h2><p>料金表（タリフ）をお送りします。ご予約・お問い合わせはメールで承り、2営業日以内にお返事します。仮押さえは7日間まで承ります。</p><p><a href="mailto:meihodoliving@gmail.com">meihodoliving@gmail.com</a></p>'
                '<h2>お問い合わせ</h2><p>人数・日程・ご希望の体験やお食事をお知らせください。内容に合わせてご提案します。</p>'
                '<p class="gp-b"><a class="lk2" href="contact.html#dantai">フォームで問い合わせる</a></p><p>TEL <a href="tel:0967245090">0967-24-5090</a></p>')
        G_CSS = ('<style>.gp p{font-size:15px;line-height:2.1;letter-spacing:.05em}.gp h2{margin:56px 0 18px;font-weight:300;font-size:21px;letter-spacing:.2em;color:var(--kin)}'
                 '.gp .gp-f{margin:36px 0 0}.gp .gp-f img{width:100%;height:auto;display:block}.gp figcaption{font-size:12px;letter-spacing:.2em;color:var(--kami2);margin-top:8px;text-align:right}.gp .gp-b{margin:26px 0 18px}</style>')
        s = H('団体・研修・旅行会社の方へ', PAGE_CSS + EXTRAM.CSS + G_CSS) + top('index.html', L['back_top'])
        s += f'<section class="ph2"><small>GROUPS</small><h1>団体・研修・旅行会社の方へ</h1></section><main class="wrap co gp">{body}</main>'
        WR(f'{out}/dantai.html', s + FOOT.replace('EXTRA', ''))
    NT_, nbody = NEARM.render(C['LANGKEY'])
    s = H(NT_['h'], PAGE_CSS + EXTRAM.CSS + NEARM.CSS) + top('index.html', L['back_top'])
    s += f'<section class="ph2"><small>{NT_["small"]}</small><h1>{E(NT_["h"])}</h1></section><main class="wrap nr">{nbody}</main>'
    WR(f'{out}/around.html', s + FOOT.replace('EXTRA', ''))
    PT = PLANSM.T[C['LANGKEY']]
    pbody = ''
    for pk, pcd, pimg in PLANSM.PLANS:
        lab, pname, pdesc = PT['p'][pk]
        rows = ''.join(f'<a class="rm" href="{PLANSM.BOOK.format(plan=pcd, room=o["rt"])}" target="_blank" rel="noopener"><img src="{P}images/yado/{o["k"]}-0s.webp" alt="" loading="lazy" width="76" height="56"><span class="n">{E(o["n"])}<small>{E(PT["upto"].format(o["max"]))}</small></span><span class="p">{E(PT["see"])}<i></i></span></a>' for o in C['ROOMS'])
        pbody += f'<section class="pl f" id="p-{pk}"><div class="ph" role="img" aria-label="{E(pname)}" style="background-image:url({P}{pimg})"></div><div class="tx"><small>{E(lab)}</small><h2>{E(pname)}</h2><p>{E(pdesc)}</p></div><div class="rms"><div class="rh">{E(PT["pick"])}</div>{rows}</div></section>'
    pnav = ''.join(f'<a href="#p-{pk}">{E(PT["p"][pk][1])}</a>' for pk, _, _ in PLANSM.PLANS)
    s = H(PT['h'], PAGE_CSS + PLANSM.CSS + CXL_CSS) + top('yado.html', L['back_list_room'])
    s += f'<section class="ph2"><small>PLANS</small><h1>{E(PT["h"])}</h1></section><p class="plead">{E(PT["lead"])}</p><nav class="pnav" aria-label="{E(PT["nav"])}">{pnav}</nav><main>{pbody}</main>'
    s += cancel_block(C) + '<p class="pnote">' + '<br>'.join(E(x) for x in PT['note']) + '</p>'
    WR(f'{out}/plans.html', s + FOOT.replace('EXTRA', ''))

    # ---- アクセス
    A = C['ACCESS']
    AML = {'ja': 'ja', 'en': 'en', 'zh-CN': 'zh-cn', 'zh-TW': 'zh-tw', 'ko': 'ko'}.get(C['HTMLLANG'], 'en')
    AMN = {
     'ja': ('鳴鳳堂までの行き方', '飛行機', '高速道路（九州自動車道）', '一般道（国道57号）', 'JR（九州新幹線・鹿児島本線・豊肥本線）', '空港ライナー', '無料送迎（要連絡）', '九州の中の鳴鳳堂の位置と行き方の地図', '熊本〜阿蘇の拡大図', '福岡空港から', '地下鉄で博多駅へ。博多駅からJR（九州新幹線・鹿児島本線）で熊本駅へ、または車で九州自動車道を通って熊本ICへ', '国際線', '福岡空港：韓国・台湾・香港・中国・東南アジアなど<br>阿蘇くまもと空港：韓国・台湾<br>（主な就航先です。最新の運航は各空港でご確認ください）'),
     'en': ('How to get to Meihodo', 'Flights', 'Expressway (Kyushu Expressway)', 'Road (Route 57)', 'JR (Kyushu Shinkansen, Kagoshima & Hōhi lines)', 'Airport Liner bus', 'Free pick-up (contact us)', 'Map of Kyushu showing where Meihodo is and how to get there', 'Close-up map of Kumamoto to Aso', 'From Fukuoka Airport', 'Subway to Hakata Station, then JR (Kyushu Shinkansen or Kagoshima Line) to Kumamoto Station, or drive the Kyushu Expressway to Kumamoto IC', 'International flights', 'Fukuoka Airport: Korea, Taiwan, Hong Kong, China, Southeast Asia and more<br>Aso Kumamoto Airport: Korea, Taiwan<br>(Main destinations. Please check each airport for current schedules.)'),
     'zh-cn': ('前往鸣凤堂的交通方式', '飞机', '高速公路（九州自动车道）', '一般道路（国道57号）', 'JR（九州新干线・鹿儿岛本线・丰肥本线）', '机场巴士', '免费接送（需提前联系）', '九州地图：鸣凤堂的位置与交通方式', '熊本〜阿苏放大图', '从福冈机场出发', '乘地铁至博多站，再乘JR（九州新干线・鹿儿岛本线）至熊本站；或自驾经九州自动车道至熊本IC', '国际航线', '福冈机场：韩国・台湾・香港・中国大陆・东南亚等<br>阿苏熊本机场：韩国・台湾<br>（主要航线。最新航班请向各机场确认）'),
     'zh-tw': ('前往鳴鳳堂的交通方式', '飛機', '高速公路（九州自動車道）', '一般道路（國道57號）', 'JR（九州新幹線・鹿兒島本線・豐肥本線）', '機場巴士', '免費接送（需提前聯絡）', '九州地圖：鳴鳳堂的位置與交通方式', '熊本〜阿蘇放大圖', '從福岡機場出發', '搭地鐵至博多站，再搭JR（九州新幹線・鹿兒島本線）至熊本站；或自駕經九州自動車道至熊本IC', '國際航線', '福岡機場：韓國・台灣・香港・中國大陸・東南亞等<br>阿蘇熊本機場：韓國・台灣<br>（主要航線。最新航班請向各機場確認）'),
     'ko': ('메이호도 오시는 길', '비행기', '고속도로(규슈 자동차도)', '일반도로(국도 57호)', 'JR(규슈 신칸센・가고시마 본선・호히 본선)', '공항 리무진버스', '무료 송영(사전 연락)', '규슈 지도: 메이호도의 위치와 오시는 길', '구마모토〜아소 확대 지도', '후쿠오카 공항에서', '지하철로 하카타역까지, 하카타역에서 JR(규슈 신칸센・가고시마 본선)로 구마모토역까지, 또는 차로 규슈 자동차도를 거쳐 구마모토 IC까지', '국제선', '후쿠오카 공항: 한국・대만・홍콩・중국・동남아시아 등<br>아소 구마모토 공항: 한국・대만<br>(주요 취항지입니다. 최신 운항 정보는 각 공항에서 확인해 주세요.)'),
    }[AML]
    def accmap(A):
        def t(row): return f'{E(row[0])}　{E(row[1])}'
        rows = [('air', AMN[1], t(A['air'][0]) + '<br>' + t(A['air'][1])),
                ('hw', AMN[2], t(A['car'][0])),
                ('road', AMN[3], t(A['car'][1]) + '<br>' + t(A['car'][2]) + '<br>' + t(A['air'][2])),
                ('rail', AMN[4], t(A['train'][0])),
                ('liner', AMN[5], t(A['air'][3])),
                ('pick', AMN[6], E(A['train_n'][0]) if A['train_n'] else ''),
                ('fuk', AMN[9], E(AMN[10])),
                ('intl', AMN[11], AMN[12])]
        lg = ''.join(f'<li><i class="ln {k}" aria-hidden="true"></i><div><b>{E(n)}</b><span>{x}</span></div></li>' for k, n, x in rows)
        return (f'<div class="accmap f"><figure class="am-main"><img src="{P}images/zz/accmap-{AML}-main.svg" alt="{E(AMN[7])}" width="900" height="1185" loading="lazy"></figure>'
                f'<div class="am-side"><figure class="am-zoom"><img src="{P}images/zz/accmap-{AML}-zoom.svg" alt="{E(AMN[8])}" width="520" height="327" loading="lazy"></figure>'
                f'<div class="am-lg"><p>{E(AMN[0])}</p><ul>{lg}</ul></div></div></div>')
    MAPQ = '%E7%86%8A%E6%9C%AC%E7%9C%8C%E9%98%BF%E8%98%87%E5%B8%82%E6%B0%B8%E8%8D%891943-28'
    def kv(rows): return '<dl class="kv f">' + ''.join(f'<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a, b in rows) + '</dl>'
    def nt(xs): return ('<ul class="notes f">' + ''.join(f'<li>{E(x)}</li>' for x in xs) + '</ul>') if xs else ''
    s = H(A['title'], PAGE_CSS + ACCESS_CSS) + top('index.html', L['back_top'])
    s += f"""<section class="hero" style="--p:50% 45%"><img src="{P}images/zz/shikichi.webp" alt="{E(A['alt'])}">
  <div class="ttl"><small>ACCESS</small><h1>{E(A['h1'])}</h1><p>{E(A['sub'])}</p></div></section>
<main class="wrap">
  <section class="lead f">{A['lead']}</section>
  <i class="sen" aria-hidden="true"></i>
  <h2 class="h f">{A['h_addr']}</h2>
  <dl class="kv f"><div><dt>{A['addr_l']}</dt><dd>{E(A['addr'])}</dd></div><div><dt>{A['tel_l']}</dt><dd><a href="tel:+81967245090">0967-24-5090</a></dd></div><div><dt>{A['mail_l']}</dt><dd><a href="mailto:meihodoliving@gmail.com">meihodoliving@gmail.com</a></dd></div></dl>
  <h2 class="h f">{A['h_map']}</h2>
  {accmap(A)}
  <p class="mapb f"><a class="bk" href="https://www.google.com/maps/search/?api=1&amp;query=%E9%B3%B4%E9%B3%B3%E5%A0%82%20Meihodo&amp;query_place_id=ChIJT6rBIanfQDURDlUGnWXQybI">{E(A['map_btn'])}<i></i></a></p>
  <h2 class="h f">{A['h_car']}</h2>
  {kv(A['car'])}{nt(A['car_n'])}
  <h2 class="h f">{A['h_train']}</h2>
  {kv(A['train'])}{nt(A['train_n'])}
  <h2 class="h f">{A['h_air']}</h2>
  {kv(A['air'])}{nt(A['air_n'])}
  <section class="book f">
    <p>{A['book_p']}</p>
    <div class="qa">{qa_row(C['LANGKEY'], 'contact.html', QA_T)}</div>
  </section>
</main>
"""
    WR(f'{out}/access.html', s + FOOT.replace('EXTRA', ''))

    if SAMPLE:
        s = H(SMP.I18.t1('鳴鳳堂での一日', lang), PAGE_CSS) + top('index.html', L['back_top']) + SMP.day_page(P, C['EXP'], lang, C['ROOMS'], C['ASO']).replace('QAROW', qa_row(C['LANGKEY'], 'contact.html', QA_T))
        WR(f'{out}/ichinichi.html', s + FOOT.replace('EXTRA', ''))
        for pk in ('yukkuri', 'sukoshi', 'jikkuri'):   # 2026-12-14 過ごし方の例をそれぞれのページに
            n_ = next(n for kk, n, _, _ in SMP.DAYS if kk == pk)
            WR(f'{out}/plan-{pk}.html', H(SMP.I18.t1(n_, lang) + '｜' + SMP.I18.t1('鳴鳳堂での一日', lang), PAGE_CSS) + top('ichinichi.html', SMP.I18.t1('鳴鳳堂での一日', lang)) + SMP.plan_page(P, pk, C['EXP'], lang) + FOOT.replace('EXTRA', ''))
    # ---- 鳴鳳堂について（施設紹介）
    B = C['ABOUT']
    facts = ''.join(f'<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a, b in B['facts'])
    NEWIMG = {'budojo': 'budojo2', 'kyudojo': 'kyudojo2', 'odaiko': 'odaiko2'}  # 2026-12-09 写真の差し替え(施設長)
    MAPL = {'ja': 'ja', 'en': 'en', 'zh-CN': 'zh', 'zh-TW': 'zh-TW', 'ko': 'ko'}.get(C['HTMLLANG'], 'en')
    facs = ''.join(f'<article class="fac f"><figure><img class="fi" src="{P}images/top/{NEWIMG.get(k, k)}.webp" alt="{E(n)}" loading="lazy"></figure>'
                   f'<div><small>{r}</small><h3>{E(n)}</h3><i aria-hidden="true"></i><p>{E(d)}</p></div></article>' for k, r, n, d in B['items'])
    nxt = ''.join(f'<a href="{h}">{E(B[k])}</a>' for h, k in [('michi.html', 'n_michi'), ('yado.html', 'n_yado'), ('shoku.html', 'n_shoku'), ('access.html', 'n_access')])
    _sp = lambda x: '<p>' + (E(x) if isinstance(x, str) else ''.join(f'<span class="nw">{E(y)}</span>' for y in x)) + '</p>'
    story = (f'<h2 class="h f">{E(B["story_h"])}</h2><section class="story f">' + '<i class="sg" aria-hidden="true"></i>'.join(''.join(_sp(x) for x in grp) for grp in B['story'])
             + '</section><style>.story{text-align:center}.story p{font-size:14.5px;color:#d6cdbb;line-height:2.3;letter-spacing:.1em;margin:0 0 6px}.story .sg{display:block;width:1px;height:34px;margin:22px auto;background:linear-gradient(rgba(194,161,101,0),rgba(194,161,101,.6),rgba(194,161,101,0))}html:not([lang="ja"]) .story p{letter-spacing:.04em;line-height:2;margin:0 0 10px}@media (min-width:1025px){.story p{font-size:18px}}</style>')
    lead = B['lead']
    if B.get('one'):   # 2026-12-14 施設長の指示: 上の文章と成り立ちを一つに
        lead = '<div class="story one">' + '<i class="sg" aria-hidden="true"></i>'.join(''.join(_sp(x) for x in grp) for grp in B['one']) + '</div>' + story[story.index('<style>'):]
        story = ''
    s = H(B['title'], ABOUT_CSS) + top('index.html', L['back_top'])
    s += f"""<section class="hero wide" style="--p:50% 40%"><img src="{P}images/zz/meiho.webp" alt="{E(B['top_alt'])}">
  <div class="ttl"><small>ABOUT MEIHODO</small><h1>{E(B['h1'])}</h1><p>{E(B['sub'])}</p></div></section>
<main class="wrap">
  <section class="lead f">{lead + (SMP.I18.tr(SMP.ABOUT_LINK, lang, 'pages') if SAMPLE else '')}</section>
  <i class="sen" aria-hidden="true"></i>
  {story}
  <h2 class="h f">{B['h_fac']}</h2>
</main>
<section class="facs">{facs}</section>
<main class="wrap">
  <h2 class="h f">{B['h_next']}</h2>
  <nav class="others f" aria-label="{B['h_next']}">{nxt}</nav>
</main>
"""
    WR(f'{out}/about.html', s + FOOT.replace('EXTRA', ''))
    print('built', lang)

ABOUT_CSS = """<style>
@media (max-width:760px){.hero.wide{height:auto;min-height:0;padding-top:92px}.hero.wide img{position:relative;inset:auto;height:auto;aspect-ratio:16/9;animation:none;transform:none}
 .hero.wide::after{background:linear-gradient(180deg,var(--yami) 0,rgba(11,14,23,0) 96px,rgba(11,14,23,0) 60%,var(--yami) 100%)}
 .hero.wide .ttl{position:relative;inset:auto;left:auto;right:auto;bottom:auto;transform:none;margin-top:22px;padding:0 20px 10px;z-index:2}
 .hero.wide .ttl h1{font-size:clamp(22px,7vw,30px)!important;letter-spacing:.12em!important;padding-left:.12em;white-space:nowrap}}
.nums{display:grid;grid-template-columns:repeat(3,1fr);max-width:620px;margin:44px auto 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.nums div{padding:22px 6px;text-align:center}.nums div+div{border-left:1px solid var(--line)}
.nums dt{font-size:11px;letter-spacing:.3em;color:var(--kin);margin-bottom:8px}.nums dd{margin:0;font-size:clamp(14px,3.9vw,19px);letter-spacing:.08em}
.smap{margin:34px auto 10px;max-width:980px}
.smap img{display:block;width:100%;height:auto;border:1px solid var(--line)}
.facs{padding:clamp(30px,6vh,60px) 0 0}
.fac{position:relative;min-height:clamp(440px,52vw,760px);margin:0 0 clamp(36px,6vh,70px);overflow:hidden}
.fac figure{position:absolute;top:0;bottom:0;left:0;width:74%;margin:0;background:#05070c}
.fac figure::after{content:"";position:absolute;inset:-1px;background:linear-gradient(90deg,rgba(11,14,23,0) 40%,rgba(11,14,23,.78) 76%,var(--yami) 96%)}
.fac:nth-child(even) figure{left:auto;right:0}
.fac:nth-child(even) figure::after{background:linear-gradient(270deg,rgba(11,14,23,0) 40%,rgba(11,14,23,.78) 76%,var(--yami) 96%)}
.fac img{width:100%;height:100%;object-fit:cover;display:block;filter:saturate(.92) brightness(.92)}
.fac>div{position:absolute;top:50%;right:6%;transform:translateY(-50%);width:min(34%,440px);z-index:1}
.fac:nth-child(even)>div{right:auto;left:6%}
.fac small{display:block;font-size:11px;letter-spacing:.42em;color:var(--kin);margin-bottom:14px}
.fac h3{margin:0;font-weight:300;font-size:clamp(24px,2.8vw,34px);letter-spacing:.22em}
.fac div>i{display:block;width:34px;height:1px;background:var(--kin);margin:22px 0}
.fac p{margin:0;font-size:15px;line-height:2.2;color:#d6cdbb}
@media (max-width:760px){.smap{margin:26px -6px 4px}
 .fac{min-height:0;margin-bottom:56px}
 .fac figure,.fac:nth-child(even) figure{position:relative;left:auto;right:auto;width:100%;aspect-ratio:4/3}
 .fac figure::after,.fac:nth-child(even) figure::after{background:linear-gradient(180deg,rgba(11,14,23,0) 55%,var(--yami) 100%)}
 .fac>div,.fac:nth-child(even)>div{position:relative;top:auto;left:auto;right:auto;transform:none;width:auto;margin-top:-34px;padding:0 26px;text-align:center}
 .fac div>i{margin:20px auto}.fac p{font-size:14px;line-height:2.1}}
</style>
"""
CXL_CSS = """<style>
.cxl{max-width:640px;margin:0 auto;padding:clamp(50px,9vh,100px) 22px clamp(30px,6vh,60px);text-align:center}
.cxl small{display:block;font:500 11px/1 "Cormorant Garamond",serif;letter-spacing:.55em;padding-left:.55em;color:var(--kin);margin-bottom:14px}
.cxl h2{margin:0 0 18px;font-weight:300;font-size:clamp(22px,3vw,28px);letter-spacing:.24em;padding-left:.24em}
.cxl p{margin:0 0 22px;font-size:14px;letter-spacing:.06em;color:var(--kami2);line-height:2}
.cxl dl{margin:0;border-top:1px solid var(--line);text-align:left}
.cxl dl div{display:flex;justify-content:space-between;gap:18px;padding:15px 4px;border-bottom:1px solid var(--line);font-size:14.5px;letter-spacing:.05em}
.cxl dt{color:var(--kami)}.cxl dd{margin:0;color:var(--kami2);text-align:right}
.cxl .more{display:inline-block;margin-top:24px;min-height:44px;line-height:44px;font-size:13px;letter-spacing:.14em;color:var(--kin)}
</style>"""
PRIV_CSS = """<style>
.pv{padding-bottom:40px}.pv h2{margin:46px 0 12px;font-weight:400;font-size:15px;letter-spacing:.24em;color:var(--kin)}
.pv p,.pv li{font-size:14.5px;line-height:2.1;letter-spacing:.05em;color:var(--kami2)}.pv p{margin:0 0 10px}
.pv ul{margin:0;padding-left:1.3em}.pv .pv-lead{color:var(--kami)}.pv .pv-date{margin-top:44px;font-size:12.5px;opacity:.75;text-align:right}
@media (max-width:600px){.ph2 h1{letter-spacing:.16em;padding-left:.16em;font-size:26px}}
</style>"""
ACCESS_CSS = """<style>
.accmap{position:relative;width:min(1240px,94vw);margin-left:calc(50% - min(1240px,94vw) / 2);margin-top:26px;margin-bottom:8px;display:grid;grid-template-columns:minmax(0,1.45fr) minmax(0,1fr);gap:clamp(18px,2.4vw,34px);align-items:start}
.accmap figure{margin:0}.accmap img{display:block;width:100%;height:auto;border:1px solid var(--line)}
.am-lg p{margin:22px 0 6px;color:var(--kin);letter-spacing:.24em;font-size:15px}
.am-lg ul{list-style:none;margin:0;padding:0}
.am-lg li{display:grid;grid-template-columns:52px minmax(0,1fr);gap:12px;align-items:start;padding:12px 0;border-bottom:1px solid var(--line)}
.am-lg b{display:block;font-weight:400;color:var(--kami);font-size:14.5px;letter-spacing:.06em;margin-bottom:3px}
.am-lg span{display:block;color:var(--kami2);font-size:13px;line-height:1.8;letter-spacing:.04em}
.am-lg .ln{display:block;height:0;margin-top:.75em;border-top:2px solid var(--kin)}
.am-lg .ln.air{border-top:2px dashed var(--kin)}
.am-lg .ln.hw{height:5px;border:2px solid var(--kin);border-left:0;border-right:0;margin-top:.6em}
.am-lg .ln.rail{height:3px;border:0;margin-top:.7em;background:repeating-linear-gradient(90deg,#ece4d3 0 6px,#0b0e17 6px 12px);box-shadow:0 0 0 1px #ece4d3}
.am-lg .ln.liner{border-top:2px dashed #d98c5f}
.am-lg .ln.pick{border-top:3px dotted var(--kin)}
.am-lg .ln.fuk{border-top:2px dashed var(--kin);width:22px;height:22px;border:1.5px solid var(--kin);border-radius:50%;margin-top:0}
.am-lg .ln.intl{border-top:2px dotted #9db4c8}
@media (max-width:900px){.accmap{grid-template-columns:minmax(0,1fr);width:auto;left:auto;transform:none;margin-left:-6px;margin-right:-6px}}

.mapw{position:relative;aspect-ratio:4/3;max-height:460px;width:100%;margin:0 0 22px;border:1px solid rgba(194,161,101,.25);background:#05070c;overflow:hidden}
.mapw iframe{position:absolute;inset:0;width:100%;height:100%;border:0;filter:grayscale(.35) brightness(.88)}
.mapb{text-align:center;margin:0 0 10px}
.kv a{color:inherit;text-decoration:underline;text-underline-offset:4px;text-decoration-color:rgba(194,161,101,.6)}
@media (min-width:700px){.mapw{aspect-ratio:16/9}}
</style>
"""
# 2026-12-13 施設長の指示: 予約ボタンは四角をやめ、文字の下に金の線(見本A)。下に小さく「空き状況を見る →」
AV_T = {'ja': '空き状況を見る　→', 'en': 'Check availability  →', 'zh-cn': '查看空位　→', 'zh-tw': '查看空位　→', 'ko': '예약 가능 여부 보기  →'}
LPR_T = {'ja': ('{dur}　¥{p}（大人1名・税込）', '{dur}　¥{p}〜（大人1名あたり・税込）'), 'en': ('{dur} · ¥{p} per adult, tax incl.', '{dur} · from ¥{p} per adult, tax incl.'),
         'zh-cn': ('{dur}　¥{p}（成人1位・含税）', '{dur}　¥{p}起（成人每位・含税）'), 'zh-tw': ('{dur}　¥{p}（成人1位・含稅）', '{dur}　¥{p}起（成人每位・含稅）'), 'ko': ('{dur} · ¥{p} (성인 1명・세금 포함)', '{dur} · ¥{p}부터 (성인 1인당・세금 포함)')}
# 2026-12-13 施設長の指示: 各体験のページにも、質問・問い合わせができるボタンを置く
# 2026-12-13 施設長の指示:「業務的すぎる」→ 菱の区切りと、電話・手紙の細い線画を左右に並べる形(見本A)。料亭もそろえる
QR_L = {'ja': ('お電話で', 'フォームで'), 'en': ('Call', 'Enquiry form'), 'zh-cn': ('电话', '表单'), 'zh-tw': ('電話', '表單'), 'ko': ('전화', '문의 양식')}
QR_PH = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.5 3.5h3l1.5 4-2 1.5a11 11 0 0 0 6 6l1.5-2 4 1.5v3a2 2 0 0 1-2 2A16 16 0 0 1 4.5 5.5a2 2 0 0 1 2-2z"/></svg>'
QR_ML = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5.5" width="17" height="13" rx="0.5"/><path d="M4 6.5l8 6 8-6"/></svg>'
def qa_row(k, form_href, T):
    a, b = QR_L[k]
    tel = '0967-24-5090' if k == 'ja' else '+81-967-24-5090'
    return (f'<div class="qr"><a href="tel:+81967245090" aria-label="{E(T[k]["tel"])}">{QR_PH}<span>{E(a)}</span></a><span class="sep" aria-hidden="true"></span>'
            f'<a href="{form_href}" aria-label="{E(T[k]["form"])}">{QR_ML}<span>{E(b)}</span></a></div><small>TEL {tel}</small>')
QA_T = {
 'ja':    dict(h='ご質問・お問い合わせ', p='<span class="nw">ご不明な点やご相談は、</span><span class="nw">どうぞお気軽にお尋ねください。</span>', tel='お電話で問い合わせる', form='フォームで問い合わせる', hint='ご希望の日にち・人数・ご質問をお書きください。'),
 'en':    dict(h='Questions', p='If you have any questions, please feel free to ask us.', tel='Call us', form='Send an enquiry', hint='Please tell us your preferred date, the number of people and any questions.'),
 'zh-cn': dict(h='咨询', p='<span class="nw">如有疑问或需要咨询，</span><span class="nw">欢迎随时联系我们。</span>', tel='电话咨询', form='通过表单咨询', hint='请填写希望的日期、人数及您的问题。'),
 'zh-tw': dict(h='洽詢', p='<span class="nw">如有疑問或需要洽詢，</span><span class="nw">歡迎隨時與我們聯繫。</span>', tel='電話洽詢', form='透過表單洽詢', hint='請填寫希望的日期、人數及您的問題。'),
 'ko':    dict(h='문의', p='궁금하신 점이나 상담하실 내용이 있으시면 편하게 문의해 주세요.', tel='전화로 문의하기', form='문의 양식으로 문의하기', hint='희망하시는 날짜, 인원, 궁금하신 점을 적어 주세요.'),
}
# 2026-12-13 施設長の指示: お食事だけ食べたい方が、料亭のページからすぐに問い合わせ・予約できるようにする
MEAL_T = {
 'ja':    dict(h='お食事のみのご予約', p='<span class="nw">ご宿泊でないお客様も、</span><span class="nw">お食事だけご予約いただけます。</span><br><span class="nw">ご希望の日にち・人数・コースを</span><span class="nw">お知らせください。</span>', tel='お電話で予約する', form='フォームで問い合わせる', hint='ご希望の日にち・時間（夕食／朝食）・人数・コースをお書きください。'),
 'en':    dict(h='Dining without staying', p='You are welcome to book a meal without staying with us.<br>Please tell us the date, the number of guests and the course you would like.', tel='Call to book', form='Send an enquiry', hint='Please tell us the date, dinner or breakfast, the number of guests and the course you would like.'),
 'zh-cn': dict(h='仅用餐预约', p='<span class="nw">非住宿客人，</span><span class="nw">也可以只预约用餐。</span><br><span class="nw">请告知希望的日期、</span><span class="nw">人数和套餐。</span>', tel='电话预约', form='通过表单咨询', hint='请填写希望的日期、时间（晚餐／早餐）、人数和套餐。'),
 'zh-tw': dict(h='僅用餐預約', p='<span class="nw">非住宿客人，</span><span class="nw">也可以只預約用餐。</span><br><span class="nw">請告知希望的日期、</span><span class="nw">人數和套餐。</span>', tel='電話預約', form='透過表單洽詢', hint='請填寫希望的日期、時間（晚餐／早餐）、人數和套餐。'),
 'ko':    dict(h='식사만 예약', p='숙박하지 않으시는 분도 식사만 예약하실 수 있습니다.<br>희망하시는 날짜, 인원, 코스를 알려 주세요.', tel='전화로 예약하기', form='문의 양식으로 문의하기', hint='희망하시는 날짜, 시간(저녁／아침), 인원, 코스를 적어 주세요.'),
}
SHOKU_CSS = """<style>
.book .mh{display:block;margin:0 0 16px;font-weight:400;font-size:16px;letter-spacing:.3em;color:var(--kin)}
.book .st2{margin:0 auto;max-width:420px}
.book .st2 p{margin:0 0 12px;font-size:13.5px}
.book .lk{display:inline-block;padding:8px 2px 10px;font-size:14px;letter-spacing:.24em;color:var(--kami);background:linear-gradient(#c2a165,#c2a165) 50% 100%/100% 1px no-repeat}
.course{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:clamp(20px,4vw,44px);align-items:center;margin-bottom:46px}
.course figure{margin:0;aspect-ratio:3/2;overflow:hidden;background:#05070c}.course figure.tall{aspect-ratio:4/5}.course figure.tall img{object-position:50% 30%}
.course img{width:100%;height:100%;object-fit:cover;display:block;filter:saturate(.92) brightness(.92)}
.course h3{margin:0 0 6px;font-weight:300;font-size:22px;letter-spacing:.16em}
.course .yen{margin:0 0 14px;font-size:22px;letter-spacing:.06em}
.course .yen small{margin-left:10px;font-size:12px;color:var(--kami2)}
.course p{margin:0 0 10px;font-size:14px;line-height:2;color:#d6cdbb}
.course .cl{padding-top:10px;border-top:1px solid var(--line);font-size:13px;color:#cfc6b4}
@media (max-width:600px){.course{grid-template-columns:minmax(0,1fr)}}
</style>
"""

if __name__ == '__main__':
    args = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith('--') and sys.argv[i - 1] != '--out']
    for lang in (args or ['ja']):
        build(lang)
        if '--repo' in sys.argv:   # 2026-12-18 施設長の指示: 心武道 滝行のページ(/<lang>/takigyo/)を本番へ。元は sample/takigyo-bu.html
            import takigyo_page
            takigyo_page.build(lang, REPO_ROOT, rurl)
if SAMPLE:   # 2026-12-14 旅のしおりの5言語化: 対訳がまだ無い文字列を書き出す(確認用)
    import json as _json
    _json.dump(SMP.I18.MISSING, open('/tmp/i18n_missing.json', 'w'), ensure_ascii=False, indent=0)
