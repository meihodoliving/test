# -*- coding: utf-8 -*-
"""2026-12-13 施設長の指示: 「魅力が伝わり、予約につながる」ための改善のサンプル(確認用)。
gen.py に --sample を付けたときだけ使う。本番のページは変わらない。日本語のみ。"""
import html
import sim_i18n as I18
E = html.escape

# 体験ごとの「情景」: 手順の前に、何をするのかが目に浮かぶ一文(事実のみ)
SCENE = {
 'samurai': ['武道着に着替え、', '居合道、茶の湯、弓道を順に体験し、', '最後に大太鼓を打ち鳴らします。'],
 'kyudo':   ['弓道着に着替え、', '的まで28メートルの弓道場に立ちます。', '射法八節を一つずつ学び、', '最後はご自身の手で矢を放ちます。'],
 'iaido':   ['武道着に着替え、', '刀の扱いと礼法を学びます。', 'いくつかの型を稽古し、', '最後はご自身で演武をします。'],
 'kendo':   ['武道着に着替え、', '武道場で基本の刀法と刀礼を学びます。', '最後は防具をつけて、実践します。'],
 'karate':  ['空手着に着替え、', '武道場で礼法と体の使い方、突きを学び、', '最後に護身術を体験します。'],
 'bonseki': ['黒い盆の上に、', '白砂と小石で山水の景色を描きます。', '講師の手本を見てから、', 'ご自身の景色を作ります。'],
 'chado':   ['茶室「青蓮舎」で、', 'まず一服のお茶をいただきます。', 'そのあと、お茶の点て方と礼法を学びます。'],
 'kado':    ['茶室「青蓮舎」で、', '講師が花を生ける様子を見たあと、', 'ご自身で花を生けます。', '最後に、みんなで鑑賞します。'],
 'taiko':   ['太鼓の基本の打ち方を学び、', '最後に、世界最大級の大太鼓を', 'ご自身で打ち鳴らします。'],
 'takigyo': ['滝行の服に着替え、', '敷地の中のお滝場へ向かいます。', '講師の手本のあと、', 'ご自身で滝に入り、心を整えます。'],
}
# 体験を行う場所(「鳴鳳堂について」の施設と同じ写真・説明を使う)
PLACE = {'kyudo': ['kyudojo'], 'iaido': ['budojo'], 'kendo': ['budojo'], 'karate': ['budojo'], 'bonseki': ['daikodo'],
         'chado': ['seirensya'], 'kado': ['seirensya'], 'taiko': ['odaiko'], 'takigyo': ['taki'], 'samurai': ['budojo', 'seirensya', 'kyudojo', 'odaiko']}
# 追加の写真(サンプルでは今ある写真から。施設長の写真が届いたら差し替える)
MORE = {'kyudo': ['12.webp'], 'iaido': ['iaido.webp', '10.webp'], 'kendo': ['yoroi.webp'], 'kado': ['20.webp'], 'chado': ['15.webp'], 'bonseki': ['13.webp'], 'taiko': ['08.webp']}
LANG_NOTE = '体験は日本語・英語・中国語で対応できます。'

TAG = '<div class="smp-tag" aria-hidden="true">サンプル（確認用）</div>'
CSS = """<style id="smp">
/* 2026-12-14 施設長: パソコンでは上のメニューとロゴを大きく */
@media (min-width:1200px){.gn .lg img{height:68px!important}.gn>a:not(.lg){font-size:18px!important}.gn .gl a{font-size:15.5px!important}.gn button.rsv{font-size:17px!important;padding:10px 24px!important}}
.smp-tag{position:fixed;left:50%;top:calc(env(safe-area-inset-top) + 64px);transform:translateX(-50%);z-index:60;padding:5px 12px;font:400 11px/1 "Noto Serif JP",serif;letter-spacing:.2em;color:#0b0e17;background:rgba(194,161,101,.92);pointer-events:none;white-space:nowrap}
.scene{margin:34px auto 34px;max-width:30em;text-align:center;font-size:16px;line-height:2.3;letter-spacing:.1em;color:var(--kami)}
.scene .nw{display:inline-block}
.xph{display:grid;grid-template-columns:repeat(2,1fr);gap:12px;margin:12px 0 0}.xph.one{grid-template-columns:1fr}
.xph img{display:block;width:100%;aspect-ratio:3/2;object-fit:cover;filter:saturate(.92) brightness(.9)}
.place{display:grid;gap:14px;margin:0}
.place figure{position:relative;margin:0;aspect-ratio:16/9;overflow:hidden;background:#05070c}
.place img{display:block;width:100%;height:100%;object-fit:cover;filter:saturate(.92) brightness(.82)}
.place figcaption{position:absolute;left:0;right:0;bottom:0;padding:44px 18px 14px;background:linear-gradient(rgba(5,7,12,0),rgba(5,7,12,.85));text-align:left}
.place figcaption b{display:block;font-weight:300;font-size:18px;letter-spacing:.2em;color:var(--kami)}
.place figcaption span{display:block;margin-top:6px;font-size:12.5px;line-height:1.8;letter-spacing:.04em;color:#cfc6b4}
.place.multi{grid-template-columns:repeat(2,1fr)}.place.multi figure{aspect-ratio:4/3}.place.multi figcaption span{display:none}.place.multi figcaption b{font-size:14.5px}
.sensei{display:flex;gap:18px;align-items:center;padding:20px 4px;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.sensei .ph{flex:none;width:84px;height:84px;border-radius:50%;border:1px dashed rgba(194,161,101,.5);display:flex;align-items:center;justify-content:center;font-size:10.5px;letter-spacing:.1em;color:rgba(194,161,101,.8)}
.sensei b{display:block;font-weight:300;font-size:16px;letter-spacing:.16em}.sensei span{display:block;margin-top:6px;font-size:13px;line-height:1.9;color:#cfc6b4}
.todo{outline:1px dashed rgba(194,161,101,.45);outline-offset:6px}
.also{margin:clamp(44px,8vh,70px) 0 0;text-align:center}
.also p{margin:0 0 18px;font-size:13.5px;line-height:2.1;letter-spacing:.1em;color:#cfc6b4}
.also .row{display:flex;flex-wrap:wrap;justify-content:center;gap:8px 30px}
.also a{display:inline-block;padding:8px 2px 10px;font-size:14px;letter-spacing:.22em;color:var(--kami);background:linear-gradient(#c2a165,#c2a165) 50% 100%/100% 1px no-repeat}
.day{list-style:none;margin:0;padding:0}
.day li{display:grid;grid-template-columns:64px minmax(0,1fr);gap:0 16px;padding:0 0 46px;position:relative}
.day li::before{content:"";position:absolute;left:31px;top:34px;bottom:6px;width:1px;background:linear-gradient(rgba(194,161,101,.5),rgba(194,161,101,.08))}
.day li:last-child::before{display:none}
.day time{font:400 17px/1.5 "Cormorant Garamond","Noto Serif JP",serif;letter-spacing:.08em;color:var(--kin);text-align:center}
.day h3{margin:0 0 8px;font-weight:300;font-size:19px;letter-spacing:.2em}
.day p{margin:0 0 14px;font-size:14px;line-height:2;letter-spacing:.05em;color:#d6cdbb}
.day figure{margin:0 0 12px;aspect-ratio:3/2;overflow:hidden;background:#05070c}
.day img{display:block;width:100%;height:100%;object-fit:cover;filter:saturate(.92) brightness(.9)}
.day a.lk2{display:inline-block;padding:4px 2px 8px;font-size:13px;letter-spacing:.2em;color:var(--kami);background:linear-gradient(#c2a165,#c2a165) 50% 100%/100% 1px no-repeat}
.dayh{margin:clamp(40px,7vh,64px) 0 26px;text-align:center;font-weight:300;font-size:14px;letter-spacing:.4em;color:var(--kin)}
.lpr{white-space:pre-line}
.story p{font-size:14.5px;line-height:2.2;letter-spacing:.06em;color:#d6cdbb;margin:0 0 14px}
@media (min-width:1025px){.scene{font-size:19px}.day li{grid-template-columns:110px minmax(0,1fr);gap:0 30px}.day li::before{left:54px}.day time{font-size:22px}.day h3{font-size:24px}.day p{font-size:17px}.day figure{max-width:640px}.place.multi{grid-template-columns:repeat(4,1fr)}.place:not(.multi){max-width:760px;margin:0 auto}.sensei{max-width:760px;margin:0 auto}}
</style>""" + TAG

# 予約・電話・フォームのタップを記録する(見た目は変わらない)
# 2026-12-13 施設長: 予定の組み立てから棟の詳細を見たら、元の予定に戻れる動線(サンプル)
# 2026-12-14 施設長: 体験の詳細からも戻れるように。ボタン名は「旅のしおりに戻る」
# 2026-12-14 施設長: 「鳴鳳堂での一日」とプランのページから、宿・料亭・周辺情報などへ移ったら、元のページへ戻れるボタンを出す
#   旅のしおり(予定の組み立て)からの「詳細を見る」は、これまでどおり「旅のしおりに戻る」(こちらが優先)
#   ページの移り先の名前(「阿蘇を巡る」など)は、元のページがそのページの言語で書いておく
BACK = ("""<script>(function(){try{var N=function(x){return String(x).replace(/\\.html$/,'').replace(/\\/index$/,'').replace(/\\/$/,'')},P=N(location.pathname),SS=sessionStorage,mk=function(h,t){var b=document.createElement('a');b.href=h;b.className='simback';b.innerHTML='<span>‹</span>'+t;document.body.appendChild(b);return b};
var sb=SS.getItem('mh-sim-back');if(sb&&!/\\/ichinichi$/.test(P)){if(N(sb)===P){mk('ichinichi.html#sim','旅のしおりに戻る');return}SS.removeItem('mh-sim-back')}
var g=JSON.parse(SS.getItem('mh-pg-back')||'null');if(!g)return;if(Date.now()-g.at>36e5){SS.removeItem('mh-pg-back');return}
if(N(g.p)===P){SS.removeItem('mh-pg-back');if(g.y&&!location.hash)setTimeout(function(){scrollTo(0,g.y)},80);return}if(!g.d||N(g.d)!==P){SS.removeItem('mh-pg-back');return}
var b=mk(g.u,g.t);b.addEventListener('click',function(){try{SS.setItem('mh-pg-y',String(g.y||0))}catch(e){}})}catch(e){}})()</script>"""
        """<style>.simback{position:fixed;z-index:45;left:50%;bottom:calc(16px + env(safe-area-inset-bottom));transform:translateX(-50%);display:flex;align-items:center;gap:10px;max-width:calc(100% - 170px);min-height:48px;padding:0 20px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:13px;letter-spacing:.12em;color:#ece4d3;background:rgba(11,14,23,.92);border:1px solid rgba(194,161,101,.55);box-shadow:0 6px 20px rgba(0,0,0,.35);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}.simback span{color:#c2a165;font-size:18px}.simback:hover{border-color:#c2a165}@media (min-width:1025px){.simback{max-width:none}}</style>""")
# 元のページ(鳴鳳堂での一日・プランのページ)に置く: ほかのページへ移るときに、戻り先と名前を残す
def BACK_FROM(label):
    return ("<script>(function(){var T=" + repr("「" + label + "」に戻る").replace("'", '"') + ";"
            "document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a||a.hasAttribute('data-leave')||a.target==='_blank'||a.closest('header,nav,footer,.gn,.hmd,.sf,.simback'))return;"
            "var h=a.getAttribute('href');if(!h||h.charAt(0)==='#'||/^(tel|mailto|https?):/.test(h)||/(ichinichi|plan-[a-z]+)(\\.html|\\/[a-z]*\\/?)?([?#]|$)/.test(h))return;"
            "try{sessionStorage.setItem('mh-pg-back',JSON.stringify({p:location.pathname,d:a.pathname,u:location.pathname+location.search,y:Math.round(scrollY),t:T,at:Date.now()}))}catch(x){}},true)})()</script>")

TRACK = """<script>document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.getAttribute('href')||'',t='';
if(/asoview\\.com/.test(h))t='book_experience';else if(/hpdsp\\.net/.test(h))t='book_stay';else if(/^tel:/.test(h))t='tap_tel';else if(/^mailto:/.test(h))t='tap_mail';else if(/contact/.test(h))t='open_contact';else if(/plans/.test(h))t='open_plans';
if(t&&typeof gtag==='function')gtag('event',t,{page_path:location.pathname,link_text:(a.textContent||'').trim().slice(0,40)})},true);</script>"""

def scene(s, cjk=True):
    return '<p class="scene f">' + ''.join(f'<span class="nw">{E(x)}</span>' for x in SCENE[s]) + '</p>'

def more(s, P, alt):
    m = MORE.get(s)
    if not m: return ''
    return f'<div class="xph f{" one" if len(m) == 1 else ""}">' + ''.join(f'<img src="{P}images/experience/{x}" alt="{E(alt)}" loading="lazy">' for x in m) + '</div>'

def place(s, P, items, newimg):
    ks = PLACE.get(s, [])
    by = {k: (n, d) for k, _, n, d in items}
    figs = ''.join(f'<figure><img src="{P}images/top/{newimg.get(k, k)}.webp" alt="{E(by[k][0])}" loading="lazy"><figcaption><b>{E(by[k][0])}</b><span>{E(by[k][1])}</span></figcaption></figure>' for k in ks if k in by)
    return f'<h2 class="h f">体験の場所</h2><div class="place f{" multi" if len(ks) > 1 else ""}">{figs}</div>' if figs else ''

def sensei():
    return ('<h2 class="h f">指導者</h2><div class="sensei f todo"><div class="ph">お写真</div><div><b>指導者のお名前</b>'
            '<span>流派・段位・ご経歴などのご紹介を、確認のうえここに掲載します。</span></div></div>')

def also_exp():
    return ('<section class="also f"><p><span class="nw">敷地の中の一棟貸しの宿に泊まって、</span><span class="nw">体験や料亭のお食事とあわせてお過ごしいただけます。</span></p>'
            '<div class="row"><a href="ichinichi.html">鳴鳳堂での一日</a><a href="yado.html">お宿を見る</a><a href="shoku.html">料亭を見る</a></div></section>')

def also_room():
    return ('<h2 class="h f">ご滞在中に</h2><section class="also f" style="margin-top:0"><p><span class="nw">同じ敷地の中で、</span><span class="nw">弓道・茶道・和太鼓などの体験と、</span><span class="nw">料亭のお食事をご利用いただけます。</span><br><span class="nw">体験とお食事は、事前のご予約が必要です。</span></p>'
            '<div class="row"><a href="ichinichi.html">鳴鳳堂での一日</a><a href="michi.html">体験を見る</a><a href="shoku.html">料亭を見る</a></div></section>')

# 2026-12-13 施設長の指示: 鳴鳳堂での一日を「ゆっくり阿蘇を満喫」「少し体験」「じっくり体験」のパターンに分ける
# 2026-12-13 施設長の指示: 名前を「阿蘇を巡る」「道に触れる」「道に浸る」に(より重みのある言葉に)
DAYS = [
 # 2026-12-13 施設長の指示: 阿蘇を巡るは、チェックイン前に阿蘇神社→チェックイン→草千里で夕日→夕食、翌朝は大観峰で朝日→朝食→チェックアウト→帰りに押戸石の丘
 ('yukkuri', '阿蘇を巡る', ['阿蘇の景色をめぐる一泊二日。', '神社に参り、草原で夕日を、外輪山で朝日を。'], [
  [('13:30', '阿蘇神社に参拝', 'チェックインの前に、阿蘇神社へ（鳴鳳堂から車で約20分）。門前町の散策もできます。', None, 'around.html', '周辺情報を見る'),
   ('15:00', 'チェックイン', 'フロントで受付をして、一棟貸しの宿泊棟へ。お部屋の鍵は暗証番号式です。', 'images/yado/seiseisya-0.webp', 'yado.html', 'お宿を見る'),
   ('16:30', '草千里で夕日を眺める', '草千里ヶ浜へ（車で約25分）。広い草原で、夕日の時間を過ごします。夕日の時刻は季節で変わります（冬は17時台、夏は19時台）。', None, 'around.html', '周辺情報を見る'),
   ('18:30', '夕食', '料亭 鳴鳳堂で、四季の食材を生かした割烹料理を。目の前で職人が握る鮨のコースもお選びいただけます。', 'images/restaurant/kaiseki.jpg', 'shoku.html', '料亭を見る')],
  [('6:00', '大観峰で朝日を見る', '早起きして、大観峰へ（車で約30分）。外輪山の展望所から、阿蘇五岳とカルデラに朝日がさすのを見ます。日の出の時刻は季節で変わります（冬は7時台、夏は5時台）。', None, 'around.html', '周辺情報を見る'),
   ('8:00', '朝食', '鳴鳳堂に戻り、料亭で和朝食を。', 'images/restaurant/breakfast.webp', None, None),
   ('11:00', 'チェックアウト', 'フロントで鍵をお返しします。', None, None, None),
   ('12:00', '押戸石の丘へ', 'お帰りの道で、押戸石の丘へ（車で約40分）。草原の丘に大きな石が並び、阿蘇の山々を見渡せます。', None, 'around.html', '周辺情報を見る')]]),
 # 2026-12-13 施設長の指示: 道に触れるは、チェックイン→スタッフの案内で大太鼓を見学→お部屋→夕食、翌朝は朝食→体験をひとつ(弓道をメインに)→チェックアウト
 ('sukoshi', '道に触れる', ['宿とお食事に、体験をひとつ。', '大太鼓を見て、翌朝は弓道を。'], [
  [('15:00', 'チェックイン', 'フロントで受付をして、一棟貸しの宿泊棟へ。お部屋の鍵は暗証番号式です。', 'images/zz/shikichi2.webp', None, None),
   ('15:30', '大太鼓を見る', 'スタッフの案内で、世界最大級の大太鼓を見学します（見学のみ）。', 'images/experience/odaiko.webp', 'about.html', '鳴鳳堂について'),
   ('16:30', 'お部屋で過ごす', 'お泊まりの棟で、夕食までの時間をゆっくりと。お風呂は、阿蘇の水を沸かしたお湯です（温泉ではありません）。', 'images/yado/korokan-0.webp', 'yado.html', 'お宿を見る'),
   ('18:30', '夕食', '料亭 鳴鳳堂で、四季の食材を生かした割烹料理を。目の前で職人が握る鮨のコースもお選びいただけます。', 'images/restaurant/kaiseki.jpg', 'shoku.html', '料亭を見る')],
  [('8:00', '朝食', '料亭で、和朝食をご用意します。', 'images/restaurant/breakfast.webp', None, None),
   ('9:30', '弓道', '弓道着に着替え、的まで28メートルの弓道場へ。指導者のもとで、ご自身の手で矢を放ちます（60分）。茶道など、ほかの体験に替えることもできます。', 'images/experience/kyudo-shido.webp', 'taiken-kyudo.html', '弓道の体験を見る'),
   ('11:00', 'チェックアウト', 'フロントで鍵をお返しします。事前にご連絡いただければ、JR市ノ川駅・阿蘇駅まで無料でお送りします。', None, 'access.html', 'アクセスを見る')]]),
 # 2026-12-13 施設長の指示: 道に浸るは2パターン。(1)13時半から侍体験(予約枠に合わせる、2026-12-14)→チェックイン→夕食、翌朝7時滝行→朝食→お好きな体験→チェックアウト (2)チェックイン→大太鼓の紹介→お好きな体験→夕食、翌朝7時滝行→朝食→侍体験→チェックアウト
 ('jikkuri', '道に浸る', ['到着した日から体験を重ねて。', '武道も、茶も、太鼓も、滝行も。'], {'patterns': [
  ('侍体験から始める', [
  [('13:00', 'ご到着', 'フロントで体験の受付をします。', 'images/zz/shikichi2.webp', None, None),
   ('13:30', '侍体験', '武道着に着替え、居合道・茶の湯・弓道・大太鼓を順に体験します（約3時間）。', 'images/experience/samurai2.webp', 'taiken-samurai.html', '侍体験を見る'),
   ('16:30', 'チェックイン', '一棟貸しの宿泊棟へ。お風呂は、阿蘇の水を沸かしたお湯です（温泉ではありません）。', 'images/yado/korokan-0.webp', 'yado.html', 'お宿を見る'),
   ('18:30', '夕食', '料亭 鳴鳳堂で、阿蘇と熊本の食材を使った夕食を。目の前で職人が握る鮨割烹コースもお選びいただけます。', 'images/restaurant/kaiseki.jpg', 'shoku.html', '料亭を見る')],
  [('6:30', '滝行', '毎週金曜日の朝6時半からの滝行です。参加は自由で、ご参加の場合は前日までにお知らせください。滝行の服に着替えてお滝場へ。講師の手本のあと、ご自身で滝に入り、呼吸と心を整えます（60分）。ご宿泊のお客様は、無料でご参加いただけます。金曜日以外の日は、時間をご相談ください。', 'images/experience/takigyo.webp', 'taiken-takigyo.html', '滝行の体験を見る'),
   ('8:00', '朝食', '料亭で、和朝食をご用意します。', 'images/restaurant/breakfast.webp', None, None),
   ('9:30', 'お好きな体験', '10種類の体験から、お好きなものをひとつお選びください。たとえば、黒い盆の上に白い砂と石で景色を描く盆石（60分）など。', 'images/experience/bonseki.webp', 'michi.html', '体験の一覧を見る'),
   ('11:00', 'チェックアウト', 'フロントで鍵をお返しします。事前にご連絡いただければ、JR市ノ川駅・阿蘇駅まで無料でお送りします。', None, 'access.html', 'アクセスを見る')]]),
  ('侍体験を二日目にする', [
  [('15:00', 'チェックイン', 'フロントで受付をして、一棟貸しの宿泊棟へ。', 'images/zz/shikichi2.webp', None, None),
   ('15:30', '大太鼓の紹介', 'スタッフの案内で、世界最大級の大太鼓をご紹介します。', 'images/experience/odaiko.webp', 'about.html', '鳴鳳堂について'),
   ('16:30', 'お好きな体験', '10種類の体験から、お好きなものをひとつお選びください。たとえば、黒い盆の上に白い砂と石で景色を描く盆石（60分）など。', 'images/experience/bonseki.webp', 'michi.html', '体験の一覧を見る'),
   ('18:30', '夕食', '料亭 鳴鳳堂で、阿蘇と熊本の食材を使った夕食を。目の前で職人が握る鮨割烹コースもお選びいただけます。', 'images/restaurant/kaiseki.jpg', 'shoku.html', '料亭を見る')],
  [('6:30', '滝行', '毎週金曜日の朝6時半からの滝行です。参加は自由で、ご参加の場合は前日までにお知らせください。滝行の服に着替えてお滝場へ。講師の手本のあと、ご自身で滝に入り、呼吸と心を整えます（60分）。ご宿泊のお客様は、無料でご参加いただけます。金曜日以外の日は、時間をご相談ください。', 'images/experience/takigyo.webp', 'taiken-takigyo.html', '滝行の体験を見る'),
   ('8:00', '朝食', '料亭で、和朝食をご用意します。', 'images/restaurant/breakfast.webp', None, None),
   ('9:30', '侍体験', '武道着に着替え、居合道・茶の湯・弓道・大太鼓を順に体験します（約3時間）。', 'images/experience/samurai2.webp', 'taiken-samurai.html', '侍体験を見る'),
   ('12:30', 'ご出発', 'チェックアウトは、侍体験の前に済ませていただくか、次のご予約の状況によりレイトチェックアウトでご案内します。', None, 'access.html', 'アクセスを見る')]])]}),
]
DAY = [x for _, _, _, ds in DAYS[1:2] for d in (ds if isinstance(ds, list) else ds['patterns'][0][1]) for x in d]

# 2026-12-14 施設長の指示: 各プランのページ。旅のしおりの形で見せ、「このプランで日にちを選ぶ」で旅の始まりへ(体験は途中で変えられる)
# 旅の始まりに入れる内容: 体験名・日(0=1日目)・時刻(分)、気になる場所、お食事のプラン(2=朝夕2食付き)
PLANP = {'yukkuri': {'t': '阿蘇を巡る', 'x': [], 's': ['阿蘇神社', '草千里ヶ浜', '大観峰', '押戸石の丘'], 'plan': 2},
         'sukoshi': {'t': '道に触れる', 'x': [['kyudo', 1, 570]], 's': [], 'plan': 2},
         'jikkuri-0': {'t': '道に浸る（侍体験から始める）', 'x': [['samurai', 0, 810], ['takigyo', 1, 390]], 's': [], 'plan': 2, 'free': 1, 'opt': 1, 'ci': 16.5},
         'jikkuri-1': {'t': '道に浸る（侍体験を二日目にする）', 'x': [['takigyo', 1, 390], ['samurai', 1, 570]], 's': [], 'plan': 2, 'free': 1, 'opt': 1}}

def plan_page(P, k, exps=None, lang='ja'):
    import content_ja as _cj
    PRICE = {o['s']: o['price'][0][1] for o in _cj.EXP}; NAME = {o['s']: o['n'] for o in _cj.EXP}
    n, lead, ds = next((n, lead, ds) for kk, n, lead, ds in DAYS if kk == k)
    BAND = {'yukkuri': ('ASO', 'images/guest/btn-aso.webp', '50% 50%'), 'sukoshi': ('KYUDO', 'images/experience/kyudo.webp', '50% 40%'), 'jikkuri': ('TAKIGYO', 'images/experience/takigyo.webp', '62% 55%')}
    def ol(items):
        return '<ol class="day">' + ''.join(f'<li><time>{t}</time><div><h3>{E(h)}</h3>' + (f'<figure><img src="{P}{img}" alt="{E(h)}" loading="lazy"></figure>' if img else '') + f'<p>{E(p)}</p>' + (f'<a class="lk2" href="{href}">{E(lb)}</a>' if href else '') + '</div></li>' for t, h, p, img, href, lb in items) + '</ol>'
    # 2026-12-14 施設長の了承(点検の4・6): ボタンは上にも置く。体験の料金(サイトに載せている大人1名の料金)を添える。宿泊は日にちと棟で変わるので旅のしおりで出す
    def fee(key):
        xs = PLANP[key]['x']
        if not xs:
            return 'このプランに、体験の料金はかかりません。宿泊の料金は、日にちと棟を選ぶと表示します。'
        t = '・'.join(NAME[n] + ('（ご宿泊の方は金曜日の朝6時半の回が無料）' if n == 'takigyo' else f' ¥{PRICE[n]:,}') for n, _, _ in xs)
        return f'体験の料金（大人1名・税込）：{t}。宿泊の料金は、日にちと棟を選ぶと表示します。'
    def cta(key, top=False):
        if top:
            return (f'<div class="pcta pct1"><a class="go" href="ichinichi.html?plan={key}#sim">このプランで日にちを選ぶ</a>'
                    f'<p>{fee(key)}</p></div>')
        return (f'<div class="pcta"><a class="go" href="ichinichi.html?plan={key}#sim">このプランで日にちを選ぶ</a>'
                '<p>カレンダーで日にちを選ぶと、このプランの体験が入った旅のしおりができます。体験や時刻、日数は、そのあとで自由に変えられます。</p></div>')
    def two(d1, d2, key):
        return cta(key, True) + f'<h2 class="dayh">一日目</h2>{ol(d1)}<h2 class="dayh">二日目</h2>{ol(d2)}' + cta(key)
    if isinstance(ds, list):
        body = two(ds[0], ds[1], k)
    else:
        ps = ds['patterns']
        sw = ''.join(f'<button type="button" class="ptb" data-pt="{k}-{i}" aria-pressed="{str(i == 0).lower()}">{E(l)}</button>' for i, (l, _) in enumerate(ps))
        body = f'<div class="pts" role="group" aria-label="パターン">{sw}</div>' + ''.join(f'<div class="ptp" id="pt-{k}-{i}"' + ('' if i == 0 else ' hidden') + f'>{two(d[0], d[1], k + "-" + str(i))}</div>' for i, (_, d) in enumerate(ps))
    css = ('<style>.phb{position:relative;min-height:clamp(260px,42vw,420px);display:flex;flex-direction:column;justify-content:flex-end;padding:0 22px clamp(28px,5vh,48px);text-align:center;overflow:hidden}'
           '.phb::before{content:"";position:absolute;inset:0;background:var(--bg) var(--bp)/cover no-repeat;filter:brightness(.72) saturate(.92)}.phb::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,14,23,.25),rgba(11,14,23,.55) 60%,#0b0e17)}'
           '.phb>*{position:relative;z-index:1}.phb small{font:500 11px/1 "Cormorant Garamond",serif;letter-spacing:.55em;color:#c2a165}.phb h1{margin:14px 0 0;font-weight:300;font-size:clamp(28px,6vw,44px);letter-spacing:.3em}'
           '.dlead{text-align:center;margin:30px 0 6px;font-size:15px;line-height:2.1;letter-spacing:.08em;color:#ddd4c2}.dnote{margin:14px auto 0;text-align:center;font-size:12px;line-height:1.8;letter-spacing:.06em;color:#8c8473}'
           '.pts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;max-width:560px;margin:26px auto 0}.ptb{font:inherit;font-size:13.5px;letter-spacing:.1em;color:var(--kami2);background:none;border:1px solid rgba(194,161,101,.3);min-height:48px;padding:6px 8px;cursor:pointer;touch-action:manipulation}.ptb[aria-pressed=true]{color:#14120d;background:#c2a165;border-color:#c2a165}'
           '.day li{opacity:1;transform:none}.pcta{margin:clamp(36px,6vh,56px) auto 0;text-align:center;max-width:560px}.pcta .go{font-size:17px}.pcta.pct1{margin-top:26px}.pcta.pct1 p{font-size:12.5px;line-height:1.9}.pcta p{margin:16px 0 0;font-size:13px;line-height:2;color:var(--kami2)}'
           '.pback{text-align:center;margin:clamp(40px,7vh,64px) 0 0}@media (min-width:1025px){.dlead{font-size:18px}}</style>')
    js = ('<script>document.querySelectorAll(".ptb").forEach(x=>x.addEventListener("click",()=>{const [k,i]=x.dataset.pt.split("-");document.querySelectorAll(\'[data-pt^="\'+k+\'-"]\').forEach(y=>{const on=y===x;y.setAttribute("aria-pressed",on);document.getElementById("pt-"+y.dataset.pt).hidden=!on})}))</script>')
    b = BAND[k]
    html_ = (f'{css}<section class="phb" style="--bg:url({P}{b[1]});--bp:{b[2]}"><small>{b[0]}</small><h1>{E(n)}</h1></section><main class="wrap">'
            '<p class="dlead">' + ''.join(f'<span class="nw">{E(x)}</span>' for x in lead) + '</p>'
            '<p class="dnote"><span class="nw">※ 滞在の一例です。</span><span class="nw">体験や時刻は、ご希望に合わせて変えられます。</span></p>'
            + body + '<p class="pback"><a class="back" href="ichinichi.html#plans">← ほかの過ごし方を見る</a></p></main>' + js)
    return I18.tr(html_ + BACK_FROM(n), lang, 'plan')

def day_page(P, exps=None, lang='ja', rooms_l=None, aso='ja'):
    def ol(items):
        return '<ol class="day">' + ''.join(f'<li class="f"><time>{t}</time><div><h3>{E(h)}</h3>' + (f'<figure><img src="{P}{img}" alt="{E(h)}" loading="lazy"></figure>' if img else '') + f'<p>{E(p)}</p>' + (f'<a class="lk2" href="{href}">{E(lb)}</a>' if href else '') + '</div></li>' for t, h, p, img, href, lb in items) + '</ol>'
    def two(d1, d2):
        return f'<h2 class="dayh">一日目</h2>{ol(d1)}<h2 class="dayh">二日目</h2>{ol(d2)}'
    def body(k, ds):
        if isinstance(ds, list):
            return two(*ds)
        ps = ds['patterns']
        sw = ''.join(f'<button type="button" class="ptb" data-pt="{k}-{i}" aria-pressed="{str(i == 0).lower()}">{E(l)}</button>' for i, (l, _) in enumerate(ps))
        return f'<div class="pts" role="group" aria-label="パターン">{sw}</div>' + ''.join(f'<div class="ptp" id="pt-{k}-{i}"' + ('' if i == 0 else ' hidden') + f'>{two(*d)}</div>' for i, (_, d) in enumerate(ps))
    BAND = {'yukkuri': ('ASO', 'images/guest/btn-aso.webp', '50% 50%'), 'sukoshi': ('KYUDO', 'images/experience/kyudo.webp', '50% 40%'), 'jikkuri': ('TAKIGYO', 'images/experience/takigyo.webp', '62% 55%')}
    # 2026-12-14 施設長の指示: 3つの過ごし方は、その場で開くのをやめ、それぞれのページへ移る
    bands = ''.join(f'<div class="dbw"><a class="dband" id="dt-{k}" href="plan-{k}.html" style="--bg:url({P}{BAND[k][1]});--bp:{BAND[k][2]}"><span class="den">{BAND[k][0]}</span><b>{E(n)}</b><span class="dsub">{E(lead[0])}</span><i class="dar go" aria-hidden="true"></i></a></div>' for k, n, lead, ds in DAYS)
    panes_real = '<section class="simsec" id="sim" aria-label="' + I18.t1('旅の始まり', lang) + '">' + (sim_html(exps, P, lang, rooms_l, aso) if exps else '') + '</section>'
    panes = '@@PANES@@'
    tabs = bands
    css = ('<style>.phb{position:relative;min-height:clamp(300px,46vw,480px);display:flex;flex-direction:column;justify-content:flex-end;padding:0 22px clamp(28px,5vh,48px);text-align:center;overflow:hidden}'
           '.phb::before{content:"";position:absolute;inset:0;background:var(--bg) var(--bp)/cover no-repeat;filter:brightness(.72) saturate(.92)}.phb::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,14,23,.25),rgba(11,14,23,.5) 60%,#0b0e17)}'
           '.phb>*{position:relative;z-index:1}.phb small{font:500 11px/1 "Cormorant Garamond",serif;letter-spacing:.55em;color:#c2a165}.phb h1{margin:14px 0 0;font-weight:300;font-size:clamp(28px,6vw,44px);letter-spacing:.3em}'
           '.dnote3{margin:-14px auto clamp(30px,5vh,46px);text-align:center;font-size:12px;line-height:1.8;letter-spacing:.06em;color:#8c8473}'
           '.dtabs{display:flex;flex-direction:column;gap:12px;max-width:880px;margin:6px auto clamp(30px,5vh,46px)}'
           '.dband{position:relative;display:flex;flex-direction:column;justify-content:center;align-items:flex-start;width:100%;min-height:clamp(124px,22vw,176px);padding:18px 70px 18px clamp(22px,4vw,44px);text-align:left;font:inherit;color:#ece4d3;border:1px solid rgba(194,161,101,.28);background:#0b0e17;overflow:hidden;cursor:pointer;touch-action:manipulation;transition:border-color .4s}'
           '.dband::before{content:"";position:absolute;inset:0;background:var(--bg) var(--bp)/cover no-repeat;filter:brightness(.78) saturate(.92);transition:transform 1.4s cubic-bezier(.2,.6,.2,1),filter .6s}'
           '.dband::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(11,14,23,.86),rgba(11,14,23,.42) 55%,rgba(11,14,23,.08))}'
           '.dband>*{position:relative;z-index:1}.dband:hover::before{transform:scale(1.04);filter:brightness(.9) saturate(1)}.dband[aria-expanded=true]{border-color:#c2a165}'
           '.den{font:500 10.5px/1 "Cormorant Garamond",serif;letter-spacing:.55em;color:#c2a165;margin-bottom:12px}'
           '.dband b{font-weight:300;font-size:clamp(20px,4.2vw,28px);letter-spacing:.3em;text-shadow:0 1px 12px rgba(0,0,0,.6)}'
           '.dsub{margin-top:9px;font-size:12.5px;line-height:1.7;letter-spacing:.08em;color:#d9cfbd;text-shadow:0 1px 8px rgba(0,0,0,.7)}'
           '.dar{position:absolute;right:clamp(18px,3vw,34px);top:50%;width:36px;height:36px;margin-top:-18px;border:1px solid rgba(194,161,101,.65);border-radius:50%;transition:transform .4s,background .4s}'
           '.dar::before,.dar::after{content:"";position:absolute;left:50%;top:50%;width:12px;height:1px;margin:0 0 0 -6px;background:#c2a165}.dar::after{transform:rotate(90deg);transition:transform .4s}'
           'a.dband{text-decoration:none}.dar.go::before{width:9px;height:9px;margin:-5px 0 0 -7px;background:none;border-top:1px solid #c2a165;border-right:1px solid #c2a165;transform:rotate(45deg)}.dar.go::after{display:none}a.dband:hover .dar{background:rgba(194,161,101,.15)}'
           '.dband[aria-expanded=true] .dar{background:rgba(194,161,101,.15)}.dband[aria-expanded=true] .dar::after{transform:rotate(0)}'
           '.dband:focus-visible{outline:1px solid var(--kin);outline-offset:4px}.dpane{padding:6px 0 10px}'
           '.dlead{text-align:center;margin:26px 0 6px;font-size:15px;line-height:2.1;letter-spacing:.08em;color:#ddd4c2}.dpane .dayh{margin-top:clamp(30px,5vh,48px)}.dpane .day li{opacity:1;transform:none}'
           '.pts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;max-width:560px;margin:24px auto 0}.ptb{font:inherit;font-size:13.5px;letter-spacing:.1em;color:var(--kami2);background:none;border:1px solid rgba(194,161,101,.3);min-height:48px;padding:6px 8px;cursor:pointer;touch-action:manipulation}.ptb[aria-pressed=true]{color:#14120d;background:#c2a165;border-color:#c2a165}'
           '.dnote{margin:18px auto 0;text-align:center;font-size:12px;line-height:1.8;letter-spacing:.06em;color:#8c8473}'
           '.dhint{text-align:center;margin:0 0 14px;font-size:12.5px;letter-spacing:.2em;color:var(--kami2)}.simsec{margin-top:clamp(50px,9vh,90px);scroll-margin-top:20px}@media (min-width:1025px){.dlead{font-size:18px}.dsub{font-size:14px}}@media (prefers-reduced-motion:reduce){.dband::before{transition:none}}</style>')
    js = ('<script>{const h=location.hash.slice(1);if(["yukkuri","sukoshi","jikkuri"].includes(h))location.replace("plan-"+h+".html");'
          'else if(h==="sim")setTimeout(()=>document.getElementById("sim").scrollIntoView(),60)}</script>')
    html_ = (f'<section class="phb" style="--bg:url({P}images/zz/shikichi2.webp);--bp:50% 55%"><small>A DAY AT MEIHODO</small><h1>鳴鳳堂での一日</h1></section><main class="wrap">'
            '<section class="lead f"><p><span class="nw">一泊二日の過ごし方を、</span><span class="nw">三つの例でご紹介します。</span></p><p><span class="nw">旅のしおりで、</span><span class="nw">ご自身の予定をつくることもできます。</span></p></section>'
            '<i class="sen" aria-hidden="true"></i>'
            f'{css}<p class="dhint f" id="plans">過ごし方の例（押すと、それぞれのページが開きます）</p><div class="dtabs f" aria-label="過ごし方の例">{tabs}</div><p class="dnote3 f">上の過ごし方は一例です。体験は10種類からお選びいただけます。</p>{panes}{js}'
            + '<ul class="notes f"><li>体験は、チェックインの前やチェックアウトの後にもご参加いただけます。チェックアウトの日の体験は、次のご予約の状況により、レイトチェックアウトでご参加いただける場合と、チェックアウトを済ませてからご参加いただく場合があります。</li><li>体験とお食事は、事前のご予約が必要です。お食事は、ご宿泊の3日前までにお知らせください。</li><li>ご予約の状況により、ご希望に添えない場合があります。</li><li>ご宿泊されない方も、体験のみ・お食事のみでご利用いただけます。居合道・茶の湯・弓道・大太鼓を通して体験する「侍体験」（約3時間）もあります。</li></ul>'
            '<section class="book f"><p><span class="nw">お泊まりの棟とお食事を選んで、</span><span class="nw">ご予約いただけます。</span></p>'
            '<a class="bk bka" href="plans.html"><span class="m">宿泊プランを見る</span><span class="s">空き状況を見る　→</span></a>'
            '<div class="qa"><div class="qd" aria-hidden="true"><i></i><b></b><i></i></div><p><span class="nw">体験の組み合わせや日程のご相談は、</span><span class="nw">どうぞお気軽にお尋ねください。</span></p>QAROW</div></section></main>')
    # 2026-12-14 施設長: 「鳴鳳堂での一日」からの戻るボタンは、旅のしおりで予定を組んでいる途中に移ったときだけ(旅のしおりに戻る)
    return I18.tr(html_, lang, 'day').replace('@@PANES@@', panes_real)

# 2026-12-13 施設長の指示:「鳴鳳堂について」の上の文章は、一か所に滞在しながらさまざまな日本文化を体験できる魅力をもっと伝える
ABOUT_LINK = (''
              + '<p style="margin-top:26px"><a class="lk3" href="ichinichi.html">鳴鳳堂での一日を見る</a></p>'
              + '<style>.lk3{display:inline-block;padding:6px 2px 10px;font-size:14px;letter-spacing:.22em;color:var(--kami);background:linear-gradient(#c2a165,#c2a165) 50% 100%/100% 1px no-repeat}</style>')

# 2026-12-13 施設長の指示: トップの「鳴鳳堂」の欄(見出しは「鳴鳳堂」のまま)の文章も、滞在しながら体験できる魅力を伝える
# TOP_ABOUT / ABOUT_LEAD の文章は 2026-12-13 に本番へ反映済み(content_*.py)


# 2026-12-13 施設長の指示: 「鳴鳳堂での一日」に、自分で滞在の予定を組み立てるシミュレーションを加える(まずサンプル)
# 観光の車の時間は周辺情報ページと同じ(ROAD=Googleマップの道のり、無ければ周辺情報の目安)。鳴鳳堂からの往復で計算する。
def sim_html(exps, P='', lang='ja', rooms_l=None, aso='ja'):
    # 2026-12-13 施設長の指示: 「予定を組み立てる」は、かっこよく、予定を立てていてワクワクするページにする(サンプル)。
    # 宿泊の棟は、予約台帳のその日の欄が埋まっていれば満室(選べない)。体験は、その時間帯に台帳に体験が入っていれば種類を問わず「要相談」。
    # 空き状況と宿泊料金は、業務管理に読み取り専用の入口を足してから組み込む(施設長が帰宅後にログイン)。それまでは表示しない。
    import json as _j, re as _re, near as _n, content_ja as _c
    ex = []
    nm = {o['s']: o['n'] for o in exps}   # 体験の名前はその言語のもの。料金・時間の読み取りは日本語の元データから
    for o in _c.EXP:
        d = o.get('dur') or '60分'
        m = _re.search(r'(\d+)\s*時間', d); mins = int(m.group(1)) * 60 if m else int(_re.search(r'(\d+)', d).group(1))
        kid = [v for l, v in o['price'] if l.startswith('子ども')]
        grp = [v for l, v in o['price'] if '4名' in l]
        ex.append({'k': o['s'], 'n': nm.get(o['s'], o['n']), 'r': o.get('r', ''), 'm': mins, 'p': o['price'][0][1], 'c': kid[0] if kid else None, 'g4': grp[0] if grp else None,
                   'i': P + 'images/experience/' + o['img'], 'bp': o.get('p') or '50% 50%',
                   # ウラカタ（アソビュー）の予約枠の開始時刻（2026-12-13 時点）
                   'ts': {'samurai': [540, 570, 810], 'takigyo': [690]}.get(o['s'], [570, 690, 810, 930]),
                   # アソビュー（ウラカタ）の各体験の予約ページの番号（2026-12-13 時点）
                   'av': {'samurai': 24260, 'kyudo': 24261, 'iaido': 24304, 'karate': 24303, 'kendo': 24305, 'taiko': 24330,
                          'bonseki': 24328, 'chado': 24329, 'kado': 24378, 'takigyo': 24272}.get(o['s'])})
    cat = {'s': '観光', 'o': '温泉', 'a': 'アクティビティ', 'e': '昼食', 'f': '少し遠くへ'}
    cat = {k: I18.t1(v, lang, 'cat') for k, v in cat.items()}
    NL = lambda o: o['n'].get(lang) or (o['n']['ja'] if lang.startswith('zh') else o['n'].get('en') or o['n']['ja'])   # 場所の名前: 中国語は漢字のまま、韓国語は英語名(周辺情報のページと同じ)
    DL = lambda o: o['d'].get(lang) or o['d']['ja']
    sp = []
    for o in _n.items():
        if o['c'] not in ('s', 'o', 'a', 'e', 'f') or o['n']['ja'] in _n.CLOSED: continue
        r = _n.ROAD.get(o['n']['ja'])
        mins = r[1] if r else o['m']
        if not mins: continue
        sp.append({'c': o['c'], 'n': NL(o), 'nj': o['n']['ja'], 'm': mins, 'd': DL(o)})
    eat = []
    for g, lab in (('w', '和食'), ('g', '焼肉（あか牛）'), ('y', '郷土料理'), ('n', 'そば'), ('u', 'うどん'), ('r', 'ラーメン'), ('t', '食堂・定食')):
        l = sorted([(_n.ROAD.get(o['n']['ja'], (0, o['m']))[1] or o['m'], NL(o), DL(o)) for o in _n.items() if o['c'] == 'e' and o['s'] == g and o['n']['ja'] not in _n.CLOSED])
        eat += [{'n': n, 'm': m, 'g': I18.t1(lab, lang, 'eat'), 'k': g, 'd': dd, 'rv': g in ('w', 'g')} for m, n, dd in l]
    rn = {r['k']: r['n'] for r in (rooms_l or [])}
    rooms = [{'k': r['k'], 'n': rn.get(r['k'], r['n']), 'r': r['r'], 'max': int(_re.search(r'\d+', r['max']).group()), 'pp': [int(_re.sub(r'[^0-9]', '', v)) for _, v in r['prices']], 'rt': r['rt'], 'i': P + f"images/yado/{r['k']}-0s.webp"} for r in _c.ROOMS]
    data = _j.dumps({'ex': ex, 'sp': sp, 'cat': cat, 'rooms': rooms, 'eat': eat, 'aso': 'https://www.asoview.com/channel/activities/ja/meihodo/offices/4369/courses?language_type=' + aso, 'post': 'https://script.google.com/macros/s/AKfycbzngBAvcdjcv5mk7f9avtE_RzhkHTu3i7Wl2DwvGH-8ghWAi5V6w_VN_as1S2VEvQmd/exec', 'pay': 'https://script.google.com/macros/s/AKfycbyxdq8LHSIlIIjOaEuyz1PcyxMgclESlQBYyNoSH-CnGlfqaZzy0tV5--4KV_dcEcVS/exec'}, ensure_ascii=False)  # pay: 支払いリンクのプログラム（公開後にURLを入れる。空のあいだは送らない）
    css = r'''<style>
.sim{--g:#c2a165;--g2:rgba(194,161,101,.35);--g3:rgba(194,161,101,.12);max-width:880px;margin:0 auto;position:relative}
.sim *{box-sizing:border-box}
.sim .shero{text-align:center;margin:0 0 clamp(34px,6vh,56px)}
.sim .shero small{display:block;font:500 11px/1 "Cormorant Garamond",serif;letter-spacing:.55em;padding-left:.55em;color:var(--g);margin-bottom:14px}
.sim .shero h2{margin:0;font-weight:300;font-size:clamp(22px,4.4vw,32px);letter-spacing:.32em;padding-left:.32em;color:var(--kami)}
.sim .shero p{margin:16px 0 0;font-size:14px;line-height:2;letter-spacing:.08em;color:var(--kami2)}
.sim .step{position:relative;margin:0 0 clamp(40px,7vh,64px)}
.sim .sh{display:flex;align-items:baseline;gap:14px;margin:0 0 20px;border-bottom:1px solid var(--g3);padding-bottom:12px}
.sim .sh i{font:400 italic 30px/1 "Cormorant Garamond",serif;color:var(--g);font-style:normal}
.sim .sh b{font-weight:300;font-size:17px;letter-spacing:.3em;color:var(--kami);white-space:nowrap}.sim .sh span{text-align:right;line-height:1.6}
.sim .sh span{margin-left:auto;font-size:12px;letter-spacing:.1em;color:var(--kami2)}
.sim .grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px 26px}
.sim .fld>label,.sim .fld>.lb{display:block;font-size:12px;letter-spacing:.22em;color:var(--kami2);margin:0 0 9px}
.sim .seg{display:flex;border:1px solid var(--g2)}
.sim .seg button{flex:1;font:inherit;font-size:14px;letter-spacing:.08em;color:var(--kami2);background:none;border:0;border-left:1px solid var(--g3);min-height:46px;padding:0 6px;cursor:pointer;transition:background .3s,color .3s;touch-action:manipulation}
.sim .seg button:first-child{border-left:0}
.sim .seg button[aria-pressed=true]{background:var(--g);color:#14120d}
.sim input[type=date]{width:100%;font:inherit;font-size:16px;touch-action:manipulation;-webkit-appearance:none;appearance:none;display:block;text-align:left;letter-spacing:.06em;color:var(--kami);background:transparent;border:1px solid var(--g2);border-radius:0;min-height:46px;padding:0 12px;color-scheme:dark}
.sim .ppl{display:flex;flex-direction:column;gap:8px}
.sim .stp{display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid var(--g3);padding:2px 0 6px}
.sim .stp span{font-size:14px;letter-spacing:.08em;color:var(--kami)}
.sim .stp span small{display:block;font-size:11px;color:var(--kami2);letter-spacing:.04em}
.sim .stp div{display:flex;align-items:center;gap:6px}
.sim .stp button{width:36px;height:36px;border-radius:50%;border:1px solid var(--g2);background:none;color:var(--g);font-size:18px;line-height:1;cursor:pointer;transition:background .25s,color .25s;touch-action:manipulation}
.sim .stp button:hover:not(:disabled){background:var(--g);color:#14120d}
.sim .stp button:disabled{opacity:.25;cursor:default}
.sim .stp output{min-width:34px;text-align:center;font:400 22px/1 "Cormorant Garamond",serif;color:var(--kami)}
.sim .rooms{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.sim .rm{position:relative;display:block;padding:0;border:0;background:none;color:inherit;font:inherit;text-align:left;cursor:pointer;touch-action:manipulation}
.sim .rm i{display:block;aspect-ratio:4/3;background:#151820 center/cover no-repeat;filter:saturate(.85) brightness(.8);transition:filter .4s,transform .6s}
.sim .rm:hover i{filter:saturate(1) brightness(.95)}
.sim .rm b{display:block;margin-top:9px;font-weight:300;font-size:15px;letter-spacing:.22em;color:var(--kami)}
.sim .rm small{display:block;font-size:11.5px;letter-spacing:.08em;color:var(--kami2);margin-top:3px}
.sim .rm::after{content:"";position:absolute;inset:-5px -5px auto;aspect-ratio:4/3;width:calc(100% + 10px);border:1px solid transparent;transition:border-color .3s;pointer-events:none}
.sim .rm[aria-pressed=true]::after{border-color:var(--g)}
.sim .rm[aria-pressed=true] i{filter:none}
.sim .rm[aria-pressed=true] b::before{content:"✓ ";color:var(--g)}
.sim .rm:disabled{cursor:default}.sim .rm:disabled i{filter:grayscale(1) brightness(.4)}.sim .rm:disabled b,.sim .rm:disabled small{opacity:.45}
.sim .rm .tag{position:absolute;left:8px;top:8px;font-size:11px;letter-spacing:.12em;padding:4px 8px;background:rgba(11,14,23,.82);color:var(--kami)}
.sim .soon{margin:14px 0 0;font-size:12px;line-height:1.9;letter-spacing:.06em;color:var(--kami2)}
.sim .dtab{display:flex;gap:4px;overflow-x:auto;scrollbar-width:none;margin:0 0 6px}
.sim .dtab button{flex:0 0 auto;font:inherit;background:none;border:0;border-bottom:1px solid var(--g3);color:var(--kami2);padding:10px 16px 12px;min-height:48px;cursor:pointer;transition:color .3s,border-color .3s;touch-action:manipulation}
.sim .dtab button b{display:block;font-weight:300;font-size:15px;letter-spacing:.24em}
.sim .dtab button small{display:block;font:400 13px/1.4 "Cormorant Garamond",serif;letter-spacing:.08em;margin-top:2px}
.sim .dtab button[aria-selected=true]{color:var(--kami);border-color:var(--g)}
.sim .dtab button em{font-style:normal;color:var(--g);font-size:11px;margin-left:4px}
.sim .tl{list-style:none;margin:18px 0 0;padding:0;position:relative}
.sim .tl::before{content:"";position:absolute;left:79px;top:10px;bottom:10px;width:1px;background:linear-gradient(var(--g2),var(--g2) 85%,transparent)}
.sim .it{display:grid;grid-template-columns:64px 31px minmax(0,1fr);align-items:start;margin:0 0 14px}
.sim .it time{text-align:right;padding-top:12px}
.sim .it time b{display:block;font:400 21px/1 "Cormorant Garamond",serif;color:var(--kami);letter-spacing:.02em}
.sim .it time span{display:block;font:400 13px/1.5 "Cormorant Garamond",serif;color:var(--kami2);margin-top:3px}
.sim .it .dt{width:9px;height:9px;border-radius:50%;background:var(--yami,#0b0e17);border:1px solid var(--g);margin:19px auto 0;position:relative;z-index:1}
.sim .it:not(.fx) .dt{background:var(--g);box-shadow:0 0 0 4px rgba(194,161,101,.15)}
.sim .cd{display:flex;gap:14px;align-items:center;background:rgba(255,255,255,.025);border:1px solid var(--g3);padding:10px 8px 10px 10px;min-height:68px}
.sim .it.fx .cd{background:none;border-style:dashed;border-color:rgba(194,161,101,.18)}
.sim .cd .th{flex:0 0 auto;width:72px;height:54px;background:#151820 center/cover no-repeat}
.sim .cd .mk{flex:0 0 auto;width:40px;height:40px;display:grid;place-items:center;border:1px solid var(--g2);border-radius:50%;font-size:15px;color:var(--g);margin:0 4px}
.sim .cd .tx{flex:1;min-width:0}
.sim .cd .tx b{display:block;font-weight:400;font-size:15px;letter-spacing:.12em;color:var(--kami)}
.sim .it.fx .cd .tx b{font-weight:300;color:#d6ccb8}
.sim .cd .tx small{display:block;font-size:12px;line-height:1.75;color:var(--kami2);letter-spacing:.03em;margin-top:2px}
.sim .cd .tx small.free{color:var(--g)}
.sim .cd .op{display:flex;flex:0 0 auto}
.sim .cd .op button{width:38px;height:38px;border:0;background:none;color:var(--kami2);font-size:15px;cursor:pointer;touch-action:manipulation}
.sim .cd .op button:hover{color:var(--kami)}
.sim .it.nf .cd{border-color:rgba(239,143,95,.6);background:rgba(239,143,95,.07)}.sim .it.new .cd{animation:simIn .7s cubic-bezier(.2,.8,.2,1)}
@keyframes simIn{from{opacity:0;transform:translateY(12px);box-shadow:0 0 0 1px var(--g)}to{opacity:1;transform:none;box-shadow:0 0 0 1px transparent}}
.sim .arr{display:flex;align-items:center;gap:10px;justify-content:flex-end;margin:4px 0 0;font-size:12.5px;letter-spacing:.1em;color:var(--kami2)}
.sim .arr select{font:inherit;font-size:14px;color:var(--kami);background:transparent;border:1px solid var(--g2);border-radius:0;min-height:40px;padding:0 10px}
.sim .warn{margin:10px 0 0 95px;font-size:12.5px;line-height:1.9;color:#e3a26b;letter-spacing:.04em}
.sim .addb{display:flex;align-items:center;justify-content:center;gap:12px;width:calc(100% - 95px);margin:6px 0 0 95px;min-height:58px;font:inherit;font-size:14px;letter-spacing:.24em;color:var(--g);background:none;border:1px solid var(--g2);cursor:pointer;transition:background .3s,color .3s;touch-action:manipulation}
.sim .addb:hover,.sim .addb[aria-expanded=true]{background:var(--g);color:#14120d}
.sim .addb::before{content:"＋";font-size:16px;letter-spacing:0}
.sim .addb[aria-expanded=true]::before{content:"−"}
.sim .pick{margin:16px 0 0;padding:18px 0 4px;border-top:1px solid var(--g3)}
.sim .chips{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;padding:0 0 14px}
.sim .chips button{flex:0 0 auto;font:inherit;font-size:13px;letter-spacing:.14em;color:var(--kami2);background:none;border:1px solid var(--g3);border-radius:999px;padding:0 16px;min-height:38px;cursor:pointer;touch-action:manipulation}
.sim .chips button[aria-pressed=true]{color:#14120d;background:var(--g);border-color:var(--g)}
.sim .pks{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.sim .pk{position:relative;display:flex;flex-direction:column;text-align:left;font:inherit;color:inherit;background:rgba(255,255,255,.025);border:1px solid var(--g3);padding:0 0 12px;cursor:pointer;overflow:hidden;transition:border-color .3s,transform .3s;touch-action:manipulation}
.sim .pk:hover{border-color:var(--g2);transform:translateY(-2px)}
.sim .pk .th{display:block;aspect-ratio:3/2;background:#151820 center/cover no-repeat;margin:0 0 10px}
.sim .pk .mk{display:grid;place-items:center;width:44px;height:44px;border:1px solid var(--g2);border-radius:50%;font-size:16px;color:var(--g);margin:14px 12px 10px}
.sim .pk b{display:block;font-weight:400;font-size:14.5px;letter-spacing:.12em;color:var(--kami);padding:0 12px}
.sim .pk small{display:block;font-size:11.5px;letter-spacing:.06em;color:var(--g);padding:4px 12px 0}
.sim .pk em{display:block;font-style:normal;font-size:11.5px;line-height:1.75;color:var(--kami2);padding:6px 12px 0}
.sim .pk .cnt{position:absolute;right:8px;top:8px;min-width:24px;height:24px;border-radius:12px;background:var(--g);color:#14120d;font-size:12px;display:grid;place-items:center;padding:0 6px}
.sim .toast{position:fixed;left:50%;bottom:calc(88px + env(safe-area-inset-bottom));transform:translate(-50%,20px);opacity:0;z-index:50;background:rgba(20,18,13,.94);border:1px solid var(--g2);color:var(--kami);font-size:13px;letter-spacing:.1em;padding:12px 20px;transition:opacity .35s,transform .35s;pointer-events:none;white-space:nowrap}
.sim .toast.on{opacity:1;transform:translate(-50%,0)}
.sim .sum{position:relative;margin:clamp(40px,7vh,60px) 0 0;padding:clamp(28px,5vw,44px) clamp(20px,4vw,40px);border:1px solid var(--g2);background:linear-gradient(160deg,rgba(194,161,101,.08),rgba(194,161,101,0) 55%)}
.sim .sum::before,.sim .sum::after{content:"";position:absolute;width:18px;height:18px;border:1px solid var(--g)}
.sim .sum::before{left:-1px;top:-1px;border-right:0;border-bottom:0}.sim .sum::after{right:-1px;bottom:-1px;border-left:0;border-top:0}
.sim .sum h3{margin:0 0 6px;text-align:center;font-weight:300;font-size:18px;letter-spacing:.42em;padding-left:.42em;color:var(--kami)}
.sim .sum .who{margin:0 0 26px;text-align:center;font-size:13px;line-height:2;letter-spacing:.08em;color:var(--kami2)}
.sim .nums{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));text-align:center}
.sim .nums div{padding:4px 6px;border-left:1px solid var(--g3)}.sim .nums div:first-child{border-left:0}
.sim .nums b{display:block;font:300 clamp(30px,6vw,46px)/1.1 "Cormorant Garamond",serif;color:var(--g);letter-spacing:.02em}
.sim .nums b small{font-size:.45em;margin-left:2px;color:var(--kami2)}
.sim .nums span{display:block;margin-top:8px;font-size:12px;letter-spacing:.2em;color:var(--kami2)}
.sim .sum .det{margin:24px 0 0;font-size:12.5px;line-height:2;letter-spacing:.04em;color:var(--kami2);text-align:center}
.sim .sum .acts{display:flex;justify-content:center;flex-wrap:wrap;gap:12px;margin:26px 0 0}
.sim .sum .acts a{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:0 28px;font-size:14px;letter-spacing:.22em;border:1px solid var(--g);color:var(--kami);transition:background .3s,color .3s}
.sim .sum .acts a.m{background:var(--g);color:#14120d}
.sim .sum .acts a:hover{background:var(--kami);border-color:var(--kami);color:#14120d}
.sim button:focus-visible,.sim input:focus-visible,.sim select:focus-visible,.sim a:focus-visible{outline:1px solid var(--g);outline-offset:3px}
@media (max-width:700px){.sim .grid{grid-template-columns:minmax(0,1fr)}.sim .rooms{grid-template-columns:repeat(2,minmax(0,1fr))}.sim .pks{grid-template-columns:repeat(2,minmax(0,1fr))}
 .sim .it{grid-template-columns:50px 25px minmax(0,1fr)}.sim .tl::before{left:62px}.sim .it time b{font-size:18px}.sim .cd .th{width:56px;height:46px}.sim .cd{gap:10px}
 .sim .warn{margin-left:75px}.sim .cd{align-items:flex-start;padding:10px 4px 10px 10px}.sim .cd .th{width:48px;height:48px}.sim .cd .mk{width:36px;height:36px;margin:4px 6px 0 6px}.sim .cd .op{flex-direction:column}.sim .cd .op button{width:34px;height:34px}.sim .cd .tx b{font-size:14.5px}.sim .addb{width:calc(100% - 75px);margin-left:75px}.sim .pk em{display:none}.sim .nums b{font-size:30px}.sim .nums span{font-size:11px;letter-spacing:.1em}}
@media (min-width:1025px){.sim .shero h2{font-size:34px}.sim .shero p{font-size:16px}.sim .sh b{font-size:19px}.sim .cd .tx b{font-size:16px}}
.sim select.arrs{width:100%;font:inherit;font-size:16px;touch-action:manipulation;color:var(--kami);background:transparent;border:1px solid var(--g2);border-radius:0;min-height:46px;padding:0 12px}
.sim .lv{margin:16px 0 0 95px;padding:14px 16px;border:1px solid var(--g3);font-size:13px;line-height:1.9;letter-spacing:.04em}
.sim .lv b{display:flex;align-items:center;gap:10px;font-weight:400;font-size:14px;letter-spacing:.16em}
.sim .lv b::before{content:"";width:8px;height:8px;border-radius:50%;background:currentColor;flex:0 0 auto}
.sim .lv0{color:var(--g)}.sim .lv1{color:#e3c26b;border-color:rgba(227,194,107,.4)}.sim .lv2{color:#ef8f5f;border-color:rgba(239,143,95,.5);background:rgba(239,143,95,.07)}
.sim .lv ul{margin:6px 0 0;padding:0 0 0 1.2em;color:#d9cfbd}
.sim .dtab .td{display:inline-block;width:7px;height:7px;border-radius:50%;margin-left:6px;vertical-align:2px}.sim .td.l1{background:#e3c26b}.sim .td.l2{background:#ef8f5f}
.sim .cd .tx .au{display:inline-block;margin-left:8px;font-size:10.5px;letter-spacing:.1em;color:var(--kami2);border:1px solid var(--g3);padding:1px 6px;vertical-align:2px}
.sim .cd .op button[data-ed]{width:auto;padding:0 8px;font-size:12px;letter-spacing:.1em;color:var(--g)}
.sim .pick .ph{margin:0 0 12px;font-size:12.5px;letter-spacing:.08em;color:var(--kami2)}
.sim .tight{margin:22px 0 0;text-align:center;font-size:13.5px;line-height:1.9;letter-spacing:.06em}.sim .tight.l2{color:#ef8f5f}.sim .tight.l1{color:#e3c26b}
.sim .sbg{position:fixed;inset:0;z-index:60;background:rgba(4,5,9,.66);animation:simF .25s}
.sim .sheet{position:fixed;z-index:61;left:0;right:0;bottom:0;margin:0 auto;width:min(560px,100%);max-height:88vh;overflow:auto;overscroll-behavior:contain;background:#12141c;border:1px solid var(--g2);border-bottom:0;padding:20px 18px calc(18px + env(safe-area-inset-bottom));animation:simU .35s cubic-bezier(.2,.8,.2,1)}
@media (min-width:701px){.sim .sheet{top:50%;bottom:auto;transform:translateY(-50%);border-bottom:1px solid var(--g2);padding:26px 28px;animation:simF .3s}}
@keyframes simF{from{opacity:0}}@keyframes simU{from{transform:translateY(40px);opacity:0}}
.sim .shd{display:flex;gap:14px;align-items:center}
.sim .shd .th{flex:0 0 auto;width:84px;height:62px;background:#151820 center/cover no-repeat}
.sim .shd .mk{flex:0 0 auto;width:48px;height:48px;display:grid;place-items:center;border:1px solid var(--g2);border-radius:50%;font-size:17px;color:var(--g)}
.sim .shd b{display:block;font-weight:400;font-size:17px;letter-spacing:.14em;color:var(--kami)}.sim .shd small{display:block;margin-top:4px;font-size:12px;color:var(--kami2);letter-spacing:.06em}
.sim .shd .x{margin-left:auto;flex:0 0 auto;width:42px;height:42px;background:none;border:0;color:var(--kami2);font-size:22px;cursor:pointer}
.sim .sq{margin:20px 0 10px;font-size:13px;letter-spacing:.24em;color:var(--kami)}
.sim .slots{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:7px}
.sim .slots button{font:400 18px/1 "Cormorant Garamond",serif;color:var(--kami);background:none;border:1px solid var(--g3);min-height:54px;padding:6px 0 4px;cursor:pointer;touch-action:manipulation;transition:background .2s,border-color .2s}
.sim .slots button small{display:block;font:400 10.5px/1.3 "Noto Serif JP",serif;letter-spacing:.06em;color:var(--kami2);margin-top:4px}
.sim .slots button.auto{grid-column:1/-1;font:400 15px/1.2 "Noto Serif JP",serif;letter-spacing:.2em;min-height:56px}
.sim .slots button.ng{color:#7d766a;border-style:dashed}.sim .slots button.ng small{color:#ef8f5f}.sim .slots button.tg small{color:#e3c26b}.sim .slots button.pre{color:#5d584f}
.sim .slots button:hover{border-color:var(--g2)}
.sim .slots button[aria-pressed=true]{background:var(--g);border-color:var(--g);border-style:solid;color:#14120d}.sim .slots button[aria-pressed=true] small{color:#3b3222}
.sim .spv{margin:16px 0 0;text-align:center;font-size:13.5px;letter-spacing:.08em;color:var(--kami)}
.sim .swn{margin:6px 0 0;text-align:center;font-size:12.5px;color:#ef8f5f;letter-spacing:.04em}
.sim .sok{display:block;width:100%;margin:16px 0 0;min-height:56px;background:var(--g);color:#14120d;border:0;font:inherit;font-size:15px;letter-spacing:.26em;cursor:pointer}
.sim .sok:hover{background:var(--kami)}
@media (max-width:700px){.sim .lv{margin-left:0}}
.sim .seg.dcs{margin-top:8px}.sim .seg.dcs button{font-size:13px}
.sim .pdf{display:flex;align-items:center;justify-content:center;gap:10px;margin:24px auto 0;min-height:50px;padding:0 26px;font:inherit;font-size:14px;letter-spacing:.2em;color:var(--kami);background:none;border:1px solid var(--g2);cursor:pointer}
.sim .pdf::before{content:"";width:14px;height:16px;border:1px solid var(--g);border-top-width:4px}.sim .pdf:hover{border-color:var(--g);color:var(--g)}
.sim .sbk{margin:clamp(40px,7vh,60px) 0 0}.sim .sbk h3{margin:0;text-align:center;font-weight:300;font-size:18px;letter-spacing:.36em;padding-left:.36em;color:var(--kami)}
.sim .sbkl{margin:10px 0 22px;text-align:center;font-size:13px;line-height:1.9;letter-spacing:.06em;color:var(--kami2)}
.sim .sbks{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.sim .sbkc{position:relative;display:block;text-align:left;font:inherit;color:inherit;background:rgba(255,255,255,.025);border:1px solid var(--g2);padding:20px 18px 20px 62px;cursor:pointer;transition:background .3s,border-color .3s;touch-action:manipulation}
.sim .sbkc:hover,.sim .sbkc[aria-expanded=true]{border-color:var(--g);background:rgba(194,161,101,.08)}
.sim .sbkc i{position:absolute;left:18px;top:18px;width:30px;height:30px;border-radius:50%;border:1px solid var(--g);display:grid;place-items:center;font:400 17px/1 "Cormorant Garamond",serif;color:var(--g);font-style:normal}
.sim .sbkc b{display:block;font-weight:400;font-size:15.5px;letter-spacing:.16em;color:var(--kami)}.sim .sbkc b::after{content:" →";color:var(--g)}
.sim .sbkc small{display:block;margin-top:8px;font-size:12px;line-height:1.85;letter-spacing:.03em;color:var(--kami2)}
.sim .sbkc.off{cursor:default;opacity:.5}.sim .sbkc.off b::after{content:""}
.sim .sbm{margin-top:18px;padding:22px 20px;border:1px solid var(--g)}.sim .sbmh{margin:0;font-size:16px;letter-spacing:.18em;color:var(--kami)}
.sim .sbms{list-style:none;margin:16px 0 4px;padding:0;counter-reset:s}.sim .sbms li{counter-increment:s;position:relative;padding:0 0 12px 40px}.sim .sbms li::before{content:counter(s);position:absolute;left:0;top:0;width:26px;height:26px;border-radius:50%;border:1px solid var(--g);display:grid;place-items:center;font:400 15px/1 "Cormorant Garamond",serif;color:var(--g)}.sim .sbms b{display:block;font-weight:400;font-size:14px;letter-spacing:.12em;color:var(--kami)}.sim .sbms span{display:block;margin-top:3px;font-size:12px;line-height:1.8;color:var(--kami2)}
.sim .sbm .scf{margin-top:8px;border:0;padding:0}
.sim .sdn{margin-top:18px;padding:26px 20px;border:1px solid var(--g);scroll-margin-top:80px}.sim .sdnh{margin:0;text-align:center;font-size:18px;letter-spacing:.2em;color:var(--g)}.sim .sdnn{margin:12px 0 0;text-align:center;font-size:13px;letter-spacing:.12em;color:var(--kami2)}.sim .sdnn b{font-weight:400;font-size:16px;color:var(--kami);letter-spacing:.08em}.sim .sdnl{margin:16px 0 0;font-size:13.5px;line-height:1.95;color:var(--kami)}.sim .sdnl b{font-weight:400;color:var(--g)}
.sim .sdns{list-style:none;margin:20px 0 0;padding:0;counter-reset:s}.sim .sdns li{counter-increment:s;position:relative;padding:0 0 16px 40px;opacity:.6}.sim .sdns li::before{content:counter(s);position:absolute;left:0;top:0;width:26px;height:26px;border-radius:50%;border:1px solid var(--g2);display:grid;place-items:center;font:400 15px/1 "Cormorant Garamond",serif;color:var(--kami2)}.sim .sdns li:not(:last-child)::after{content:"";position:absolute;left:13px;top:30px;bottom:4px;border-left:1px solid var(--g2)}.sim .sdns li.on,.sim .sdns li.now{opacity:1}.sim .sdns li.on::before{content:"✓";border-color:var(--g);color:var(--g)}.sim .sdns li.now::before{background:var(--g);border-color:var(--g);color:#111}.sim .sdns b{display:block;font-weight:400;font-size:14px;letter-spacing:.12em;color:var(--kami)}.sim .sdns li.now b{color:var(--g)}.sim .sdns span{display:block;margin-top:3px;font-size:12px;line-height:1.85;color:var(--kami2)}
.sim .sdnf{margin:6px 0 0;font-size:12px;line-height:1.9;color:var(--kami2)}.sim .sdnb{margin:16px 0 0;text-align:center}.sim .sdnb button{font:inherit;font-size:13px;letter-spacing:.14em;color:var(--kami);background:none;border:1px solid var(--g2);padding:10px 18px;cursor:pointer}
.sim .sbself{margin-top:18px}.sim .sbself summary{cursor:pointer;font-size:13px;letter-spacing:.12em;color:var(--kami2);padding:8px 0}.sim .sbsn{font-size:12px;color:var(--kami2);margin:4px 0 10px}.sim .sbself .sbkc{padding-left:18px}
.sim .sbkc.sbkx{cursor:default}.sim .sbkc.sbkx b::after{content:""}
.sim .sbxl{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}.sim .sbxl a{display:inline-block;padding:9px 14px;border:1px solid var(--g);color:var(--kami);font-size:13px;letter-spacing:.12em;text-decoration:none;touch-action:manipulation}.sim .sbxl a::after{content:" →";color:var(--g)}.sim .sbxl a:hover{background:rgba(194,161,101,.12)}
.sim .scf{margin:16px 0 0;padding:22px 20px;border:1px solid var(--g2);display:grid;gap:14px}
.sim .scf label{display:block;font-size:12.5px;letter-spacing:.16em;color:var(--kami2)}.sim .scf label span{margin-left:8px;font-size:11px;color:var(--g)}
.sim .scf input,.sim .scf textarea{display:block;width:100%;margin-top:7px;font:inherit;font-size:16px;color:var(--kami);background:rgba(255,255,255,.03);border:1px solid var(--g2);border-radius:0;padding:12px}
.sim .scf textarea{resize:vertical;min-height:96px}.sim .scfn{margin:0;font-size:12px;color:var(--kami2);letter-spacing:.04em}
.sim .scfs{margin:0;text-align:center;font-size:13px;line-height:1.9}.sim .scfs.ok{color:var(--g)}.sim .scfs.ng{color:#ef8f5f}
@media (max-width:700px){.sim .sbks{grid-template-columns:minmax(0,1fr)}}
#simprint{display:none}
@media print{html.simp body>*:not(#simprint){display:none!important}html.simp,html.simp body{background:#fff!important;color:#111!important}html.simp #simprint{display:block}
 #simprint .pp{font-family:"Noto Serif JP",serif;color:#111;padding:0 4mm}#simprint .pl{margin:0;font-size:10pt;letter-spacing:.3em;color:#8a6d3b}#simprint h1{margin:2mm 0 3mm;font-weight:400;font-size:20pt;letter-spacing:.3em}
 #simprint .pw{margin:0 0 5mm;font-size:10pt;line-height:1.8}#simprint h2{margin:6mm 0 2mm;padding-bottom:1mm;border-bottom:.5pt solid #8a6d3b;font-weight:400;font-size:13pt;letter-spacing:.2em}
 #simprint table{width:100%;border-collapse:collapse;font-size:10pt}#simprint td{padding:1.6mm 2mm;border-bottom:.3pt solid #ddd;vertical-align:top}#simprint td.t{width:30mm;white-space:nowrap;color:#8a6d3b}#simprint td small{color:#555}
 #simprint .pt{margin:2mm 0 0;font-size:9.5pt;color:#b0561e}#simprint .pn{margin:8mm 0 2mm;font-size:9pt;color:#555;line-height:1.7}#simprint .pc{margin:0;font-size:9pt;color:#333}
 #simprint tr{break-inside:avoid}@page{margin:14mm 12mm}}
.sim .restb{display:block;width:calc(100% - 95px);margin:10px 0 0 95px;min-height:48px;font:inherit;font-size:13px;letter-spacing:.16em;color:var(--kami2);background:none;border:1px dashed var(--g2);cursor:pointer;touch-action:manipulation;transition:color .3s,border-color .3s}
.sim .restb:hover{color:var(--kami);border-color:var(--g)}.sim .restb.on{border-style:solid;color:var(--g);min-height:56px;letter-spacing:.24em}
.sim .it.rs .cd{background:linear-gradient(120deg,rgba(194,161,101,.1),rgba(194,161,101,.02));border:1px solid var(--g2);min-height:96px}
.sim .it.rs .dt{background:none;box-shadow:none}
@media (max-width:700px){.sim .restb{width:calc(100% - 75px);margin-left:75px}}
.sim .fcal{grid-column:1/-1}
.sim .dbtn{display:flex;align-items:center;justify-content:space-between;width:100%;min-height:50px;padding:0 14px;font:inherit;font-size:16px;letter-spacing:.08em;color:var(--kami2);background:none;border:1px solid var(--g2);cursor:pointer;touch-action:manipulation}
.sim .dbtn.on{color:var(--kami)}.sim .dbtn::after{content:"";width:16px;height:14px;border:1px solid var(--g);border-top-width:3px}
.sim .cal{margin:8px 0 0;padding:14px 12px 10px;border:1px solid var(--g2);background:#10131b;animation:simF .2s}
.sim .calh{display:flex;align-items:center;justify-content:space-between;margin:0 0 8px}
.sim .calh b{font-weight:400;font-size:16px;letter-spacing:.16em;color:var(--kami)}
.sim .calh button{width:48px;height:44px;font-size:24px;line-height:1;color:var(--g);background:none;border:0;cursor:pointer;touch-action:manipulation}.sim .calh button:disabled{opacity:.2}
.sim .calg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:3px;text-align:center}
.sim .calg i{font-style:normal;font-size:11.5px;color:var(--kami2);padding:4px 0}.sim .calg .w0{color:#d98a7a}.sim .calg .w6{color:#8fa8c9}
.sim .calg button{height:44px;font:400 17px/1 "Cormorant Garamond",serif;color:var(--kami);background:none;border:1px solid transparent;cursor:pointer;touch-action:manipulation;-webkit-tap-highlight-color:transparent}
.sim .calg button.w0{color:#e6a596}.sim .calg button.w6{color:#a9c0de}
.sim .calg button:hover:not(:disabled){border-color:var(--g2)}
.sim .calg button.td{border-color:var(--g3)}
.sim .calg button.sel{background:var(--g);color:#14120d;border-color:var(--g)}
.sim .calg button:disabled{color:#3d3a35;cursor:default}
.sim .calg button{position:relative}.sim .calg button small{position:absolute;left:0;right:0;bottom:3px;font:500 8px/1 sans-serif;letter-spacing:.12em}
.sim .calg button.rng{background:rgba(190,160,100,.16);color:var(--kami)}
.sim .calg button.out{background:rgba(190,160,100,.35);border-color:var(--g);color:var(--kami)}.sim .calg button.out small{color:var(--g)}
.sim .calr{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:6px 12px;margin:12px 0 0;padding:10px 6px;border-top:1px solid var(--g3);border-bottom:1px solid var(--g3);font-size:14px;color:var(--kami);letter-spacing:.04em}
.sim .calr span{text-align:center}.sim .calr small{display:block;font-size:10.5px;color:var(--kami2);letter-spacing:.15em;margin-bottom:2px}.sim .calr i{font-style:normal;color:var(--g)}.sim .calr em{font-style:normal;flex-basis:100%;text-align:center;color:var(--g);font-size:13px;letter-spacing:.15em}
.sim .caln{margin:8px 2px 0;font-size:11.5px;color:var(--kami2);letter-spacing:.04em}
.sim .cart{position:fixed;z-index:40;left:50%;bottom:calc(16px + env(safe-area-inset-bottom));transform:translate(-50%,140%);display:flex;align-items:center;gap:14px;width:min(440px,calc(100% - 170px));min-height:56px;padding:6px 8px 6px 16px;font:inherit;color:var(--kami);background:rgba(16,19,27,.96);border:1px solid var(--g);box-shadow:0 10px 30px rgba(0,0,0,.45);cursor:pointer;opacity:0;transition:transform .45s cubic-bezier(.2,.8,.2,1),opacity .3s;touch-action:manipulation;-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}
.sim .cart.on{transform:translate(-50%,0);opacity:1}
.sim .cart .cn{font-size:12px;letter-spacing:.12em;color:var(--kami2);white-space:nowrap}.sim .cart .cn b{font:400 20px/1 "Cormorant Garamond",serif;color:var(--kami);margin-left:2px}
.sim .cart .cp{flex:1;text-align:right;font:400 21px/1.1 "Cormorant Garamond",serif;color:var(--g);white-space:nowrap}.sim .cart .cp small{display:block;font:400 10px/1.4 "Noto Serif JP",serif;letter-spacing:.14em;color:var(--kami2)}
.sim .cart .cg{flex:0 0 auto;display:flex;align-items:center;min-height:42px;padding:0 10px;font-size:12px;letter-spacing:.14em;background:var(--g);color:#14120d}.sim .cart .cg::after{content:"›";margin-left:6px;font-size:15px}
.sim .cart.bump .cp{animation:simB .6s}@keyframes simB{30%{transform:scale(1.12);color:#f0d9a6}}
@media (max-width:420px){.sim .cart{width:calc(100% - 150px);gap:8px;padding-left:10px}.sim .cart .cg{padding:0 7px;font-size:11px}.sim .cart .cp{font-size:18px}.sim .cart .cn{font-size:11px}}
.sim .stayy{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0;margin:22px 0 0;border-top:1px solid var(--g3);padding-top:18px;text-align:center}
.sim .stayy>div{padding:0 8px}.sim .stayy>div+div{border-left:1px solid var(--g3)}
.sim .stayy span{display:block;font-size:12px;letter-spacing:.18em;color:var(--kami2)}.sim .stayy em{font-style:normal;margin-left:6px;font-size:10.5px;padding:1px 6px;border:1px solid #ef8f5f;color:#ef8f5f;letter-spacing:.1em}
.sim .stayy b{display:block;margin:6px 0 4px;font:300 clamp(26px,5vw,36px)/1.1 "Cormorant Garamond",serif;color:var(--kami)}.sim .stayy .tot b{color:var(--g);font-size:clamp(30px,6vw,44px)}
.sim .stayy small{display:block;font-size:11.5px;line-height:1.7;color:var(--kami2)}
.sim .kari{margin:14px 0 0;font-size:11.5px;line-height:1.8;color:#ef8f5f;text-align:center;letter-spacing:.03em}
.sim .sppl{margin:0 0 4px}.sim .sppn{margin:6px 0 0;font-size:12.5px;color:var(--g);letter-spacing:.06em;text-align:right}
.sim .slots button.par small{color:#9fc3a8}.sim .cd .tx .au.pr{color:#9fc3a8;border-color:rgba(159,195,168,.4)}
.sim .cd .yen{display:block;margin-top:3px;font:400 13px/1.4 "Cormorant Garamond",serif;color:#8c8473;letter-spacing:.04em}
.sim .pk small{color:var(--kami2)}
.sim .cart{min-height:46px;gap:12px;padding:4px 14px;background:rgba(11,14,23,.9);border-color:rgba(194,161,101,.35);box-shadow:0 6px 20px rgba(0,0,0,.35)}
.sim .cart .cn{font-size:11px;color:#8c8473}.sim .cart .cn b{font-size:16px;color:var(--kami2)}
.sim .cart .cp{font-size:17px;color:var(--kami)}.sim .cart .cp small{font-size:9.5px;color:#8c8473}
.sim .cart .cg{min-height:0;padding:0;background:none;color:var(--g);font-size:11px;letter-spacing:.12em}.sim .cart .cg::after{font-size:18px;margin-left:0}
.sim .cart.bump .cp{animation:none}
.sim .rmw{display:flex;flex-direction:column}
.sim .rmd{align-self:flex-start;margin-top:6px;padding:6px 0;font-size:12px;letter-spacing:.16em;color:var(--g);background:linear-gradient(var(--g),var(--g)) 0 100%/100% 1px no-repeat}
.sim .rmd::after{content:" ›"}
.sim .reset{display:block;margin:14px auto 0;padding:8px 4px;font:inherit;font-size:12px;letter-spacing:.12em;color:#8c8473;background:none;border:0;cursor:pointer;text-decoration:underline;text-underline-offset:4px}.sim .reset:hover{color:var(--kami2)}
.sim .arrs2{display:grid;grid-template-columns:repeat(auto-fill,minmax(50px,1fr));gap:5px;margin:10px 0 2px}
.sim .arrs2 button{min-height:40px;font:400 15px/1 "Cormorant Garamond",serif;color:var(--kami);background:none;border:1px solid var(--g3);cursor:pointer;touch-action:manipulation}
.sim .arrs2 button:disabled{opacity:.25;cursor:default}.sim .arrs2 button[aria-pressed=true]{background:var(--g);border-color:var(--g);color:#14120d}
.sim .it.arv.un .tx small{color:var(--kami2)}
.sim .it.arv .cd .op button[data-cipick],.sim .it.arv .cd .op button[data-arrpick],.sim .it.arv .cd .op button[data-mlpick]{white-space:nowrap;width:auto;padding:0 8px;font-size:12px;letter-spacing:.1em;color:var(--g)}
@media (max-width:420px){.sim .arrs2 button{font-size:14px;min-height:38px}}
.sim .wz{max-width:660px;margin:0 auto}
.sim .fromp{margin:-6px auto 18px;max-width:560px;padding:12px 16px;text-align:center;font-size:13px;line-height:1.9;color:var(--kami);border:1px solid var(--g2);background:rgba(194,161,101,.06)}
.sim .newp{margin:26px 0 0;text-align:center}.sim .newp button{font:inherit;font-size:12.5px;letter-spacing:.12em;color:var(--kami2);background:none;border:0;padding:10px 8px;text-decoration:underline;text-underline-offset:5px;cursor:pointer;touch-action:manipulation}.sim .newp button:hover{border-color:var(--g)}
.sim .lp{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);gap:1px;margin:24px 0 0;border:1px solid var(--g2);background:var(--g2)}
.sim .lp div{background:#0d111b;padding:10px 8px;text-align:center}
.sim .lp span{display:block;font-size:11px;letter-spacing:.12em;color:var(--kami2)}
.sim .lp b{display:block;margin-top:4px;font-weight:400;font-size:16px;letter-spacing:.04em;color:var(--kami)}
.sim .lp .t b{color:var(--g)}
.sim .side{display:none}
.sim .cal.ld .calg button{opacity:.3;pointer-events:none}
.sim .sbml{font-size:13.5px;line-height:2;color:var(--kami);margin:12px 0 0}.sim .sbml.tel a{font-size:20px;letter-spacing:.12em;color:var(--g)}
.sim .sdt{display:block;width:100%;margin:22px 0 0;padding:12px;font:inherit;font-size:13px;letter-spacing:.16em;color:var(--g);background:none;border:1px solid var(--g2);cursor:pointer}
.sim .lpm{margin-top:10px}
@media (max-width:1099px){.sim .side.open{display:block;margin:10px 0 0;padding:18px 16px;border:1px solid var(--g2);background:rgba(194,161,101,.04)}.sim .side.open .lps{display:none}.sim .side .sdh{margin:0;font-size:14px;letter-spacing:.2em;color:var(--g)}.sim .side .sdn2{font-size:11.5px;color:var(--kami2);margin:4px 0 10px}.sim .side .sdd{padding:10px 0;border-top:1px solid var(--g3)}.sim .side .sdd>b{font-weight:400;font-size:13px}.sim .side .sdd ul{list-style:none;margin:6px 0 0;padding:0}.sim .side .sdd li{display:grid;grid-template-columns:48px 1fr;gap:8px;font-size:12.5px;line-height:1.7;color:var(--kami2)}.sim .side .sdd li.x span{color:var(--g)}}
@media (min-width:1100px){.sim .sdt{display:none}}
@media (max-width:760px){.sim .cd .op:has(.mv){display:grid;grid-template-columns:repeat(2,auto);align-content:start}.sim .cd .op:has(.mv) button{width:auto;min-width:34px;white-space:nowrap}}
.sim .op .mv{font-size:11px;color:var(--g)}.sim .op .mv:disabled{opacity:.2;cursor:default}
@media (min-width:1100px){
 .simsec .sim{max-width:none;width:min(1240px,94vw);margin-left:calc(50% - min(620px,47vw))}
 .sim .sgrid.on{display:grid;grid-template-columns:minmax(0,1fr) 380px;gap:44px;align-items:start}
 .sim .sgrid.on .wz{max-width:none}
 .sim .wz.res{max-width:980px}
 .sim .lpm{display:none}
 .sim .side{display:block;position:sticky;top:96px;max-height:calc(100vh - 120px);overflow:auto;padding:24px 22px 20px;border:1px solid var(--g2);background:rgba(194,161,101,.04)}
 .sim .sdh{margin:0;font-size:15px;letter-spacing:.24em;color:var(--g)}
 .sim .sdn2{margin:6px 0 14px;font-size:11.5px;color:var(--kami2);letter-spacing:.06em}
 .sim .sdd{padding:12px 0;border-top:1px solid var(--g3)}
 .sim .sdd>b{display:block;font-weight:400;font-size:13px;letter-spacing:.16em;color:var(--kami)}.sim .sdd>b small{margin-left:8px;font-size:11px;color:var(--kami2)}
 .sim .sdd ul{list-style:none;margin:8px 0 0;padding:0}
 .sim .sdd li{display:grid;grid-template-columns:52px 1fr;gap:8px;font-size:12.5px;line-height:1.7;color:var(--kami2)}
 .sim .sdd li time{color:var(--kami2);font-variant-numeric:tabular-nums}
 .sim .sdd li.x span{color:var(--g)}.sim .sdd li.x time{color:var(--kami)}
 .sim .lps{grid-auto-flow:row;margin-top:14px}.sim .lps div{display:flex;justify-content:space-between;align-items:baseline;text-align:left;padding:9px 12px}.sim .lps b{margin:0}
}
.sim .wzt{display:flex;justify-content:space-between;align-items:center;min-height:40px}
.sim .wzb{font:inherit;font-size:13px;letter-spacing:.12em;color:var(--kami2);background:none;border:0;padding:8px 2px;cursor:pointer;touch-action:manipulation}.sim .wzb:hover{color:var(--kami)}
.sim .wzn{font:400 15px/1 "Cormorant Garamond",serif;letter-spacing:.2em;color:var(--g)}
.sim .wzp{height:2px;background:var(--g3);margin:8px 0 30px}.sim .wzp span{display:block;height:100%;background:var(--g);transition:width .5s}
.sim .wzq{margin:0 0 10px;text-align:center;font-weight:300;font-size:clamp(20px,4.8vw,27px);letter-spacing:.18em;color:var(--kami);text-wrap:balance;word-break:auto-phrase}
.sim .wzs{margin:0 0 26px;text-align:center;font-size:13px;line-height:1.9;letter-spacing:.04em;color:var(--kami2)}
.sim .wzo{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.sim .wzol{grid-template-columns:minmax(0,1fr)}
.sim .wzc{display:flex;flex-direction:column;justify-content:center;align-items:center;min-height:92px;padding:14px;font:inherit;color:var(--kami);background:rgba(255,255,255,.025);border:1px solid var(--g2);cursor:pointer;transition:border-color .3s,background .3s;touch-action:manipulation}
.sim .wzc b{font-weight:300;font-size:19px;letter-spacing:.2em}.sim .wzc small{margin-top:6px;font-size:12px;line-height:1.7;letter-spacing:.04em;color:var(--kami2)}
.sim .wzol .wzc{min-height:72px;align-items:flex-start;text-align:left;padding:14px 20px}.sim .wzol .wzc b{font-size:17px}
.sim .wzc:hover,.sim .wzc[aria-pressed=true]{border-color:var(--g);background:rgba(194,161,101,.1)}
.sim .wzppl{margin:0 0 6px}
.sim .wznx{display:block;width:100%;margin:28px 0 0;min-height:58px;padding:0 12px;font:inherit;font-size:15px;letter-spacing:.18em;color:#14120d;background:var(--g);border:0;cursor:pointer;touch-action:manipulation}.sim .wznx:disabled{opacity:.35;cursor:default}
.sim .wzsk{display:block;margin:14px auto 0;padding:10px;font:inherit;font-size:12.5px;letter-spacing:.12em;color:var(--kami2);background:none;border:0;text-decoration:underline;text-underline-offset:4px;cursor:pointer}
.sim .wzl{margin:26px 0 8px;font-size:12px;letter-spacing:.2em;color:var(--kami2)}
.sim .wz .arrs2.wzar{grid-template-columns:repeat(auto-fill,minmax(62px,1fr))}
.sim .whw{margin:10px 0 4px}.sim .whl{position:relative;display:flex;justify-content:center;align-items:center;gap:6px;height:220px;border-top:1px solid var(--g3);border-bottom:1px solid var(--g3);-webkit-mask:linear-gradient(transparent,#000 30%,#000 70%,transparent);mask:linear-gradient(transparent,#000 30%,#000 70%,transparent)}
.sim .whb{position:absolute;left:0;right:0;top:88px;height:44px;border-top:1px solid var(--g);border-bottom:1px solid var(--g);pointer-events:none;background:rgba(190,160,100,.06)}
.sim .whc{height:220px;width:76px;overflow-y:scroll;scroll-snap-type:y mandatory;scrollbar-width:none;-webkit-overflow-scrolling:touch;overscroll-behavior:contain;outline:none}.sim .whc::-webkit-scrollbar{display:none}
.sim .whp{display:block;height:88px}.sim .whc span{display:block;height:44px;line-height:44px;text-align:center;scroll-snap-align:center;font:400 26px/44px "Cormorant Garamond",serif;color:var(--kami);opacity:.35;transition:opacity .15s}.sim .whc span.on{opacity:1;color:var(--g)}
.sim .whs{font-size:13px;color:var(--kami);opacity:.7;letter-spacing:.1em}
.sim .cd{flex-wrap:wrap}.sim .cd>.tx{flex:1 1 0;min-width:0}.sim .cd>.whw{flex:0 0 100%;margin:4px 0 2px}
.sim .wzml{text-align:left}.sim .wzml .mlh{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.sim .wzml .mlh em{font-style:normal;font-size:11px;letter-spacing:.15em;padding:3px 8px;border:1px solid var(--g3);color:var(--kami2)}.sim .wzml .mlh em.y{border-color:var(--g);color:var(--g)}
.sim .wzml .mlc{display:block;margin:10px 0 0;font-size:15px;color:var(--g);letter-spacing:.08em}.sim .wzml .mld{display:block;margin:4px 0 0;line-height:1.7}.sim .wzml .mlb{display:block;margin:8px 0 0;padding-top:7px;border-top:1px dashed var(--g3)}
.sim li[data-di]{-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}.sim .dgh{font-size:11.5px;opacity:.75;margin-top:-4px}
.sim ol.dgw{position:fixed;z-index:9999;margin:0;pointer-events:none;transform:scale(1.03);filter:drop-shadow(0 12px 24px rgba(0,0,0,.6))}.sim ol.dgw::before{display:none}.sim ol.dgw .it{margin:0}.sim ol.dgw .cd{border-color:var(--g)!important;background:#1b1a17!important}.sim li.dgsrc{opacity:.25}.sim .op .grip{display:flex;align-items:center;justify-content:center;width:36px;height:36px;font-size:20px;color:var(--g);opacity:.8;touch-action:none;cursor:grab;-webkit-user-select:none;user-select:none}
.sim li.dgph{list-style:none;border:1px dashed var(--g);margin:0 0 12px 64px;background:rgba(190,160,100,.06)}
html.dging,html.dging body{overscroll-behavior:none}
.sim .depb{margin:16px 0 4px;padding:14px 14px 12px;border:1px solid var(--g3);background:rgba(255,255,255,.02)}.sim .deph{display:flex;justify-content:space-between;align-items:center}.sim .deph b{font-weight:400;letter-spacing:.15em;color:var(--kami)}.sim .deph button{background:none;border:0;color:var(--g);font-size:13px;letter-spacing:.1em;cursor:pointer;padding:6px 2px}
.sim .depn{margin:8px 0 0;font-size:12.5px;line-height:1.8;color:var(--kami2)}.sim .depn b{color:var(--g);font-weight:500;font-size:15px}.sim .depm{display:grid;grid-template-columns:1fr;gap:6px;margin:12px 0 0}.sim .depm button{padding:11px;font-size:13.5px;letter-spacing:.08em;color:var(--kami);background:none;border:1px solid var(--g3);cursor:pointer}.sim .depm button[aria-pressed=true]{border-color:var(--g);color:var(--g);background:rgba(190,160,100,.08)}.sim .depw{font-size:11.5px;color:var(--kami2);margin:8px 0 0;line-height:1.7}
.sim .pkw{display:flex;flex-direction:column;min-width:0}.sim .pkw .pk{flex:1}.sim .dtl{align-self:flex-start;margin:4px 0 6px 2px;padding:8px 2px;font-size:12px;letter-spacing:.14em;color:var(--g);text-decoration:underline;text-underline-offset:5px;text-decoration-color:rgba(194,161,101,.5)}.sim .dtl::after{content:" ›"}.sim .rm .rpr,.sim .mlh .mpr{font-style:normal;color:var(--g);letter-spacing:.04em}.sim .rm .rpr{display:block;margin-top:6px;font-size:13.5px}.sim .mlh .mpr{margin-left:auto;font-size:15px;white-space:nowrap}.sim .mlh{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.sim .pnote{margin:12px 0 0;font-size:12px;line-height:1.8;color:var(--kami2);text-align:center}.sim .sumt{margin:16px 0 0;padding-top:18px;padding-bottom:14px}.sim .sumt .nums b{white-space:nowrap}@media (max-width:420px){.sim .sumt .nums b{font-size:24px}}.sim .sbm1{margin:0 0 6px;font-size:13.5px;line-height:2;color:var(--kami2)}.sim .sbm1 b{font-weight:400;color:var(--kami)}.sim .sbmd{margin:0 0 14px}.sim .sbmd summary{cursor:pointer;padding:8px 0;font-size:12.5px;letter-spacing:.1em;color:var(--g)}.sim .toreq{margin:18px 0 6px;text-align:center}.sim .toreq button{display:block;width:100%;min-height:56px;font:inherit;font-size:16px;letter-spacing:.2em;color:#14120d;background:var(--g);border:0;cursor:pointer;touch-action:manipulation}.sim .toreq small{display:block;margin-top:10px;font-size:12px;line-height:1.8;color:var(--kami2)}.sim .shd{margin:0 0 14px}.sim .shd summary{cursor:pointer;padding:12px 0;text-align:center;font-size:13px;letter-spacing:.14em;color:var(--g)}.sim .shd .paper{margin-top:10px}.sim .canp{margin:16px 0 0;padding:14px 16px;border:1px solid var(--g3);font-size:12.5px;line-height:1.9;color:var(--kami2)}.sim .canp b{display:block;font-weight:400;color:var(--kami);margin-bottom:4px;letter-spacing:.1em}.sim .canp a{color:var(--g)}@media (max-width:1024px){body.insim .hm,body.insim .hb{opacity:0;pointer-events:none;transition:opacity .3s}}.sim .pkw.on .pk{border-bottom-color:transparent}
.sim .pps{border:1px solid var(--g);border-top:0;padding:8px 10px 10px;background:rgba(190,160,100,.06)}.sim .pps p{margin:0 0 4px;font-size:11px;letter-spacing:.12em;color:var(--kami2)}.sim .pps .ppy{margin:6px 0 0;text-align:right;font:400 15px "Cormorant Garamond",serif;color:var(--g);letter-spacing:.04em}
.sim .pst{display:flex;align-items:center;justify-content:space-between;gap:6px;margin:4px 0}.sim .pst span{font-size:12px;color:var(--kami);white-space:nowrap}.sim .pst button{width:32px;height:32px;flex:none;font-size:18px;color:var(--g);background:none;border:1px solid var(--g3);cursor:pointer;touch-action:manipulation}.sim .pst button:disabled{opacity:.25}.sim .pst output{min-width:22px;text-align:center;font:400 18px "Cormorant Garamond",serif;color:var(--kami)}
.sim .kini li{flex-wrap:wrap}.sim .kini .spad{margin-left:auto;padding:6px 12px;font:inherit;font-size:12px;letter-spacing:.12em;color:var(--g);background:none;border:1px solid var(--g3);cursor:pointer}.sim .kini .spdn{flex-basis:100%;font-size:11.5px;color:var(--g)}
.sim .spp{flex-basis:100%;margin:10px 0 4px;padding:12px;border:1px solid var(--g3);background:rgba(255,255,255,.02)}.sim .sppq{margin:10px 0 6px;font-size:12px;letter-spacing:.14em;color:var(--kami2)}.sim .sppq:first-child{margin-top:0}
.sim .sppc{display:flex;flex-wrap:wrap;gap:6px}.sim .sppc button{min-height:40px;padding:0 12px;font:inherit;font-size:13px;color:var(--kami);background:none;border:1px solid var(--g3);cursor:pointer}.sim .sppc button small{margin-left:6px;font-size:11px;color:var(--kami2)}.sim .sppc button[aria-pressed=true]{border-color:var(--g);color:var(--g);background:rgba(194,161,101,.08)}
.sim .sxn{margin:10px 0 0;font-size:12px;line-height:1.7;color:var(--kami2)}.sim .sppn{margin:8px 0;font-size:12px;color:var(--kami2);text-align:center}.sim .spp .whok[disabled]{opacity:.4}
.sim .kini{margin:22px 0 6px;padding:14px;border:1px solid var(--g3)}.sim .kini b{display:block;font-weight:400;letter-spacing:.15em;color:var(--kami)}.sim .kini small{display:block;margin:4px 0 8px;font-size:11.5px;color:var(--kami2)}.sim .kini ul{list-style:none;margin:0;padding:0}.sim .kini li{display:flex;justify-content:space-between;gap:10px;padding:8px 0;border-top:1px solid var(--g3);font-size:13.5px;color:var(--kami)}.sim .kini em{font-style:normal;font-size:12px;color:var(--kami2);white-space:nowrap}
.sim .au.ys{background:rgba(214,120,90,.18);color:#e8a58f;border-color:rgba(214,120,90,.5)}.sim .slots .ys small,.sim button.ys small{color:#e8a58f}
.sim .calg button.fl{color:#4a4640;text-decoration:line-through;text-decoration-color:rgba(214,120,90,.6)}.sim .calg button.fl small{color:#b07a68;text-decoration:none;font:400 8px/1 sans-serif;letter-spacing:.05em}
.sim .pwh{display:flex;flex-direction:column;gap:6px}.sim .pwh select{width:100%;min-height:36px;padding:4px 22px 4px 8px;font-size:16px;color:var(--kami);background:#10131b;border:1px solid var(--g3);border-radius:0;-webkit-appearance:none;appearance:none;background-image:linear-gradient(45deg,transparent 50%,var(--g) 50%),linear-gradient(135deg,var(--g) 50%,transparent 50%);background-position:calc(100% - 14px) 50%,calc(100% - 9px) 50%;background-size:5px 5px;background-repeat:no-repeat}
.sim .shio{margin:18px 0 6px}.sim .shh{margin:0 0 8px;text-align:center;font-size:12px;letter-spacing:.3em;color:var(--kami2)}
.sim .paper{background:#fbf9f4;color:#1c1a17;padding:18px 16px 16px;box-shadow:0 6px 24px rgba(0,0,0,.35);font-family:"Noto Serif JP",serif;max-height:460px;overflow:auto;-webkit-overflow-scrolling:touch}
.sim .paper .pl{margin:0;font-size:10px;letter-spacing:.3em;color:#8a6d3b}.sim .paper h1{margin:4px 0 8px;font-weight:400;font-size:20px;letter-spacing:.3em;color:#1c1a17}.sim .paper .pw{margin:0 0 10px;font-size:11px;line-height:1.8;color:#333}
.sim .paper h2{margin:14px 0 4px;padding-bottom:3px;border-bottom:1px solid #8a6d3b;font-weight:400;font-size:13px;letter-spacing:.2em;color:#1c1a17}.sim .paper table{width:100%;border-collapse:collapse;font-size:11px}.sim .paper td{padding:5px 4px;border-bottom:1px solid #e3ded3;vertical-align:top;color:#1c1a17}.sim .paper td.t{width:84px;white-space:nowrap;color:#8a6d3b}.sim .paper small{color:#555;font-size:10px}.sim .paper .pm{margin-top:12px}.sim .paper .pm b{color:#8a6d3b}
.sim .paper .pt{margin:4px 0 0;font-size:10px;color:#b0561e}.sim .paper .pn{margin:12px 0 4px;font-size:10px;color:#555;line-height:1.7}.sim .paper .pc{margin:0;font-size:10px;color:#333;line-height:1.7}
.sim .shs{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:12px 0 0}.sim .shs button{padding:13px 6px;font-size:13.5px;letter-spacing:.12em;color:#14120d;background:var(--g);border:0;cursor:pointer}.sim .shs button:last-child{background:none;color:var(--g);border:1px solid var(--g)}.sim .shs button:disabled{opacity:.5}.sim .shn{margin:8px 0 0;font-size:11px;color:var(--kami2);line-height:1.7}
.sim .wzun{display:block;width:100%;margin:6px 0 14px;padding:14px 10px;font-size:14px;letter-spacing:.12em;color:var(--kami);background:none;border:1px solid var(--g3);cursor:pointer;touch-action:manipulation}.sim .wzun:hover{border-color:var(--g2)}
.sim .whok{display:block;margin:12px auto 0;padding:10px 22px;font-size:13px;letter-spacing:.15em;color:#14120d;background:var(--g);border:0;cursor:pointer}.sim .whv small{font-size:11px;opacity:.8}
.sim .whv{text-align:center;font-size:13px;margin:10px 0 0;opacity:.85}.sim .whv b{font:500 20px "Cormorant Garamond",serif;color:var(--g);margin-right:4px}
.sim .wz .cal{margin:0}
.sim .pk.on{border-color:var(--g);background:rgba(194,161,101,.12)}
.sim .pk.on::after{content:"✓";position:absolute;right:8px;top:8px;width:28px;height:28px;border-radius:50%;background:var(--g);color:#14120d;display:grid;place-items:center;font-size:15px}
.sim .rsum{display:grid;gap:6px;margin:22px 0 22px}
.sim .msh{position:relative;margin:0 0 26px;padding:26px 22px 18px;background:#f8f4ea;color:#2a2520;font-family:"Noto Serif JP",serif;box-shadow:0 8px 28px rgba(0,0,0,.35);border-top:3px solid #b08d4f}
.sim .msh:before{content:"";position:absolute;inset:7px;border:1px solid rgba(138,109,59,.28);pointer-events:none}
.sim .msh1{text-align:center;margin-bottom:14px}.sim .mshl{margin:0;font-size:10px;letter-spacing:.34em;color:#8a6d3b}.sim .msht{margin:6px 0 8px;font-size:22px;letter-spacing:.4em;text-indent:.4em;color:#1c1a17}
.sim .mshw{margin:0;font-size:12px;letter-spacing:.06em;line-height:1.8;color:#4a4238}.sim .mshw i{font-style:normal;color:#b08d4f;margin:0 2px}
.sim .mshd{display:grid;gap:16px}.sim .mshd.two{grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px 28px}
.sim .msh h5{margin:0 0 6px;padding-bottom:4px;border-bottom:1px solid #b08d4f;font-weight:400;font-size:14px;letter-spacing:.22em;color:#1c1a17}.sim .msh h5 small{margin-left:10px;font-size:11.5px;letter-spacing:.06em;color:#6b5f50}
.sim .msh ul{list-style:none;margin:0;padding:0}.sim .msh li{display:flex;gap:12px;align-items:baseline;padding:6px 2px;border-bottom:1px dotted #d6ccb8;font-size:13px;line-height:1.5}
.sim .msh li time{flex:0 0 44px;font-size:12px;letter-spacing:.04em;color:#8a6d3b;font-variant-numeric:tabular-nums}.sim .msh li span{flex:1;min-width:0;color:#2a2520}
.sim .mshn{margin:12px 0 0;font-size:10.5px;letter-spacing:.04em;line-height:1.7;color:#6b5f50;text-align:center}
@media(max-width:600px){.sim .msh{padding:22px 16px 14px}.sim .msht{font-size:19px}}

.sim .rsum button{display:flex;align-items:center;gap:12px;width:100%;min-height:48px;padding:0 14px;font:inherit;color:var(--kami);background:rgba(255,255,255,.025);border:1px solid var(--g3);text-align:left;cursor:pointer;touch-action:manipulation}
.sim .rsum span{flex:0 0 64px;font-size:11.5px;letter-spacing:.14em;color:var(--kami2)}.sim .rsum b{flex:1;min-width:0;font-weight:400;font-size:14px;letter-spacing:.04em}.sim .rsum em{font-style:normal;font-size:11.5px;letter-spacing:.1em;color:var(--g)}
.sim .rday h4{margin:32px 0 10px;padding-bottom:8px;font-weight:300;font-size:17px;letter-spacing:.3em;color:var(--g);border-bottom:1px solid var(--g3)}.sim .rday h4 small{margin-left:12px;font:400 14px/1 "Cormorant Garamond",serif;letter-spacing:.06em;color:var(--kami2)}
.sim .rday .lv{margin-left:0}
.sim .eat{margin:4px 0 0 95px;padding:16px 18px;border:1px solid var(--g3);background:rgba(255,255,255,.02)}
.sim .eath{margin:0 0 8px;font-size:13px;letter-spacing:.2em;color:var(--g)}
.sim .eat ul{list-style:none;margin:0;padding:0}.sim .eat li{display:flex;justify-content:space-between;gap:10px;padding:7px 0;border-bottom:1px solid rgba(194,161,101,.1);font-size:13.5px}
.sim .eat li b{font-weight:400;color:var(--kami)}.sim .eat li span{flex:0 0 auto;font-size:11.5px;color:var(--kami2)}
.sim .eatn{margin:10px 0 6px;font-size:12px;line-height:1.8;color:var(--kami2)}.sim .eat a{font-size:12px;letter-spacing:.12em;color:var(--g)}
@media (max-width:700px){.sim .eat{margin-left:0}}
.sim .wzlater{width:100%;min-height:64px;border-style:dashed}
.sim .wzc .wzd{margin-top:4px;font-size:11.5px;color:#8c8473}
.sim .addb.rad{width:calc(100% - 95px);margin:6px 0 0 95px;min-height:50px;font-size:13.5px}
.sim .seg.smd{margin:0 0 4px}.sim .seg.smd button{font-size:13px;min-height:42px}
@media (max-width:700px){.sim .addb.rad{width:calc(100% - 75px);margin-left:75px}}
.sim .wzlong{grid-column:1/-1;min-height:72px}
.sim .wzlg{display:flex;align-items:center;justify-content:space-between;gap:12px;margin:16px 0 0;padding:14px 16px;border:1px solid var(--g2)}
.sim .wzlg label{font-size:13px;letter-spacing:.2em;color:var(--kami2)}
.sim .wzlg div{display:flex;align-items:center;gap:8px}
.sim .wzlg button{width:40px;height:40px;border-radius:50%;border:1px solid var(--g2);background:none;color:var(--g);font-size:18px;cursor:pointer}.sim .wzlg button:disabled{opacity:.25}
.sim .wzlg input{width:56px;height:44px;text-align:center;font:400 22px/1 "Cormorant Garamond",serif;color:var(--kami);background:transparent;border:1px solid var(--g2);border-radius:0;-moz-appearance:textfield}
.sim .wzlg input::-webkit-inner-spin-button{-webkit-appearance:none}
.sim .wzlg span{font-size:13px;color:var(--kami2);white-space:nowrap}
@media (prefers-reduced-motion:reduce){.sim *{animation:none!important;transition:none!important}}
</style>'''
    js = r'''<script>{const D=__DATA__,box=document.getElementById("simbox"),
S={date:"",days:1,ppl:2,kid:0,inf:0,plan:2,dc:"kappo",room:"",f:{},cons:false,fst:"",rest:{},arr:null,arrO:false,ci:null,ciO:false,bft:null,bfO:false,dnt:null,dnO:false,spO:null,spD:0,spT:null,spS:null,day:0,items:{},open:false,cat:"x",fresh:null,sheet:null,step:0,sel:{x:[],s:[]},dv:0,mv:0,dlong:0,lg:4};
const S0=JSON.stringify(S),SV=()=>{try{const o=Object.assign({},S,{sheet:null,cal:false,fst:"",cons:false,fresh:null,f:{},rz:0});localStorage.setItem("mh-sim",JSON.stringify({t:Date.now(),s:o}))}catch(e){}};
const hm=m=>(m=Math.round(m),Math.floor(m/60)+":"+String(m%60).padStart(2,"0")),E=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c])),Y=n=>"¥"+n.toLocaleString();
const LG="__LG__";/*NT*/__I18N__/*TN*/
const N=()=>S.days===0?1:S.days+1,B=15,r15=m=>Math.ceil(m/15)*15;
const dlabel=d=>{if(!S.date)return"";const t=new Date(S.date+"T00:00:00");t.setDate(t.getDate()+d);return MD(t.getMonth()+1,t.getDate(),t.getDay())};
const MK={s:"観",o:"湯",a:"遊",e:"食",f:"遠"},dur=(m,b)=>DUR(m,b),dname=d=>N()>1?DAYN(d):"";
const PA=it=>it&&it.k[0]==="x"&&it.a!=null?Math.min(it.a,S.ppl):S.ppl,PC=it=>it&&it.k[0]==="x"&&it.c!=null?Math.min(it.c,S.kid):S.kid,PT=()=>S.ppl+S.kid;
const PAK=k=>S.pa&&S.pa[k]&&S.pa[k].a!=null?Math.min(S.pa[k].a,S.ppl):S.ppl,PCK=k=>S.pa&&S.pa[k]&&S.pa[k].c!=null?Math.min(S.pa[k].c,S.kid):S.kid;
const exAd=(e,a)=>(e.g4&&a>=4?e.g4:e.p),exCost=(e,a,c)=>exAd(e,a)*a+(c&&e.c?e.c*c:0);
const who=(a,c)=>WHO(a,c);
const exNote=(e,a,c)=>[a?WHO(a,0)+" "+Y(exAd(e,a)*a):"",c?(e.c?WHO(0,c)+" "+Y(e.c*c):"子どもの料金はお問い合わせください"):""].filter(Boolean).join("・");
const PLN=(sh)=>S.ml?"お食事はあとで決める":PL[S.plan]+(DN()?"（"+(S.dc==="sushi"?(sh?"鮨割烹":"鮨割烹コース"):(sh?"割烹":"割烹コース"))+"）":""),BF=()=>S.plan===1||S.plan===2,DN=()=>S.plan===2||S.plan===3,PL=["素泊まり","朝食付き","朝夕2食付き","夕食付き"];
const BFT=()=>S.bft!=null?S.bft:480,DNT=()=>S.dnt!=null?S.dnt:1110,HS=(a,b)=>{const r=[];for(let x=a;x<=b;x+=.5)r.push(x);return r},A=()=>S.arr==null?13:S.arr,CI=()=>Math.min(Math.max(S.ci!=null?Math.min(S.ci,20):15,S.arr!=null?S.arr:0),Math.max(20,S.arr!=null?S.arr:0));
/* 2026-12-18 施設長: 無料は金曜日の朝6時半の回だけ。日にちが未定の間は金曜日として扱う */const tfree=(e,d)=>e.k==="takigyo"&&S.days>0&&d>0&&(!S.date||new Date(dAdd(S.date,d)+"T00:00:00").getDay()===5);
function info(k,d,it){if(k[0]==="x"){const e=D.ex[+k.slice(1)],f=tfree(e,d),fri=!S.date||new Date(dAdd(S.date,d)+"T00:00:00").getDay()===5,a=it?PA(it):S.ppl,c=it?PC(it):S.kid;return{n:e.n,th:e.i,dur:e.m,ex:e,tf:f,a:a,c:c,
  note:t=>f&&t===390?who(a,c)+"・ご宿泊の方は、金曜日の朝6時半の回が無料（前日までにお知らせください）":(f?"朝6時半以外の時間はご相談ください・":"")+dur(e.m)+"・"+who(a,c)+(c&&!e.c?"（子どもの料金はお問い合わせください）":""),yen:t=>f&&t===390?0:exCost(e,a,c)}}
 const s=D.sp[+k.slice(1)],st=it&&it.st?it.st:(s.c==="f"?120:60);return{n:s.n,mk:MK[s.c],dur:s.m*2+st,sp:s,note:t=>"行き約"+s.m+"分・現地で約"+st+"分・帰り約"+s.m+"分（鳴鳳堂に戻るのは"+hm(t+s.m*2+st)+"ごろ）"}}
function base(d){const n=N(),stay=S.days>0,first=d===0,last=d===n-1,fx=[];
 if(first&&stay)fx.push({s:A()*60-(S.arr==null?1:0),e:A()*60-(S.arr==null?1:0),n:"ご到着",note:"フロントで受付をします",mk:"着",arrv:1});
 if(stay&&first){const ci=CI()*60;fx.push({s:ci,e:ci,n:"チェックイン",note:"フロントで受付をして、一棟貸しの宿泊棟へ",mk:"宿",civ:1})}
 if(stay&&!first&&BF())fx.push({s:BFT(),e:BFT()+60,n:"朝食",note:"料亭で和朝食",mk:"食",ml:"bf"});
 if(stay&&!last&&!DN()){const e=S.din!=null&&S.din>=0?D.eat[S.din]:null;fx.push({s:DNT(),e:DNT()+90,ml:"dn",n:e?"夕食　"+e.n:"夕食（周辺のお店）",note:e?e.g+"・鳴鳳堂から車で約"+e.m+"分"+(e.rv?"。ご予約をお手伝いします":""):"お店は、あとで決められます。和食と焼肉（あか牛）のお店は、ご予約をお手伝いします",mk:"食",eat:1})}
 if(stay&&!last&&DN())fx.push({s:DNT(),e:DNT()+90,ml:"dn",n:"夕食",note:"料亭 鳴鳳堂・"+(S.dc==="sushi"?"鮨割烹コース":"割烹コース"),mk:"食"});
 if(stay&&last)fx.push({s:660,e:660,n:"チェックアウト",note:"体験はチェックアウトの後にもご参加いただけます",mk:"発"});
 if(last&&DEP()){const q=DEP(),lv=DLV();fx.push({s:lv,e:lv,n:"鳴鳳堂を出発",note:q.pl+"まで車で約"+(q.go===60?"1時間":q.go+"分"),mk:"発",dep:1},{s:q.t-q.pre,e:q.t-q.pre,n:q.pl+"に到着",note:q.why,mk:"着"},{s:q.t,e:q.t,n:q.ev,note:q.n,mk:"便"})}
 return fx.map(f=>Object.assign({fx:1},f))}
const AVU="https://script.google.com/macros/s/AKfycbyf_l1GhCEWzos8WUFgHb-3mFVxo9lQKiyaDvfPSY2wMGqXRO5jRWWhVC3pPd8EB_m8/exec";let AV0=null,AV=null,AVK="";
const dAdd=(ds,n)=>{const t=new Date(ds+"T12:00:00");t.setDate(t.getDate()+n);return t.getFullYear()+"-"+String(t.getMonth()+1).padStart(2,"0")+"-"+String(t.getDate()).padStart(2,"0")};
function avGet(q,cb){try{fetch(AVU+q).then(r=>r.json()).then(j=>{if(j&&j.ok)cb(j)}).catch(()=>{})}catch(e){}}
function avLoad(){if(!AV0&&!avLoad.b&&STEPS()[S.step]!=="when"){avLoad.b=1;avGet("",j=>{AV0=j;keep(()=>{})})}if(!S.date){AV=null;AVK="";return}const k=S.date+"|"+S.days;if(AVK===k)return;AVK=k;if(AVC.ok&&AV0&&AVC.rooms[dAdd(S.date,Math.max(S.days,1))])AV={ok:true,rooms:AVC.rooms,exp:AVC.exp||{},rank:AVC.rank||{},rates:AV0.rates};avGet("?from="+S.date+"&to="+dAdd(S.date,Math.max(S.days,1)),j=>{if(AVK===k){AV=j;keep(()=>{})}})}
const AVC={rooms:{},m:{}};
function avMonth(y,m){const k=y+"-"+m;if(AVC.m[k])return;AVC.m[k]=1;AVC.m[(m===11?y+1:y)+"-"+((m+1)%12)]=1;if(!AVC.t0){AVC.t0=Date.now();setTimeout(()=>{if(!AVC.ok)keep(()=>{})},15500)}const t=new Date();t.setHours(12,0,0,0);let f=new Date(y,m,1,12);if(f<t)f=t;const ld=new Date(y,m+1,0,12);if(ld<t)return;
 const iso=x=>x.getFullYear()+"-"+String(x.getMonth()+1).padStart(2,"0")+"-"+String(x.getDate()).padStart(2,"0");
 avGet("?from="+iso(f)+"&to="+dAdd(iso(ld),45),j=>{Object.assign(AVC.rooms,j.rooms);AVC.exp=Object.assign(AVC.exp||{},j.exp||{});AVC.rank=Object.assign(AVC.rank||{},j.rank||{});if(!AV0&&j.rates)AV0=j;for(let x=new Date(f);x<=new Date(ld.getTime()+45*864e5);x.setDate(x.getDate()+1)){const ds=iso(x);if(!j.rooms[ds])AVC.rooms[ds]=AVC.rooms[ds]||{};}AVC.ok=1;if(!S.sheet)keep(()=>{})})}
const rangeOpen=(ds,n)=>{const tot=S.ppl+S.kid;let known=true;const ok=D.rooms.some(r=>{if(tot>r.max)return false;for(let i=0;i<n;i++){const x=AVC.rooms[dAdd(ds,i)];if(!x){known=false;return true}if(x[r.k])return false}return true});return ok||!known};
const dayOpen=ds=>{if(!S.days)return true;const tot=S.ppl+S.kid;let known=true;const ok=D.rooms.some(r=>{if(tot>r.max)return false;for(let i=0;i<S.days;i++){const x=AVC.rooms[dAdd(ds,i)];if(!x){known=false;return true}if(x[r.k])return false}return true});return ok||!known};
const roomFull=rk=>{if(!AV||!S.date||!S.days)return false;for(let i=0;i<S.days;i++){const r=AV.rooms[dAdd(S.date,i)];if(r&&r[rk])return true}return false};
const expBusy=(d,s,e)=>{if(!AV||!S.date)return false;const L=AV.exp[dAdd(S.date,d)]||[];return L.some(([st,du])=>st<0||(st<e&&s<st+du))};
const RK=/*NT*/["素泊まり","朝食付き","2食付き","夕食付き","2食付き(VIPコース)"]/*TN*/,MPK=(p,c)=>p===0?RK[0]:p===1?RK[1]:p===3?RK[3]:(c==="sushi"?RK[4]:RK[2]),RPL=()=>MPK(S.plan,S.dc);
// 2026-12-14 施設長の了承(点検の4): 棟・お食事の選択肢ごとに、宿泊の目安(大人の人数×泊数)を出す
function stayFor(room,pk){const src=AV||AV0;if(!src||!room||!S.days||S.ppl>6)return 0;const arr=src.rates[room+"|"+pk];if(!arr)return 0;let amt=0;for(let i=0;i<S.days;i++){const rk=S.date&&AV?(AV.rank[dAdd(S.date,i)]||1):1,pp=arr[(rk-1)*6+Math.min(S.ppl,6)-1];if(!pp)return 0;amt+=pp*S.ppl}return amt}
const PNOTE=()=>PNT(S.ppl,S.days,!!S.date);
function stayCalc(){const src=AV||AV0;if(!src||!S.room||!S.days)return null;const arr=src.rates[S.room+"|"+RPL()];if(!arr||S.ppl>6)return{ng:1};let amt=0,ng=0;
 for(let i=0;i<S.days;i++){const rk=S.date&&AV?(AV.rank[dAdd(S.date,i)]||1):1,pp=arr[(rk-1)*6+Math.min(S.ppl,6)-1];if(!pp)ng=1;amt+=pp*S.ppl}return ng?{ng:1}:{amt:amt}}
const PAIRS=/*NT*/[["阿蘇山 中岳火口","草千里ヶ浜",10],["大観峰","押戸石の丘",25]]/*TN*/,PAIRM=(a,b)=>{const p=PAIRS.find(p=>(p[0]===a&&p[1]===b)||(p[1]===a&&p[0]===b));return p?p[2]:0},PAIRK=k=>{if(k[0]!=="s")return null;const n=D.sp[+k.slice(1)].nj,p=PAIRS.find(p=>p[0]===n||p[1]===n);if(!p)return null;const o=p[0]===n?p[1]:p[0],i=D.sp.findIndex(x=>x.nj===o);return i<0?null:"s"+i};
function lay(d){const n=N(),fx=base(d),items=S.rest[d]?[]:(S.items[d]||[]),out=[],bl=fx.filter(f=>f.e>f.s||f.civ||f.n==="チェックアウト"||f.dep).map(f=>({s:f.s,e:f.civ?f.s+15:f.dep?1440:f.e}));
 const add=(I,it,ix,t)=>{const o={s:t,e:t+I.dur,n:I.n,th:I.th,mk:I.mk,note:I.note(t),ix:ix,free:I.tf&&t===390,auto:it.at==null&&!I.tf,yen:I.yen?I.yen(t):0,ex:!!I.ex,pn:I.ex?I.a+I.c:PT(),part:I.ex&&I.a+I.c<PT()};o.sp=I.sp;o.k=it.k;if(I.ex&&expBusy(d,t,t+I.dur))o.ys=1;const b={s:t,e:t+I.dur,it:1};o._b=b;out.push(o);bl.push(b);return o};
 items.forEach((it,ix)=>{const I=info(it.k,d,it),at=I.tf&&it.at===420?390:it.at!=null?it.at:(I.tf?390:null);if(at!=null)add(I,it,ix,at)});
 let cur=S.days===0?600:d===0?Math.max(A()*60,CI()*60+15)+B:(BF()?BFT()+60:480);
 let ord=items.map((it,ix)=>({it,ix}));if(S.days>0&&d===n-1&&!(S.mo&&S.mo[d]))ord=ord.filter(o=>o.it.k[0]==="x").concat(ord.filter(o=>o.it.k[0]!=="x"));
 let pv=null;
 ord.forEach(({it,ix})=>{let I=info(it.k,d,it);if(it.at!=null||I.tf){pv=null;return}let t=r15(cur),pm=pv&&I.sp&&pv.sp?PAIRM(pv.sp.nj,I.sp.nj):0;
  if(pm){const st=I.dur-2*I.sp.m,pst=pv.e-pv.s-2*pv.sp.m;pv.e-=pv.sp.m;pv._b.e=pv.e;pv.pair=1;pv.note="行き約"+pv.sp.m+"分・現地で約"+pst+"分・そのまま"+I.sp.n+"へ（車で約"+pm+"分）";
   I=Object.assign({},I,{dur:pm+st+I.sp.m,note:x=>pv.n+"から車で約"+pm+"分・現地で約"+st+"分・帰り約"+I.sp.m+"分（鳴鳳堂に戻るのは"+hm(x+pm+st+I.sp.m)+"ごろ）"});t=pv.e}
  for(let g=0;g<60;g++){const h=bl.find(b=>b!==(pm?pv._b:null)&&t<b.e+B&&t+I.dur>b.s-B);if(!h)break;t=r15(h.e+B)}
  if(I.ex&&I.ex.ts&&!pm){const ok=u=>u>=r15(cur)&&u+I.dur<=1260&&!(S.days>0&&d===0&&u>Math.max(1020,r15(cur)))&&!bl.some(b=>u<b.e+B&&u+I.dur>b.s-B);const c1=I.ex.ts.filter(ok);const c2=c1.filter(u=>!expBusy(d,u,u+I.dur));if(c1.length)t=(c2[0]??c1[0]);else{t=r15(cur);add(I,it,ix,t).nofit=1;pv=null;return}}
  else if(I.ex&&expBusy(d,t,t+I.dur)){let u=t;for(let g=0;g<40;g++){u+=30;if(u+I.dur>1260)break;if(bl.some(b=>u<b.e+B&&u+I.dur>b.s-B))continue;if(!expBusy(d,u,u+I.dur)){t=u;break}}}
  if(t+I.dur>1260){t=r15(cur);add(I,it,ix,t).nofit=1;pv=null;return}
  pv=add(I,it,ix,t);cur=t+I.dur+B});
 if(S.rest[d]){const stay=S.days>0,ci=fx.find(f=>f.n==="チェックイン"),st=d===0?(ci?ci.s:A()*60):(stay&&BF()?BFT()+60:480),en=stay&&d<n-1?DNT():(stay?660:1020);
  if(en>st)out.push({s:st,e:en,n:"のんびり過ごす",note:"予定は決めずに。お部屋でくつろいだり、敷地を散歩したり、気の向くままにお過ごしください。",mk:"憩",rest:1,ix:-1})}
 if(S.days===0&&out.length){const f0=Math.min(...out.map(o=>o.s))-B;fx.push({fx:1,s:f0,e:f0,n:"ご到着・受付",note:"体験の15分前までにフロントへお越しください",mk:"着"})}
 const all=out.concat(fx).sort((a,b)=>a.s-b.s||(a.arrv?-1:b.arrv?1:0)||(a.fx?-1:1)),sev=[],tig=[],seq=all.filter(a=>(a.e>a.s||a.civ)&&!a.nofit&&!a.rest).map(a=>a.civ?Object.assign({},a,{e:a.s+15}):a);
 out.filter(o=>o.nofit).forEach(o=>sev.push("「"+o.n+"」（"+dur(o.e-o.s)+"）を入れる時間が足りません。ほかの日にするか、予定を減らしてください。"));
 const P=PT(),sep=(a,b)=>a.ex&&b.ex&&a.pn+b.pn<=P;seq.forEach(a=>{if(a.fx)a.pn=P});
 for(let i=0;i<seq.length;i++)for(let j=i+1;j<seq.length;j++){const a=seq[i],b=seq[j];if(a.fx&&b.fx)continue;
  if(b.s<a.e&&a.s<b.e){if(sep(a,b)){a.par=b.par=1}else sev.push("「"+a.n+"」と「"+b.n+"」の時間が重なっています。")}
  else{const [x,y]=a.e<=b.s?[a,b]:[b,a];if(y.s-x.e<B&&!x.civ&&!x.pair&&!(x.free&&y.n==="朝食")&&!sep(x,y))tig.push("「"+x.n+"」のあと「"+y.n+"」まで、移動や着替えの時間がほとんどありません。")}}
 if(S.days>0&&d===0&&n>1&&DN()&&CI()*60>DNT())tig.push("チェックイン（"+hm(CI()*60)+"）が、夕食（"+hm(DNT())+"）より後になっています。夕食の時刻を変えてください。");
 if(S.days>0&&d===0&&S.arr!=null&&out.some(o=>o.s<S.arr*60))sev.push("ご到着（"+hm(S.arr*60)+"）より前の予定があります。");
 if(d===n-1&&DLV()!=null&&out.some(o=>!o.nofit&&o.e>DLV()-B))sev.push("鳴鳳堂を出発する時刻（"+hm(DLV())+"）までに終わらない予定があります。");
 if(seq.some(a=>!a.civ&&a.e>1260))sev.push("21時を過ぎる予定があります。");
 if(d===n-1&&out.length&&Math.max(...out.map(o=>o.e))>1020)tig.push("お帰りの日です。予定が夕方まで続くので、帰りの移動時間もお考えください。");
 return{all,out,sev,tig,lv:sev.length?2:tig.length?1:(out.length||S.rest[d]?0:-1)}}
function slots(k,d){const sh=S.sheet||{},I=info(k,d,{k:k,a:sh.a,c:sh.c}),pn=I.ex?I.a+I.c:PT(),P=PT(),L=lay(d),bl=L.all.filter(a=>a.e>a.s&&!a.rest&&!(sh.edit!=null&&d===S.day&&!a.fx&&a.ix===sh.edit)),r=[];
 const TS=I.ex?(I.tf?[390]:[]).concat(I.ex.ts):null;for(let t=S.days===0?540:(I.tf?390:420);t<=(S.days===0?1020:1200);t+=30){if(TS&&!TS.includes(t))continue;let st="";if(S.days>0&&d===0&&S.arr!=null&&t<S.arr*60)continue;
  for(const b of bl){const ok=I.ex&&b.ex&&!b.fx&&(b.pn||P)+pn<=P;if(t<b.e&&t+I.dur>b.s){if(ok){st=st||"par";continue}st="ng";break}if(!ok&&t<b.e+B&&t+I.dur>b.s-B&&st!=="par")st="tg"}if(!st&&I.ex&&expBusy(d,t,t+I.dur))st="ys";r.push([t,st])}return r}
// 2026-12-14 施設長の指示: 体験の時刻はお客様が自由に選ぶ(決まった回に限らない)。できるかどうかはスタッフがリクエストを見て判断する
function stOne(k,d,t){const sh=S.sheet||{},I=info(k,d,{k:k,a:sh.a,c:sh.c}),pn=I.ex?I.a+I.c:PT(),P=PT(),L=lay(d),bl=L.all.filter(a=>a.e>a.s&&!a.rest&&!(sh.edit!=null&&d===S.day&&!a.fx&&a.ix===sh.edit));let st="";if(S.days>0&&d===0&&S.arr!=null&&t<S.arr*60)return"pre";
 for(const b of bl){const ok=I.ex&&b.ex&&!b.fx&&(b.pn||P)+pn<=P;if(t<b.e&&t+I.dur>b.s){if(ok){st=st||"par";continue}st="ng";break}if(!ok&&t<b.e+B&&t+I.dur>b.s-B&&st!=="par")st="tg"}if(!st&&I.ex&&expBusy(d,t,t+I.dur))st="ys";return st}
const LV=["ゆとりのある日程です","ややタイトな日程です","かなりタイトな日程です"];
const seg=(id,v,list)=>'<div class="seg" role="group">'+list.map(([x,l])=>'<button type="button" data-seg="'+id+'" data-v="'+x+'" aria-pressed="'+(x===v)+'">'+l+'</button>').join("")+'</div>';
const stp=(id,l,sub,min,max)=>'<div class="stp"><span>'+l+(sub?'<small>'+sub+'</small>':'')+'</span><div><button type="button" data-st="'+id+'" data-v="-1" aria-label="'+l+'を減らす"'+(S[id]<=min?" disabled":"")+'>−</button><output>'+S[id]+'</output><button type="button" data-st="'+id+'" data-v="1" aria-label="'+l+'を増やす"'+(S[id]>=max?" disabled":"")+'>＋</button></div></div>';
function sheet(){const sh=S.sheet,d=sh.md!=null?sh.md:S.day,I=info(sh.k,d,{k:sh.k,a:sh.a,c:sh.c}),at=sh.at,sl=slots(sh.k,d);
 const pv=at==="auto"?"空いている時間に自動で入れます":hm(at)+"〜"+hm(at+I.dur)+(I.sp?"（鳴鳳堂に戻るのは"+hm(at+I.dur)+"ごろ）":"");
 const cur=I.ex?(at==null||at==="auto"?null:[at,stOne(sh.k,d,at)]):sl.find(x=>x[0]===at),wn=cur&&cur[1]==="par"?"同じ時間に、別の方がほかの体験をする形になります。":cur&&cur[1]==="ng"?"この時刻は、ほかの予定と重なります。":cur&&cur[1]==="tg"?"前後の予定との間がほとんどなく、タイトになります。":cur&&cur[1]==="pre"?"ご到着より前の時刻です。":cur&&cur[1]==="ys"?"この時間は、ほかのご予約が入っています。ご希望の場合はご相談ください。":"";
 return'<div class="sbg" data-close></div><div class="sheet" role="dialog" aria-modal="true" aria-label="'+E(I.n)+'の時刻を選ぶ"><div class="shd">'+(I.th?'<i class="th" style="background-image:url('+I.th+')"></i>':'<i class="mk">'+I.mk+'</i>')+'<div><b>'+E(I.n)+'</b><small>'+(I.sp?"往復と現地で約"+dur(I.dur,1):dur(I.dur))+'</small></div><button type="button" class="x" data-close aria-label="閉じる">×</button></div>'+
  (I.ex?'<p class="sq">どなたが参加しますか？</p><div class="ppl sppl">'+[["a","大人",S.ppl],["c","子ども（小学生）",S.kid]].filter(x=>x[2]>0).map(([id,l,mx])=>{const v=id==="a"?I.a:I.c,tot=I.a+I.c;return'<div class="stp"><span>'+l+'</span><div><button type="button" data-sp="'+id+'" data-v="-1" aria-label="'+l+'を減らす"'+(v<=0||tot<=1?" disabled":"")+'>−</button><output>'+v+'</output><button type="button" data-sp="'+id+'" data-v="1" aria-label="'+l+'を増やす"'+(v>=mx?" disabled":"")+'>＋</button></div></div>'}).join("")+'<p class="sppn">'+(I.tf&&at===390?"金曜日の朝6時半の滝行は無料です":"料金の目安："+(Y(exCost(I.ex,I.a,I.c))))+'</p></div>':'')+(N()>1?'<p class="sq">どの日に入れますか？</p><div class="seg smd">'+Array.from({length:N()},(_,x)=>'<button type="button" data-md="'+x+'" aria-pressed="'+((sh.md!=null?sh.md:d)===x)+'">'+DAYN(x)+'</button>').join("")+'</div>':'')+'<p class="sq">'+(dname(d)?dname(d)+"の、":"")+'何時から？</p>'+(I.ex?'<div class="slots"><button type="button" class="auto" data-slot="auto" aria-pressed="'+(at==="auto")+'">おまかせ<small>空いている時間に入れます</small></button>'+(I.tf?'<button type="button" data-slot="420" aria-pressed="'+(at===420)+'">7:00<small>無料</small></button>':'')+'</div><p class="sxn">お好きな時刻を選べます。ご希望の時刻でご用意できるかは、スタッフが確かめてご連絡します。</p>'+wheel("ex",0):'<div class="slots"><button type="button" class="auto" data-slot="auto" aria-pressed="'+(at==="auto")+'">おまかせ<small>空いている時間に入れます</small></button>'+
  sl.map(([t,st])=>'<button type="button" class="'+st+'" data-slot="'+t+'" aria-pressed="'+(at===t)+'">'+hm(t)+'<small>'+(st==="par"?"別の方と同時":st==="ng"?"重なる":st==="tg"?"タイト":st==="pre"?"到着前":st==="ys"?"要相談":(I.tf&&t===390?"無料":"&nbsp;"))+'</small></button>').join("")+'</div>')+
  '<p class="spv">'+pv+'</p>'+(wn?'<p class="swn">'+wn+'</p>':'')+'<button type="button" class="sok" data-ok>'+(sh.edit!=null?"この時刻に変える":(dname(d)?dname(d)+"に":"")+"加える")+'</button></div>'}
function bookUrl(){const rm=D.rooms.find(r=>r.k===S.room),cd=S.plan===0?"L2979881":S.plan===1?"L2978694":S.plan===3?"L2979885":(S.dc==="sushi"?"L3186367":"L2979886");let y="",m="",dd="";if(S.date){[y,m,dd]=S.date.split("-");m=+m;dd=+dd}
 return"https://www.hpdsp.net/meihodo/hw/hwp3200/hww3201init.do?stayYear="+y+"&stayMonth="+m+"&stayDay="+dd+"&roomCount=1&dateUndecided="+(S.date?0:1)+"&stayCount="+S.days+"&adultNum="+S.ppl+"&roomCrack=200000&yadNo=309467&screenId=HWW3101&planCd="+cd+"&roomTypeCd="+rm.rt}
function planText(){const n=N(),rm=S.room?D.rooms.find(r=>r.k===S.room):null;let t="【旅のしおり】\n";
 t+="ご到着の日："+(S.date?YD(S.date.slice(0,4),dlabel(0)):"未定")+(S.arr!=null?"　"+hm(S.arr*60)+"ごろ":"")+(S.days?"　チェックイン "+hm(CI()*60)+"ごろ":"")+"\n";
 t+="ご滞在："+(S.days?ND(S.days):"日帰り")+"\n人数："+WHO(S.ppl,S.kid,S.inf,1)+"\n";
 if(S.days)t+="お泊まりの棟："+(rm?rm.n:"未定")+"\nお食事："+PLN()+"\n"+(DN()?"":"夕食："+(S.din>=0?D.eat[S.din].n+"（"+D.eat[S.din].g+"）":"周辺のお店（あとで決める）")+"\n");
 for(let d=0;d<n;d++){const L=lay(d);t+="\n■ "+(n>1?DAYN(d):"当日")+(dlabel(d)?" "+dlabel(d):"")+(L.lv>0?"（"+LV[L.lv]+"）":"")+"\n";L.all.forEach(a=>{const it=a.fx||a.rest?null:(S.items[d]||[])[a.ix];t+="　"+(a.arrv&&S.arr==null?"時刻未定":hm(a.s)+(a.e>a.s?"〜"+hm(a.e):""))+"　"+a.n+(it&&it.k[0]==="x"&&a.part?"（"+who(PA(it),PC(it))+"）":"")+(a.auto?"（時刻おまかせ）":"")+(a.ys?"（要相談）":"")+"\n"})}
 if(S.days&&S.sel.s.some(k=>!spIn(k)))t+="\n■ 気になる場所（予定表には入れていません）\n"+S.sel.s.filter(k=>!spIn(k)).map(k=>{const p=D.sp[+k.slice(1)];return"　"+p.n+"（鳴鳳堂から車で片道約"+p.m+"分）"}).join("\n")+"\n";
 return t}
function late(){if(!S.date)return 0;const[y,m,d]=S.date.split("-").map(Number),lim=new Date(y,m-1,d-3,9,0);return new Date()>=lim}
function asoUrl(i,d){const x=D.ex[i];if(!x.av)return D.aso;let q="";if(S.date){const t=new Date(dAdd(S.date,d||0)+"T00:00");q="?year="+t.getFullYear()+"&month="+(t.getMonth()+1)}return"https://www.asoview.com/channel/activities/ja/meihodo/offices/4369/courses/"+x.av+"/calendars"+q}
function done(){return '<div class="sdn" id="sdn"><p class="sdnh">リクエストを受け付けました</p><p class="sdnn">受付番号　<b>'+E(S.rnoDone||"")+'</b></p><p class="sdnl">ただいま、スタッフがこの旅のしおりの内容でご用意できるかを確かめています。<br><b>この時点では、ご予約はまだ確定していません。</b></p><ol class="sdns"><li class="on"><b>リクエストの受付</b><span>済み</span></li><li class="now"><b>スタッフが確認</b><span>いま、ここです。お部屋と体験の空きを確かめています</span></li><li><b>メールでご連絡</b><span>ご用意できる場合：お支払い用のリンクをお送りします<br>一部が難しい場合：代わりの内容をご相談します<br>ご用意できない場合：その旨をお知らせします</span></li><li><b>お支払い</b><span>リンクからカードでお支払いください（3日以内）。期限を過ぎた場合は、押さえを解除します</span></li><li><b>ご予約の確定</b><span>お支払いが済むと、ご予約が確定します。予約番号をメールでお知らせします</span></li></ol><p class="sdnf">メールは '+E(S.mailDone||"")+' にお送りします。届かない場合は、迷惑メールのフォルダもご確認ください。お急ぎの場合は、お電話（0967-24-5090）で受付番号をお伝えください。</p><p class="sdnb"><button type="button" class="sbk2" data-again>しおりを見直す</button></p></div>'}
function book(nx){const rm=S.room?D.rooms.find(r=>r.k===S.room):null,xm={};Object.keys(S.items).filter(d=>!S.rest[d]).sort((a,b)=>a-b).forEach(d=>(S.items[d]||[]).forEach(it=>{if(it.k[0]==="x"){const i=+it.k.slice(1);if(!(i in xm))xm[i]=+d}}));const xk=Object.keys(xm),f=S.f;
 let h='<div class="sbk"><h3>このしおりで予約する</h3>';if(S.fst==="ok")return h+done()+'</div>';
 // 2026-12-14 施設長の了承: 到着の3日前9時を過ぎた日程は、リクエストではなくお電話へ
 if(late())h+='<div class="sbm"><p class="sbmh">お電話でお問い合わせください</p><p class="sbml">ご到着の3日前を過ぎた日程は、空き状況の確認とご案内が間に合わない場合があるため、お電話でお問い合わせください。</p><p class="sbml tel"><a href="tel:0967245090">0967-24-5090</a></p><p class="sbml">お電話が難しい場合は、下のフォームからリクエストをお送りください。</p></div>';{ // 2026-12-14 施設長: 海外のお客様は電話できないため、3日前を過ぎてもリクエストは送れるようにする
 h+='<div class="sbm"><p class="sbm1"><b>送信しても、ご予約はまだ確定しません。料金もかかりません。</b><br>スタッフが空きを確かめてメールでご連絡し、カードでのお支払いで確定します。</p><details class="sbmd"><summary>リクエストの流れをくわしく見る</summary><ol class="sbms"><li><b>リクエストを送る</b><span>しおりの内容がそのまま鳴鳳堂に届きます。この時点では、ご予約は確定していません</span></li><li><b>スタッフが確認してメールでご連絡</b><span>この内容でご用意できるかを確かめて、お返事します。難しいものがある場合は、代わりの内容をご相談します</span></li><li><b>お支払いで確定</b><span>ご用意できる場合は、お支払い用のリンクをメールでお送りします。カードでのお支払いが済むと、ご予約が確定します。3日以内にお支払いがない場合は、お部屋と体験の押さえを解除します</span></li></ol></details>';
 h+='<div class="scf"><label>お名前<span>必須</span><input name="name" autocomplete="name" value="'+E(f.name||"")+'"></label><label>メールアドレス<span>必須</span><input name="email" type="email" autocomplete="email" inputmode="email" value="'+E(f.email||"")+'"></label><label>お電話（任意）<input name="tel" type="tel" autocomplete="tel" value="'+E(f.tel||"")+'"></label><label>ご質問・ご希望（任意）<textarea name="message" rows="3">'+E(f.message||"")+'</textarea></label><p class="scfn">日程・人数・棟・お食事・体験の時間は、自動で添えて送ります。</p><div class="canp"><b>宿泊のキャンセルについて</b>7日〜4日前：宿泊料金の30％／3日〜1日前：50％／当日・ご連絡のない場合：100％。リクエストを送るだけでは、料金はかかりません。<br><a href="faq.html#q6" data-leave>よくある質問で見る ›</a></div><button type="button" class="sok" data-send'+(S.fst==="sending"?" disabled":"")+'>'+(S.fst==="sending"?"送信しています…":"リクエストを送る")+'</button>'+(S.fst==="ng"?'<p class="scfs ng">送信できませんでした。お手数ですが、お電話（0967-24-5090）またはメールでご連絡ください。</p>':S.fst==="noname"?'<p class="scfs ng">お名前を入力してください。</p>':S.fst==="bad"?'<p class="scfs ng">メールアドレスを正しく入力してください（例：name@example.com）。ご予約のご案内をお送りするために必要です。</p>':'')+'</div></div>';}
 h+='<details class="sbself"><summary>ご自分で予約画面から予約する場合</summary><p class="sbsn">宿泊と体験は、それぞれ別の予約画面になります。</p><div class="sbks">';
 if(S.days&&rm&&late())h+='<div class="sbkc off"><b>宿泊を予約する</b><small>予約画面での受付は、ご到着の3日前の9時までです。この日程は、上の「リクエストを送る」かお電話（0967-24-5090）でお申し込みください。</small></div>';else if(S.days)h+=rm?'<a class="sbkc" href="'+bookUrl()+'" target="_blank" rel="noopener"><b>宿泊を予約する</b><small>'+E(rm.n)+'・'+PL[S.plan]+'のプランが、日にちと人数の入った状態で開きます。</small></a>':'<div class="sbkc off"><b>宿泊を予約する</b><small>上の「お泊まりの棟」を選ぶと進めます。</small></div>';
 h+=xk.length?'<div class="sbkc sbkx"><b>体験を予約する</b><small>体験ごとの予約画面（アソビュー）が開きます。日にち・時間・人数を選んでください。</small><span class="sbxl">'+xk.map(i=>'<a href="'+asoUrl(+i,xm[i])+'" target="_blank" rel="noopener">'+E(D.ex[+i].n)+'</a>').join("")+'</span></div>':'<a class="sbkc" href="'+D.aso+'" target="_blank" rel="noopener"><b>体験を予約する</b><small>体験の予約画面（アソビュー）が開きます。</small></a>';
 return h+'</div></details></div>'}
function priceLines(){const n=N(),rm=S.room?D.rooms.find(r=>r.k===S.room):null,L=[];
 if(S.days){const sc=stayCalc();L.push("・宿泊　"+(rm?rm.n:"棟は未定")+"・"+PLN()+"・"+WHO(S.ppl,S.kid)+"×"+NN(S.days)+(S.date?"（"+dlabel(0)+"から）":"")+"　"+(sc&&sc.amt?"¥"+sc.amt.toLocaleString():"要相談"))}
 for(let d=0;d<n;d++)(S.items[d]||[]).forEach(it=>{if(it.k[0]!=="x")return;const e=D.ex[+it.k.slice(1)];if(tfree(e,d)&&(it.at==null||it.at===390||it.at===420))return;const c=exCost(e,PA(it),PC(it));L.push("・体験　"+e.n+"（"+who(PA(it),PC(it))+(dlabel(d)?"・"+dlabel(d):"")+"）　"+(c?"¥"+c.toLocaleString():"要相談"))});
 return L.length?"【料金の目安（税込）】\n"+L.join("\n")+"\n\n":""}
function payItems(){const n=N(),rm=S.room?D.rooms.find(r=>r.k===S.room):null,L=[];
 if(S.days){const sc=stayCalc();L.push({name:"宿泊 "+(rm?rm.n:"棟は未定")+"・"+PLN()+"・"+WHO(S.ppl,S.kid)+"×"+NN(S.days)+(S.date?"（"+dlabel(0)+"から）":""),amount:sc&&sc.amt?sc.amt:0})}
 for(let d=0;d<n;d++)(S.items[d]||[]).forEach(it=>{if(it.k[0]!=="x")return;const e=D.ex[+it.k.slice(1)];if(tfree(e,d)&&(it.at==null||it.at===390||it.at===420))return;const L0=lay(d).all.find(a=>a.ix===(S.items[d]||[]).indexOf(it)&&!a.fx);L.push({name:"体験 "+e.n+"（"+who(PA(it),PC(it))+(dlabel(d)?"・"+dlabel(d):"")+(L0?" "+hm(L0.s):"")+"）",amount:exCost(e,PA(it),PC(it))||0})});
 return L}
// 2026-12-14 施設長の指示: スタッフへの知らせを旅のしおりの形にするため、日ごとの予定と料金も送る
function shioriData(){const n=N(),rm=S.room?D.rooms.find(r=>r.k===S.room):null,v=liveNums(),days=[];
 if(!S.quick)for(let d=0;d<n;d++){const L=lay(d);days.push({l:(n>1?DAYN2(d):"当日")+(dlabel(d)?" "+dlabel(d):""),r:L.all.filter(a=>!a.nofit).map(a=>[a.arrv&&S.arr==null?"未定":hm(a.s),a.e>a.s?hm(a.e):"",a.n,a.ex?(a.note||""):"",a.yen||0])})}
 return{roomName:rm?rm.n:"",arr:S.arr==null?"":hm(S.arr*60),stay:v.st||0,ex:v.ex||0,total:v.tot||0,days:days,spots:S.sel.s.map(k=>D.sp[+k.slice(1)].n)}}
function resNo(){const t=new Date(),z=v=>String(v).padStart(2,"0");return"HP"+t.getFullYear()+z(t.getMonth()+1)+z(t.getDate())+"-"+Math.random().toString(36).slice(2,6).toUpperCase()}
function miniShiori(Ls){const n=Ls.length,rm=S.room?D.rooms.find(r=>r.k===S.room):null,top=[S.days?ND(S.days):"",WHO(S.ppl,S.kid,S.inf),rm?rm.n:"",S.days?PLN(1):""].filter(Boolean).map(E).join("<i>・</i>");
 return'<div class="msh"><div class="msh1"><p class="mshl">鳴鳳堂　MEIHODO</p><p class="msht">旅のしおり</p><p class="mshw">'+top+'</p></div><div class="mshd'+(n>1?' two':'')+'">'+Ls.map((L,d)=>'<section><h5>'+(n>1?DAYN(d):"当日")+(dlabel(d)?'<small>'+dlabel(d)+'</small>':'')+'</h5><ul>'+L.all.map(a=>{const un=a.arrv&&S.arr==null;return'<li><time>'+(un?"—":hm(a.s))+'</time><span>'+E(a.n)+'</span></li>'}).join("")+'</ul></section>').join("")+'</div><p class="mshn">細かい時刻の変更は、下の予定表でできます。画像やPDFでの保存は、いちばん下からどうぞ。</p></div>'}
function shioriHTML(){const n=N();let h='<div class="pp"><p class="pl">鳴鳳堂　MEIHODO</p><h1>旅のしおり</h1><p class="pw">'+E(planText().split("\n").slice(1,6).filter(Boolean).join("　/　"))+'</p>';
 for(let d=0;d<n;d++){const L=lay(d);h+='<h2>'+(n>1?DAYN(d):"当日")+(dlabel(d)?"　"+dlabel(d):"")+'</h2><table>'+L.all.map(a=>{const un=a.arrv&&S.arr==null;return'<tr><td class="t">'+(un?"—":hm(a.s)+(a.e>a.s?"〜"+hm(a.e):""))+'</td><td><b>'+E(a.n)+(a.ys?'（要相談）':'')+'</b><br><small>'+E(un?"到着の時刻は未定です":a.note)+'</small></td></tr>'}).join("")+'</table>'+(L.lv>0?'<p class="pt">'+LV[L.lv]+'：'+L.sev.concat(L.tig).map(E).join(" ")+'</p>':'')}
  let ex=0;for(let d=0;d<n;d++)(S.items[d]||[]).forEach(it=>{if(it.k[0]==="x"){const e=D.ex[+it.k.slice(1)];if(!(tfree(e,d)&&(it.at==null||it.at===390||it.at===420)))ex+=exCost(e,PA(it),PC(it))}});const sc=S.days?stayCalc():null,sy=sc&&sc.amt?sc.amt:0;
 h+='<table class="pm">'+(S.days?'<tr><td class="t">宿泊の目安</td><td>'+(sy?"¥"+sy.toLocaleString():sc&&sc.ng?"要相談":"—")+'</td></tr>':'')+'<tr><td class="t">体験の料金</td><td>'+(ex?"¥"+ex.toLocaleString():"—")+'</td></tr>'+(S.days&&sy?'<tr><td class="t">合計の目安</td><td><b>¥'+(sy+ex).toLocaleString()+'</b></td></tr>':'')+'</table>';
 if(S.days&&S.sel.s.length)h+='<h2>気になる場所</h2><p class="pw">'+S.sel.s.map(k=>{const p=D.sp[+k.slice(1)];return E(p.n)+"（車で片道約"+p.m+"分）"}).join("　/　")+'</p>';
 return h+'<p class="pn">時刻・料金は税込の目安です。ご予約の状況により、ご希望に添えない場合があります。</p><p class="pc">鳴鳳堂　熊本県阿蘇市永草1943-28　TEL 0967-24-5090<br>meihodoliving@gmail.com　https://www.meihodo.com/</p></div>'}
function libs(cb){const need=[["html2canvas","https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"],["jspdf","https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"]].filter(([g])=>!window[g]);let k=need.length;if(!k)return cb();need.forEach(([g,u])=>{const sc=document.createElement("script");sc.src=u;sc.onload=()=>{if(!--k)cb()};sc.onerror=()=>toast("読み込めませんでした。通信の状態をご確認ください。");document.head.appendChild(sc)})}
function shioriSave(kind){const el=document.getElementById("sim-paper");if(!el)return;const bt=box.querySelectorAll(".shs button");bt.forEach(b=>b.disabled=true);
 libs(()=>{const cl=el.cloneNode(true);cl.removeAttribute("id");cl.style.cssText="position:fixed;left:-10000px;top:0;width:620px;max-height:none;overflow:visible;box-shadow:none";cl.classList.add("qa4");box.appendChild(cl);{const need=Math.round(cl.offsetWidth*1.4142);if(cl.offsetHeight<need){cl.style.minHeight=need+"px";cl.style.boxSizing="border-box"}}html2canvas(cl,{scale:2,backgroundColor:"#fbf9f4",useCORS:true}).then(cv=>{cl.remove();const done=()=>bt.forEach(b=>b.disabled=false),nm="旅のしおり_鳴鳳堂";
  const out=(blob,fn,type)=>{const f=new File([blob],fn,{type:type});if(navigator.canShare&&navigator.canShare({files:[f]})){navigator.share({files:[f],title:"旅のしおり"}).catch(()=>{}).finally(done)}else{const a=document.createElement("a");a.href=URL.createObjectURL(blob);a.download=fn;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},2000);done()}};
  const A=document.createElement("canvas");A.width=1654;A.height=2339;const g=A.getContext("2d");g.fillStyle="#fbf9f4";g.fillRect(0,0,A.width,A.height);
  const sc=Math.min(A.width/cv.width,A.height/cv.height),w=cv.width*sc,hh=cv.height*sc;g.imageSmoothingQuality="high";g.drawImage(cv,(A.width-w)/2,(A.height-hh)/2,w,hh);
  if(kind==="img"){A.toBlob(b=>out(b,nm+".png","image/png"),"image/png");return}
  const{jsPDF}=window.jspdf,pdf=new jsPDF({unit:"mm",format:"a4"});pdf.addImage(A.toDataURL("image/jpeg",0.92),"JPEG",0,0,210,297);
  out(pdf.output("blob"),nm+".pdf","application/pdf")}).catch(()=>{cl.remove();bt.forEach(b=>b.disabled=false);toast("保存できませんでした。もう一度お試しください。")})})}
function printIt(){const h=shioriHTML();
 let el=document.getElementById("simprint");if(!el){el=document.createElement("div");el.id="simprint";document.body.appendChild(el)}el.innerHTML=h;document.documentElement.classList.add("simp");
 const off=()=>{document.documentElement.classList.remove("simp");removeEventListener("afterprint",off)};addEventListener("afterprint",off);setTimeout(()=>print(),60)}
function cal(){const t=new Date();t.setHours(0,0,0,0);if(!S.cm){const b=S.date?new Date(S.date+"T00:00:00"):t;S.cm=[b.getFullYear(),b.getMonth()]}
 const [y,m]=S.cm;avMonth(y,m);const f=new Date(y,m,1),nd=new Date(y,m+1,0).getDate(),pad=f.getDay(),canPrev=new Date(y,m,1)>new Date(t.getFullYear(),t.getMonth(),1);
 const ld=!AVC.ok&&!(AVC.t0&&Date.now()-AVC.t0>15000);let h='<div class="cal'+(ld?' ld':'')+'" role="dialog" aria-label="ご到着の日を選ぶ"><div class="calh"><button type="button" data-cm="-1" aria-label="前の月"'+(canPrev?'':' disabled')+'>‹</button><b>'+YM(y,m+1)+'</b><button type="button" data-cm="1" aria-label="次の月">›</button></div><div class="calg">'+WKS.map((w,i)=>'<i class="w'+i+'">'+w+'</i>').join("");
 for(let i=0;i<pad;i++)h+='<span></span>';
 const ISO=x=>x.getFullYear()+"-"+String(x.getMonth()+1).padStart(2,"0")+"-"+String(x.getDate()).padStart(2,"0"),FD=x=>MDL(x.getMonth()+1,x.getDate(),x.getDay());
 const st=S.date?new Date(S.date+"T00:00:00"):null,en=st&&S.days&&!S.rp?new Date(st.getFullYear(),st.getMonth(),st.getDate()+S.days):null,eI=en?ISO(en):"";
 for(let d=1;d<=nd;d++){const dt=new Date(y,m,d),iso=ISO(dt),past=dt<t,isS=iso===S.date,isE=iso===eI,mid=st&&en&&dt>st&&dt<en,co=S.rp&&st&&dt>st,nn=co?Math.round((dt-st)/864e5):1,fl=!past&&!(S.date&&!S.rp&&S.days===0)&&(co?(nn>14||!rangeOpen(S.date,nn)):!rangeOpen(iso,1)),dis=past||(co&&fl);h+='<button type="button" class="w'+dt.getDay()+(isS?' sel':'')+(isE?' out':'')+(mid?' rng':'')+(en&&isS?' rs':'')+(+dt===+t?' td':'')+(fl?' fl':'')+'" data-day-pick="'+iso+'"'+(dis?' disabled':'')+(fl?' aria-label="'+d+'日 満室"':'')+'>'+d+(fl?'<small>満室</small>':'')+(isS&&(en||S.rp)?'<small>IN</small>':'')+(isE?'<small>OUT</small>':'')+'</button>'}
 return h+'</div>'+(st?'<p class="calr">'+(S.rp?'<span><small>チェックイン</small>'+FD(st)+'</span><i>→</i><span><small>チェックアウト</small>日を選んでください</span>':en?'<span><small>チェックイン</small>'+FD(st)+'</span><i>→</i><span><small>チェックアウト</small>'+FD(en)+'</span><em>'+ND(S.days)+'</em>':'<span><small>ご来館</small>'+FD(st)+'</span><em>日帰り</em>')+'</p>':'')+'<p class="caln">'+(ld?'空き状況を確かめています…（数秒かかります）':AVC.ok?'「満室」の日は、どの棟もご宿泊いただけません（日帰りの体験はお選びいただけます）。':'空き状況を確かめています…')+'</p></div>'}
// 2026-12-14 施設長の指示: 朝食・夕食の時刻はお客様が選ぶ(朝食7:00〜9:00、夕食17:30〜19:30、30分ごと)
function mealCard(a,d){const k=a.ml,open=k==="bf"?S.bfO===d:S.dnO===d;return'<li class="it fx arv"><time><b>'+hm(a.s)+'</b><span>〜'+hm(a.e)+'</span></time><i class="dt"></i><div class="cd"><i class="mk">食</i><div class="tx"><b>'+E(a.n)+'</b><small>'+E(a.note)+'</small><small>'+(k==="bf"?"朝食は7:00〜9:00の間で選べます":"夕食は17:30〜19:30の間で選べます")+'</small></div><div class="op"><button type="button" data-mlpick="'+k+'" data-dd="'+d+'" aria-label="'+E(a.n)+'の時刻を変える">時刻</button></div>'+(open?wheel(k,1):'')+'</div></li>'}
// 2026-12-14 施設長の指示: 気になる場所は、お客様が自分で日にち・出発の時刻・現地にいる時間を選んで予定に入れる(行き帰りの車の時間は自動で足す)
const SPST=[30,60,90,120,180];
function spBack(){const p=D.sp[+String(S.spO).slice(1)];if(!p||S.spT==null)return"";const st=S.spS||(p.c==="f"?120:60);return"鳴鳳堂に戻るのは"+hm(S.spT+p.m*2+st)+"ごろ"}
function spPanel(k){const p=D.sp[+k.slice(1)],n=N(),st=S.spS||(p.c==="f"?120:60);return'<div class="spp">'+(n>1?'<p class="sppq">何日目に行きますか？</p><div class="sppc">'+Array.from({length:n},(_,d)=>'<button type="button" data-spday="'+d+'" aria-pressed="'+(S.spD===d)+'">'+DAYN(d)+(dlabel(d)?'<small>'+dlabel(d)+'</small>':'')+'</button>').join("")+'</div>':'')+
 '<p class="sppq">現地にいる時間</p><div class="sppc">'+SPST.map(m=>'<button type="button" data-spst="'+m+'" aria-pressed="'+(st===m)+'">'+dur(m)+'</button>').join("")+'</div><p class="sppq">鳴鳳堂を出発する時刻</p>'+wheel("sp",0)+
 '<p class="sppn">行き約'+p.m+'分・現地で'+dur(st)+'・帰り約'+p.m+'分</p><button type="button" class="whok" data-spok'+(S.spT==null?' disabled':'')+'>予定に入れる</button><button type="button" class="wzsk" data-spcl>閉じる</button></div>'}
function spIn(k){for(let d=0;d<N();d++){const i=(S.items[d]||[]).findIndex(it=>it.k===k);if(i>=0)return{d:d,it:S.items[d][i]}}return null}
function arrCard(a){const un=S.arr==null,open=S.arrO;return'<li class="it fx arv'+(un?" un":"")+'"><time><b>'+(un?"—":hm(a.s))+'</b></time><i class="dt"></i><div class="cd"><i class="mk">着</i><div class="tx"><b>ご到着</b><small>'+(un?"到着の時刻は未定です。「時刻」で選べます。":"フロントで受付をします")+'</small>'+'</div>'+('<div class="op"><button type="button" data-arrpick aria-label="ご到着の時刻を変える">時刻</button></div>')+(open?wheel("arr",1):'')+'</div></li>'}
function depBox(){const q=DEP(),o=S.depO,m=S.dep&&S.dep.m||"air_d";return'<div class="depb"><div class="deph"><b>お帰りの便</b><button type="button" data-deppick>'+(q?"変える":"入れる")+'</button></div><p class="depn">'+(q?E(q.n)+'　'+hm(q.t)+' 発　→　鳴鳳堂を <b>'+hm(DLV())+'</b> までに出発':'飛行機や新幹線の時刻を入れると、空港や駅へ向かう時刻を予定に組み込みます。')+'</p>'+(o?'<div class="depm">'+Object.keys(DEPM).map(k=>'<button type="button" data-depm="'+k+'" aria-pressed="'+(m===k)+'">'+DEPM[k].n+'</button>').join("")+'</div><p class="depw">'+DEPM[m].why+'。'+DEPM[m].pl+'までは車で約'+(DEPM[m].go===60?"1時間":DEPM[m].go+"分")+'です。</p><p class="wzl">出発の時刻</p>'+wheel("dep",1)+(q?'<button type="button" class="wzsk" data-depclr>お帰りの便を外す</button>':''):'')+'</div>'}
function ciCard(a){const open=S.ciO;return'<li class="it fx arv"><time><b>'+hm(a.s)+'</b></time><i class="dt"></i><div class="cd"><i class="mk">宿</i><div class="tx"><b>チェックイン</b><small>フロントで受付をして、一棟貸しの宿泊棟へ（15:00〜20:00）</small>'+'</div><div class="op"><button type="button" data-cipick aria-label="チェックインの時刻を変える">時刻</button></div>'+(open?wheel("ci",1):'')+'</div></li>'}
// 2026-12-14 施設長の指示: 何泊かより、カレンダーでチェックイン日・チェックアウト日を選ぶのが先(日帰りは同じ日をもう一度)。日にち未定のときだけ泊数を聞く
// 2026-12-14 施設長の了承(点検の2): 「どこまで決めますか」「何時ごろ着きますか」の2問をなくす。到着の時刻は予定表で選べる
const STEPS=()=>{const w=["when"].concat(S.nodate?["days"]:[]);return S.days?w.concat(["ppl","room","meal"],DN()?[]:["dinner"],["exp","spot","res"]):w.concat(["ppl","exp","res"])};
const MEALS=[[2,"sushi","朝夕2食付き（鮨割烹）","夕食　鮨 割烹おまかせコース","目の前で鮨職人が一貫ずつ握ります。季節の小鉢・刺身・焼き物・揚げ物・蒸し物・鮨・デザート（1日1組）","朝食　和朝食","鮨あり"],
 [2,"kappo","朝夕2食付き（割烹）","夕食　割烹おまかせコース","季節の小鉢・刺身・焼き物・揚げ物・蒸し物・デザート","朝食　和朝食","鮨なし"],
 [3,"kappo","夕食付き","夕食　割烹おまかせコース","季節の小鉢・刺身・焼き物・揚げ物・蒸し物・デザート","朝食なし","鮨なし"],
 [1,"kappo","朝食付き","朝食　和朝食","","夕食は、周辺のお店を次の画面でお選びいただけます",""],
 [0,"kappo","素泊まり","お食事なし","","夕食は、周辺のお店を次の画面でお選びいただけます",""]];
// 2026-12-14 施設長の指示: ドラッグは感度が悪いので、「▲」「▼」で1つずつ動かす
function mvSeq(d){return lay(d).out.filter(o=>o.ix>=0&&!o.rest).sort((a,b)=>a.s-b.s).map(o=>o.ix).filter((v,i,a)=>a.indexOf(v)===i)}
function mvEdge(d,ix,dir){const q=mvSeq(d),p=q.indexOf(ix);return dir<0?(p<=0&&d===0):(p===q.length-1&&d===N()-1)}
function mvItem(d,ix,dir){const L=S.items[d]||[],it=L[ix];if(!it)return;const q=mvSeq(d),p=q.indexOf(ix),fix=x=>{x.at=null;x.fd=1;if(x.k[0]==="x"&&S.pa&&S.pa[x.k]){S.pa[x.k].t=null}};S.mo=S.mo||{};
 const np=p+dir;if(p>=0&&np>=0&&np<q.length){const ord=q.slice();[ord[p],ord[np]]=[ord[np],ord[p]];const rest=L.filter((x,i)=>!ord.includes(i));S.items[d]=ord.map(i=>L[i]).concat(rest);fix(it);fix(L[q[np]]);S.mo[d]=1;S.day=d;return}
 const nd=d+dir;if(nd<0||nd>=N())return;L.splice(ix,1);const T=S.items[nd]=S.items[nd]||[];if(dir<0)T.push(it);else T.unshift(it);fix(it);if(it.k[0]==="x"&&S.pa&&S.pa[it.k])S.pa[it.k].d=nd;S.mo[nd]=1;S.day=nd;
 setTimeout(()=>{const el=box.querySelector('.rday[data-day="'+nd+'"]');if(el)el.scrollIntoView({behavior:"smooth",block:"center"})},60)}
// 気になる場所をお客様が自分で入れた分(st付き)は、自動の組み直しでも消さずに残す
function autoAssign(){const keep=[];Object.keys(S.items).forEach(d=>(S.items[d]||[]).forEach(it=>{if(it.k[0]==="s"&&it.st)keep.push([+d,it])}));autoAssign0();keep.forEach(([d,it])=>{if(d<N()&&S.sel.s.includes(it.k)){S.items[d]=S.items[d]||[];if(!S.items[d].some(x=>x.k===it.k))S.items[d].push(it)}})}
function autoAssign0(){const n=N(),old={};Object.keys(S.items).forEach(d=>(S.items[d]||[]).forEach(it=>{(old[it.k]=old[it.k]||[]).push(Object.assign({dd:+d},it))}));
 S.items={};S.rest={};const keys=S.sel.x.slice();
 keys.forEach(k=>{const prev=(old[k]||[]).shift(),it=Object.assign({k:k},prev?{at:prev.at,a:prev.a,c:prev.c,fd:prev.fd}:{},S.pa&&S.pa[k]&&k[0]==="x"?{a:S.pa[k].a,c:S.pa[k].c}:{});
  const pa=k[0]==="x"&&S.pa?S.pa[k]:null;if(pa&&pa.t!=null)it.at=pa.t;if(pa&&pa.d!=null&&pa.d<n){it.fd=1;if(pa.t==null&&!(prev&&prev.fd&&prev.dd===pa.d))it.at=null;(S.items[pa.d]=S.items[pa.d]||[]).push(it);return}
  if(prev&&prev.fd&&prev.dd<n){(S.items[prev.dd]=S.items[prev.dd]||[]).push(it);return}
  const pk=PAIRK(k);if(pk&&!(prev&&prev.fd)){const pd=Object.keys(S.items).find(d=>(S.items[d]||[]).some(x=>x.k===pk));if(pd!=null){const L=S.items[pd],i=L.findIndex(x=>x.k===pk);L.splice(i+1,0,it);return}}
  const load=d=>(S.items[d]||[]).reduce((a,x)=>a+info(x.k,d,x).dur,0);let ds=Array.from({length:n},(_,d)=>d).sort((a,b)=>load(a)-load(b)||a-b);
  if(k[0]==="x"&&D.ex[+k.slice(1)].k==="takigyo"&&S.days)ds=ds.filter(d=>d>0).concat(ds.filter(d=>d===0));
  if(k[0]==="x"&&S.days&&n>1&&((S.items[0]||[]).some(x=>x.k[0]==="x")||(it.at!=null&&it.at<CI()*60)))ds=ds.filter(d=>d>0).concat(ds.filter(d=>d===0));
  const mate=pk&&keys.includes(pk)?{k:pk}:null;
  let ok=false;for(const d of ds){const before=lay(d).sev.length;(S.items[d]=S.items[d]||[]).push(it);if(mate)S.items[d].push(mate);const L=lay(d);if(mate)S.items[d].pop();if(!L.out.some(o=>o.nofit)&&L.sev.length<=before){ok=true;break}S.items[d].pop()}
  if(!ok)(S.items[ds[0]]=S.items[ds[0]]||[]).push(it)})}
function wzHead(st,i,tot,q,sub){return'<div class="wz"><div class="wzt">'+(i>0?'<button type="button" class="wzb" data-back>‹ 戻る</button>':'<span></span>')+'<span class="wzn">'+(i+1)+' / '+tot+'</span></div><div class="wzp" aria-hidden="true"><span style="width:'+Math.round((i+1)/tot*100)+'%"></span></div><h3 class="wzq">'+q+'</h3>'+(sub?'<p class="wzs">'+sub+'</p>':'')}
const nextB=(l,dis)=>'<button type="button" class="wznx" data-next'+(dis?' disabled':'')+'>'+l+'</button>';
function eatBox(){return'<div class="eat"><p class="eath">夕食に、周辺のお店</p><ul>'+D.eat.filter(e=>e.k==="w").slice(0,3).concat(D.eat.filter(e=>e.k==="g").slice(0,2)).map(e=>'<li><b>'+E(e.n)+'</b><span>'+E(e.g)+'・車で約'+e.m+'分</span></li>').join("")+'</ul><p class="eatn">和食と焼肉（あか牛）のお店は、鳴鳳堂がご予約をお手伝いします。ご相談の欄でお知らせください。</p><a href="around.html" data-leave>ほかのお店を周辺情報で見る ›</a></div>'}
function picker(d){const cats=[["x","体験"]];S.cat="x";return'<div class="pick"><p class="ph">選ぶと、時刻と日を決めて加えられます。</p>'+(cats.length>1?'<div class="chips">'+cats.map(([c,l])=>'<button type="button" data-cat="'+c+'" aria-pressed="'+(S.cat===c)+'">'+E(l)+'</button>').join("")+'</div>':'')+'<div class="pks">'+
 (S.cat==="x"||!S.days?D.ex.map((e,i)=>'<button type="button" class="pk" data-add="x'+i+'"><i class="th" style="background-image:url('+e.i+');background-position:'+e.bp+'"></i><b>'+E(e.n)+'</b><small>'+dur(e.m)+'・大人'+Y(e.p)+'</small></button>').join(""):D.sp.map((s,i)=>[s,i]).filter(([s])=>s.c===S.cat).map(([s,i])=>'<button type="button" class="pk" data-add="s'+i+'"><i class="mk">'+MK[s.c]+'</i><b>'+E(s.n)+'</b><small>車で片道約'+s.m+'分</small></button>').join(""))+'</div></div>'}
const WM=[0,5,10,15,20,25,30,35,40,45,50,55],WI=44,rg=(a,b)=>{const r=[];for(let x=a;x<=b;x++)r.push(x);return r};
const DEPM={air_d:{n:"飛行機（国内線）",go:40,pre:60,pl:"阿蘇くまもと空港",ev:"飛行機 出発",why:"国内線は、出発の1時間前までに空港へ"},air_i:{n:"飛行機（国際線）",go:40,pre:120,pl:"阿蘇くまもと空港",ev:"飛行機 出発",why:"国際線は、出発の2時間前までに空港へ"},train:{n:"新幹線",go:60,pre:15,pl:"熊本駅",ev:"新幹線 発車",why:"乗り換えにゆとりをもって、発車の15分前までに駅へ"}},DEP=()=>S.dep&&S.dep.m&&S.dep.t!=null?Object.assign({t:Math.round(S.dep.t*60)},DEPM[S.dep.m]):null,DLV=()=>{const q=DEP();return q?Math.floor((q.t-q.pre-q.go)/5)*5:null};
const WC={dep:{h:rg(8,22),get:()=>S.dep&&S.dep.t!=null?S.dep.t:null,set:v=>{S.dep=Object.assign({m:"air_d"},S.dep||{},{t:v})},lab:"発"},arr:{h:rg(9,18),get:()=>S.arr,set:v=>{S.arr=v},lab:"ごろ到着"},ci:{h:rg(15,20),get:()=>CI(),set:v=>{S.ci=Math.min(v,20)},lab:"にチェックイン"},bf:{h:rg(7,9),m:[0,30],get:()=>BFT()/60,set:v=>{S.bft=Math.min(Math.max(Math.round(v*2)*30,420),540)},lab:"から朝食"},dn:{h:rg(17,19),m:[0,30],get:()=>DNT()/60,set:v=>{S.dnt=Math.min(Math.max(Math.round(v*2)*30,1050),1170)},lab:"から夕食"},ex:{h:rg(6,20),m:[0,15,30,45],get:()=>S.sheet&&S.sheet.at!=null&&S.sheet.at!=="auto"?S.sheet.at/60:null,set:v=>{if(S.sheet)S.sheet.at=Math.round(v*4)*15},lab:"から"},sp:{h:rg(6,20),m:[0,15,30,45],get:()=>S.spT!=null?S.spT/60:null,set:v=>{S.spT=Math.round(v*4)*15},lab:"に鳴鳳堂を出発"}};
function wheel(k,ok){const cf=WC[k],v=cf.get(),col=(c,a,f)=>'<div class="whc" data-wh="'+c+'" tabindex="0" aria-label="'+(c==="h"?"時":"分")+'"><i class="whp"></i>'+a.map(x=>'<span>'+f(x)+'</span>').join("")+'<i class="whp"></i></div>';return'<div class="whw" data-wk="'+k+'"><div class="whl"><i class="whb"></i>'+col("h",cf.h,x=>x)+'<span class="whs">時</span>'+col("m",cf.m||WM,x=>(x<10?"0":"")+x)+'<span class="whs">分</span></div><p class="whv">'+(v==null?'上下に動かして選んでください':'<b>'+hm(v*60)+'</b> '+cf.lab)+'</p>'+(ok?'<button type="button" class="whok" data-whok>この時刻にする</button>':'')+'</div>'}
function whInit(){box.querySelectorAll(".whw").forEach(w=>{const k=w.dataset.wk,cf=WC[k],v=cf.get(),a=v==null?15:v,h=Math.floor(a+1e-6),m=Math.round((a-h)*60);w.querySelectorAll(".whc").forEach(c=>{const i=c.dataset.wh==="h"?Math.max(0,cf.h.indexOf(h)):Math.max(0,(cf.m||WM).indexOf((cf.m?cf.m.filter(x=>x<=m).pop():m-m%5)||0));c.scrollTop=i*WI;mark(c,i);let t=0,rd=0;setTimeout(()=>rd=1,300);c.addEventListener("scroll",()=>{if(!rd)return;clearTimeout(t);mark(c,Math.round(c.scrollTop/WI));t=setTimeout(()=>whSet(w),140)},{passive:true});const mv=()=>{rd=1;w.dataset.mv=1;const ok=box.querySelector("[data-arrok]");if(ok&&w.dataset.wk==="arr")ok.disabled=false};c.addEventListener("touchstart",mv,{passive:true});c.addEventListener("pointerdown",mv);c.addEventListener("wheel",mv,{passive:true});c.addEventListener("scrollend",()=>{if(rd)whSet(w)});c.addEventListener("keydown",ev=>{if(ev.key==="ArrowDown"||ev.key==="ArrowUp"){ev.preventDefault();c.scrollBy({top:ev.key==="ArrowDown"?WI:-WI,behavior:"smooth"})}})})})}
function mark(c,i){c.querySelectorAll("span").forEach((s,j)=>s.classList.toggle("on",j===i))}
function whSet(w){const cf=WC[w.dataset.wk],g=c=>{const e=w.querySelector('.whc[data-wh="'+c+'"]');return e?Math.max(0,Math.round(e.scrollTop/WI)):0};const h=cf.h[Math.min(g("h"),cf.h.length-1)],MM=cf.m||WM,m=MM[Math.min(g("m"),MM.length-1)];cf.set(h+m/60);SV();if(w.dataset.wk==="sp"){const b=box.querySelector("[data-spok]");if(b)b.disabled=false}if(/^(ex|bf|dn)$/.test(w.dataset.wk)&&!whSet.b){whSet.b=1;setTimeout(()=>{whSet.b=0;keep(()=>{})},250)}const ok=box.querySelector("[data-arrok]");if(ok&&w.dataset.wk==="arr")ok.disabled=false;const v=w.querySelector(".whv");if(v)v.innerHTML='<b>'+hm(cf.get()*60)+'</b> '+cf.lab+(w.dataset.wk==="dep"&&DLV()!=null?'<br><small>鳴鳳堂を '+hm(DLV())+' までに出発</small>':'')+(w.dataset.wk==="ci"&&S.arr!=null&&h+m/60<S.arr?'<br><small>ご到着（'+hm(S.arr*60)+'）より前は選べません</small>':(w.dataset.wk==="ci"&&h+m/60>20?'<br><small>チェックインは20:00までです</small>':(w.dataset.wk==="sp"&&S.spO!=null?'<br><small>'+spBack()+'</small>':'')))}
// 2026-12-14 施設長の指示: 組み立てている途中から料金(宿泊・体験・合計)を見せる。パソコンでは横に予定表のイメージを出す
function liveNums(){const n=N();let ex=0,has=0;for(let d=0;d<n;d++)(S.items[d]||[]).forEach(it=>{if(it.k[0]==="x"){has=1;const e=D.ex[+it.k.slice(1)];if(!(tfree(e,d)&&(it.at==null||it.at===390||it.at===420)))ex+=exCost(e,PA(it),PC(it))}});
 if(!has)ex=S.sel.x.reduce((a,k)=>a+exCost(D.ex[+k.slice(1)],PAK(k),PCK(k)),0);const sc=S.days?stayCalc():null,st=sc&&sc.amt?sc.amt:0;return{ex:ex,st:st,ng:sc&&sc.ng,tot:ex+st}}
function livePrice(c){const v=liveNums(),f=x=>x?"¥"+x.toLocaleString():"—";return(c==='lpm'&&!S.quick?'<button type="button" class="sdt" data-sidet aria-expanded="'+!!S.sideO+'">'+(S.sideO?'予定表のイメージを閉じる':'予定表のイメージを見る')+'</button>':'')+'<div class="lp '+c+'">'+(S.days?'<div><span>宿泊の目安</span><b>'+(v.st?f(v.st):v.ng?"要相談":"—")+'</b></div>':'')+'<div><span>体験の合計</span><b>'+f(v.ex)+'</b></div><div class="t"><span>合計の目安</span><b>'+(S.days&&!v.st?(v.ng?"要相談":"—"):f(v.tot))+'</b></div></div>'}
function side(){if(!S.quick)autoAssign();const n=N();let h='<aside class="side'+(S.sideO?' open':'')+'"><p class="sdh">予定表のイメージ</p><p class="sdn2">選んだ内容から、自動で組んだ目安です。</p>';
 if(!S.quick)for(let d=0;d<n;d++){const L=lay(d);h+='<div class="sdd"><b>'+(n>1?DAYN(d):"当日")+(dlabel(d)?'<small>'+dlabel(d)+'</small>':'')+'</b><ul>'+L.all.filter(a=>!a.nofit).map(a=>'<li class="'+(a.ex?"x":"")+'"><time>'+(a.arrv&&S.arr==null?"未定":hm(a.s))+'</time><span>'+E(a.n)+'</span></li>').join("")+'</ul></div>'}
 return h+livePrice('lps')+'</aside>'}
function render(){SV();avLoad();const n=N(),st=STEPS();if(S.step>=st.length)S.step=st.length-1;const cur=st[S.step],tot=S.ppl+S.kid;let h="";
 if(S.step===0)h+='<div class="shero"><small>PLAN YOUR STAY</small><h2>旅の始まり</h2><p><span class="nw">いくつかの質問に答えると、</span><span class="nw">滞在の予定表ができあがります。</span></p></div>';
 const HL=h.length;
 // 2026-12-14 施設長の指示: 同じ端末で別のプランも考えられるよう、最初からやり直すボタンを上に置く(2回押しで消す)
 if(S.fromPlan&&S.step<STEPS().length-1)h+='<p class="fromp">「'+E(S.fromPlan)+'」のプランをもとに組み立てています。<br>'+(S.fromFree?'お好きな体験を、もうひとつ加えてください。<br>':'')+(S.fromOpt?'滝行は参加自由です。受けない場合は、選んだ体験から外してください。<br>':'')+'体験や時刻、日数は、自由に変えられます。</p>';
 const NP=(S.step>0||S.dv)&&cur!=="res"?'<p class="newp"><button type="button" data-reset>'+(S.rz?'もう一度押すと、今の予定を消して最初からになります':'最初からやり直す')+'</button></p>':'';
 if(cur==="when"){const ok=S.date&&!S.rp;h+=wzHead(cur,S.step,st.length,"ご来鳳の日にちをお選びください","チェックインの日、チェックアウトの日の順に押してください。日帰りの場合は、同じ日をもう一度押してください。")+'<button type="button" class="wzun" data-nodate2>日にちは、まだ決めていない</button>'+cal()+(S.rp?'<button type="button" class="wzun" data-daytrip>この日だけ（日帰り）にする</button>':'')+nextB(ok?(S.days?ND(S.days)+"で次へ":"日帰りで次へ"):"次へ",!ok)+'</div>'}
 else if(cur==="days"){h+=wzHead(cur,S.step,st.length,"何日間のご旅行になさいますか？","日にちが決まっていない場合の、だいたいの日数です。")+'<div class="wzo">'+[[0,"日帰り","体験だけを受ける"],[1,ND(1),""],[2,ND(2),""],[3,ND(3),""]].map(([v,l,s])=>'<button type="button" class="wzc" data-wdays="'+v+'" aria-pressed="'+(S.days===v&&S.dv&&!S.dlong?"true":"false")+'"><b>'+l+'</b>'+(s?'<small>'+s+'</small>':'')+'</button>').join("")+'<button type="button" class="wzc wzlong" data-dlong aria-pressed="'+!!S.dlong+'"><b>もっと長く</b><small>4泊以上は、泊数を入れてください</small></button></div>'+
  (S.dlong?'<div class="wzlg"><label for="sim-nights">泊数</label><div><button type="button" data-nt="-1" aria-label="1泊減らす"'+(S.lg<=4?" disabled":"")+'>−</button><input id="sim-nights" type="number" inputmode="numeric" min="4" max="14" value="'+S.lg+'"><span>'+NSUF(S.lg)+'</span><button type="button" data-nt="1" aria-label="1泊増やす"'+(S.lg>=14?" disabled":"")+'>＋</button></div></div>'+nextB(ND(S.lg)+"で次へ"):nextB("次へ",!S.dv))+'</div>'}
 else if(cur==="ppl"){h+=wzHead(cur,S.step,st.length,"何名さまでお越しになりますか？","体験の人数は、あとで体験ごとに変えられます。")+'<div class="ppl wzppl">'+stp("ppl","大人","",1,12)+stp("kid","子ども","小学生",0,8)+stp("inf",U7,"体験は無料",0,8)+'</div>'+nextB("次へ")+'</div>'}
 else if(cur==="mode"){h+=wzHead(cur,S.step,st.length,"どこまでお決めになりますか？","あとから変えることもできます。")+'<div class="wzo wzol">'+[[0,"予定表までつくる","体験の日と時刻を、日ごとの予定に組みます"],[1,"細かい予定はあとで決める","とにかく、だいたいの料金を知りたい方に"]].map(([v,l,sb])=>'<button type="button" class="wzc" data-wmode="'+v+'" aria-pressed="'+(S.mdv&&!!S.quick===!!v)+'"><b>'+l+'</b><small>'+sb+'</small></button>').join("")+'</div>'+nextB("次へ",!S.mdv)+'</div>'}
 else if(cur==="date"){h+=wzHead(cur,S.step,st.length,"ご来鳳の日にちをお選びください",S.days?"ご到着の日を選んでください。チェックアウトの日も表示します。":"ご来館の日を選んでください。")+'<button type="button" class="wzun" data-nodate>日にちは、まだ決めていない</button>'+cal()+nextB(S.days?"この日程で次へ":"この日で次へ",!S.date)+'</div>'}
 else if(cur==="arr"){h+=wzHead(cur,S.step,st.length,"何時ごろお着きになりますか？","だいたいの到着の時刻を、上下に動かして選んでください。")+'<button type="button" class="wzun" data-noarr>到着の時刻は、まだ決めていない</button>'+wheel("arr")+'<button type="button" class="wznx" data-next data-arrok'+(S.arr==null?' disabled':'')+'>この時刻で次へ</button></div>'}
 else if(cur==="room"){h+=wzHead(cur,S.step,st.length,"どの棟にお泊まりになりますか？","棟を選んで、「次へ」を押してください。")+'<button type="button" class="wzun" data-noroom>棟は、まだ決めていない</button><div class="rooms">'+D.rooms.map(r=>{const over=tot>r.max,full=roomFull(r.k);return'<div class="rmw"><button type="button" class="rm" data-wroom="'+r.k+'" aria-pressed="'+(S.room===r.k&&!full)+'"'+(over||full?" disabled":"")+'><i style="background-image:url('+r.i+')"></i>'+(full?'<span class="tag">満室</span>':over?'<span class="tag">'+UPTO(r.max)+'</span>':'')+'<b>'+E(r.n)+'</b><small>'+r.r+'・'+MAXP(r.max)+'</small>'+(()=>{if(over||full)return'';const a=stayFor(r.k,S.mv?RPL():RK[0]);return a?'<em class="rpr">'+(S.mv?E(PL[S.plan]):"素泊まり")+'　'+Y(a)+(S.mv?'':'〜')+'</em>':''})()+'</button><a class="dtl" href="yado-'+r.k+'.html" data-leave>詳細を見る</a></div>'}).join("")+'</div>'+(D.rooms.some(r=>stayFor(r.k,RK[0]))?'<p class="pnote">'+PNOTE()+'</p>':'')+(D.rooms.every(r=>tot>r.max||roomFull(r.k))?'<p class="tight l2">'+(D.rooms.every(r=>tot>r.max)?'1つの棟にお泊まりいただけるのは8名様までです。人数が多い場合は、複数の棟に分かれてのご宿泊をお電話（0967-24-5090）でご相談ください。':'この日程では、'+tot+'名様でお泊まりいただける棟が空いていません。日にちや人数を変えるか、お電話（0967-24-5090）でご相談ください。')+'</p>':'')+'<p class="soon">'+(S.date?(AV?"選んだ日程で満室の棟は、選べないようにしています。":"空き状況を確かめています…"):"日にちを選ぶと、満室の棟が分かります。")+'</p>'+nextB("この棟で次へ",!S.room||roomFull(S.room))+'</div>'}
 else if(cur==="meal"){h+=wzHead(cur,S.step,st.length,"お食事はいかがなさいますか？","料亭 鳴鳳堂でご用意します。"+(S.room&&stayFor(S.room,RK[0])?"<br>"+PNOTE():""))+'<div class="wzo wzol">'+MEALS.map(([p,c,l,d1,d2,d3,tg],i)=>'<button type="button" class="wzc wzml" data-wmeal="'+i+'" aria-pressed="'+(S.mv&&(i===5?!!S.ml:!S.ml&&S.plan===p&&(p===2||p===3?S.dc===c:true))?"true":"false")+'"><span class="mlh"><b>'+l+'</b>'+(tg?'<em class="'+(tg==="鮨あり"?"y":"n")+'">'+tg+'</em>':'')+(()=>{const a=stayFor(S.room,MPK(p,c));return a?'<i class="mpr">'+Y(a)+'</i>':''})()+'</span><span class="mlc">'+d1+'</span>'+(d2?'<small class="mld">'+d2+'</small>':'')+'<small class="mlb">'+d3+'</small></button>').join("")+'</div>'+nextB("次へ",!S.mv)+'</div>'}
 else if(cur==="dinner"){const gk=S.dg||"w",gs=[...new Set(D.eat.map(e=>e.k))];h+=wzHead(cur,S.step,st.length,"夕食は、どちらでお召し上がりになりますか？","周辺ガイドのお店から選べます。まだ決めていない場合は「あとで決める」を。")+'<button type="button" class="wzc wzlater" data-wdin="-1" aria-pressed="'+(S.din===-1)+'"><b>あとで決める</b><small>お店は、あとから決められます</small></button><div class="chips" style="margin-top:18px">'+gs.map(k=>'<button type="button" data-dg="'+k+'" aria-pressed="'+(k===gk)+'">'+E(D.eat.find(e=>e.k===k).g)+'</button>').join("")+'</div><div class="wzo wzol">'+D.eat.map((e,i)=>[e,i]).filter(([e])=>e.k===gk).map(([e,i])=>'<button type="button" class="wzc" data-wdin="'+i+'" aria-pressed="'+(S.din===i)+'"><b>'+E(e.n)+'</b><small>'+E(e.g)+'・鳴鳳堂から車で約'+e.m+'分'+(e.rv?'・ご予約をお手伝いします':'')+'</small><small class="wzd">'+E(e.d)+'</small></button>').join("")+'</div><p class="soon">営業時間は、お店によって異なります。</p><a class="rmd" href="around.html" data-leave style="margin-top:10px">周辺情報のページで見る</a>'+nextB("次へ",S.din==null)+'</div>'}
 else if(cur==="exp"){const cn=S.sel.x.length,pr=S.sel.x.reduce((a,k)=>a+exCost(D.ex[+k.slice(1)],PAK(k),PCK(k)),0);
  h+=wzHead(cur,S.step,st.length,S.quick?"興味のある体験はございますか？":"ご希望の体験はございますか？",S.quick?"いくつでも選べます。なければ、そのまま次へ。":"いくつでも選べます。時刻と日は、自動で組みます。")+'<div class="pks">'+D.ex.map((e,i)=>{const on=S.sel.x.includes("x"+i);const k="x"+i,a=PAK(k),c=PCK(k),st=(t,l,v,mx)=>'<div class="pst"><span>'+l+'</span><button type="button" data-pk="'+k+'" data-pt="'+t+'" data-pv="-1" aria-label="'+E(e.n)+'の'+l+'を減らす"'+(v<=0||a+c<=1?" disabled":"")+'>−</button><output>'+v+'</output><button type="button" data-pk="'+k+'" data-pt="'+t+'" data-pv="1" aria-label="'+E(e.n)+'の'+l+'を増やす"'+(v>=mx?" disabled":"")+'>＋</button></div>';return'<div class="pkw'+(on?" on":"")+'"><button type="button" class="pk'+(on?" on":"")+'" data-wsel="x'+i+'" aria-pressed="'+on+'"><i class="th" style="background-image:url('+e.i+');background-position:'+e.bp+'"></i><b>'+E(e.n)+'</b><small>'+dur(e.m)+'・大人'+Y(e.p)+'</small></button>'+(on?'<div class="pps"><p>受ける人数</p>'+st("a","大人",a,S.ppl)+(S.kid?st("c","子ども",c,S.kid):'')+'<p class="ppy">'+Y(exCost(e,a,c))+'</p>'+(()=>{const pa=(S.pa||{})[k]||{},n=N(),ts=rg(14,38).map(x=>x*30).filter(t=>!(S.days&&pa.d===0&&(t<CI()*60||t>1020)));return'<p>受ける日と時刻</p><div class="pwh">'+(n>1?'<select data-pd="'+k+'" aria-label="'+E(e.n)+'を受ける日"><option value="">日はおまかせ</option>'+Array.from({length:n},(_,i)=>{const no=S.days&&i===0&&!e.ts.some(t=>t>=CI()*60&&t<=1020);return'<option value="'+i+'"'+(pa.d===i&&!no?" selected":"")+(no?" disabled":"")+'>'+DAYN2(i)+(S.date?' '+dAdd(S.date,i).slice(5).replace("-","/").replace(/^0/,""):(i===0?'（到着）':i===n-1?'（出発）':''))+(no?'（チェックイン後に時間がありません）':'')+'</option>'}).join("")+'</select>':'')+'<select data-ptm="'+k+'" aria-label="'+E(e.n)+'の時刻"><option value="">時刻はおまかせ</option>'+ts.map(t=>'<option value="'+t+'"'+(pa.t===t?" selected":"")+'>'+hm(t)+(t===420?'（宿泊の方は無料）':'')+'</option>').join("")+'</select></div>'})()+'</div>':'')+'<a class="dtl" href="taiken-'+e.k+'.html" data-leave>詳細を見る</a></div>'}).join("")+'</div>'+nextB(cn?cn+"つ選んで次へ（体験の目安 "+Y(pr)+"）":(S.quick?"特にない（料金の目安を見る）":S.days?"体験なしで次へ":"体験を選んでください"),!cn&&!S.days&&!S.quick)+'</div>'}
 else if(cur==="spot"){h+=wzHead(cur,S.step,st.length,"気になる場所はございますか？","選んだ場所は、予定表の下に並びます。行く日と時刻を決めて、予定に入れることもできます。なくても大丈夫です。")+'<div class="chips">'+Object.keys(D.cat).map(c=>'<button type="button" data-cat="'+c+'" aria-pressed="'+(S.cat===c||S.cat==="x"&&c==="s")+'">'+E(D.cat[c])+'</button>').join("")+'</div><div class="pks">'+D.sp.map((s,i)=>[s,i]).filter(([s])=>s.c===(S.cat==="x"?"s":S.cat)).map(([s,i])=>{const on=S.sel.s.includes("s"+i);return'<button type="button" class="pk'+(on?" on":"")+'" data-wsel="s'+i+'" aria-pressed="'+on+'"><i class="mk">'+MK[s.c]+'</i><b>'+E(s.n)+'</b><small>車で片道約'+s.m+'分</small><em>'+E(s.d)+'</em></button>'}).join("")+'</div>'+nextB(S.sel.s.length?S.sel.s.length+"か所を選んで、予定表をつくる":"予定表をつくる")+'</div>'}
 else{const Ls=Array.from({length:n},(_,d)=>lay(d)),L0ys=Ls.some(L=>L.out.some(o=>o.ys)),rm0=S.room?D.rooms.find(r=>r.k===S.room):null,ix=k=>{const i=st.indexOf(k);return i>=0?i:st.indexOf(k==="days"||k==="date"?"when":k)};
  h+='<div class="wz res"><div class="wzt"><button type="button" class="wzb" data-back>‹ 戻る</button><span class="wzn">'+(S.quick?"料金の目安":S.days?"予定表":"体験の時間")+'</span></div><h3 class="wzq">旅の予定表</h3><p class="wzs">時刻は自動で組んでいます。「時刻」で変え、「×」で外し、「▲」「▼」で順番を入れ替えられます。</p>'+
  (S.quick?'':miniShiori(Ls))+'<!--PR-->'+'<div class="rsum">'+[["日数",S.days?ND(S.days):"日帰り","days"],["人数",WHO(S.ppl,S.kid,S.inf),"ppl"],["日にち",S.date?dlabel(0)+(S.days&&S.arr!=null?"　"+hm(S.arr*60)+"着":""):"未定","date"]].concat(S.days?[["お泊まり",rm0?rm0.n:"未定","room"],["お食事",PLN(1),"meal"]].concat(DN()||S.quick?[]:[["夕食",S.din>=0?D.eat[S.din].n:"あとで決める","dinner"]]):[]).map(([a,b,k])=>'<button type="button" data-goto="'+ix(k)+'"><span>'+a+'</span><b>'+E(b)+'</b><em>変える</em></button>').join("")+'</div>'+(S.fst==="ok"?'':'<div class="toreq"><button type="button" data-toreq>'+(late()?'お申し込みの方法を見る':'この内容でリクエストへ進む')+'</button><small>下の予定表で、時刻や体験を直してから送ることもできます。</small></div>');
  if(!S.days)h=h.replace('<h3 class="wzq">旅の予定表</h3><p class="wzs">時刻は自動で組んでいます。「時刻」で変え、「×」で外し、「▲」「▼」で順番を入れ替えられます。</p>','<h3 class="wzq">体験の時間</h3><p class="wzs">時刻は目安です。「時刻」で変えたり、「×」で外したりできます。</p>');
  if(S.quick)h=h.replace('<h3 class="wzq">旅の予定表</h3><p class="wzs">時刻は自動で組んでいます。「時刻」で変え、「×」で外し、「▲」「▼」で順番を入れ替えられます。</p>','<h3 class="wzq">料金の目安</h3><p class="wzs">細かい予定は、あとから決められます。</p>');
  if(!S.quick)Ls.forEach((L,d)=>{h+='<div class="rday" data-day="'+d+'"><h4>'+(n>1?DAYN(d):"当日")+(dlabel(d)?'<small>'+dlabel(d)+'</small>':'')+'</h4>'+(L.lv>0?'<div class="lv lv'+L.lv+'"><b>'+LV[L.lv]+'</b><ul>'+L.sev.concat(L.tig).map(x=>'<li>'+E(x)+'</li>').join("")+'</ul></div>':'')+
   '<ol class="tl">'+L.all.map(a=>a.arrv?arrCard(a):a.civ?ciCard(a):a.ml?mealCard(a,d):'<li class="it'+(a.fx?" fx":"")+(a.nofit?" nf":"")+'"'+(!a.fx&&a.ix>=0&&!a.rest?' data-di="'+a.ix+'" data-dd="'+d+'"':'')+'><time><b>'+hm(a.s)+'</b>'+(a.e>a.s?'<span>〜'+hm(a.e)+'</span>':'')+'</time><i class="dt"></i><div class="cd">'+(a.th?'<i class="th" style="background-image:url('+a.th+')"></i>':'<i class="mk">'+(a.mk||"・")+'</i>')+'<div class="tx"><b>'+E(a.n)+(a.par?'<span class="au pr">同時刻・別の方</span>':'')+(a.ys?'<span class="au ys">要相談</span>':'')+'</b><small'+(a.free?' class="free"':'')+'>'+E(a.note)+'</small>'+(a.yen?'<span class="yen">¥'+a.yen.toLocaleString()+'</span>':'')+'</div>'+(a.fx?'':'<div class="op"><button type="button" class="mv" data-mvi="'+a.ix+'" data-dd="'+d+'" data-dir="-1" aria-label="'+E(a.n)+'を上へ"'+(mvEdge(d,a.ix,-1)?' disabled':'')+'>▲</button><button type="button" class="mv" data-mvi="'+a.ix+'" data-dd="'+d+'" data-dir="1" aria-label="'+E(a.n)+'を下へ"'+(mvEdge(d,a.ix,1)?' disabled':'')+'>▼</button><button type="button" data-ed="'+a.ix+'" data-dd="'+d+'" aria-label="'+E(a.n)+'の時刻を変える">時刻</button><button type="button" data-rm="'+a.ix+'" data-dd="'+d+'" aria-label="'+E(a.n)+'を外す">×</button></div>')+'</div></li>').join("")+'</ol>'+(d===n-1?depBox():'')+(S.days&&d<n-1&&!DN()&&!(S.din>=0)?eatBox():'')+(S.days?'<button type="button" class="addb rad" data-addday="'+d+'" aria-expanded="'+(S.open===d)+'">'+ADDTO(n>1?d:-1)+'</button>'+(S.open===d?picker(d):''):'')+'</div>'});
  if(S.room&&roomFull(S.room)){const rr=D.rooms.find(r=>r.k===S.room);h+='<p class="tight l2">この日程は、'+E(rr?rr.n:"お選びの棟")+'が満室です。「お泊まり」の「変える」から、ほかの棟か日にちを選んでください。</p>'}
  if(L0ys)h+='<p class="tight l1">「要相談」の体験は、その時間にほかのご予約が入っています。ご予約の前にご相談ください。</p>';
  if(!S.quick&&S.days&&S.sel.s.length)h+='<div class="kini"><b>気になる場所</b><small>行ってみたい場所は「予定に入れる」から、日にちと出発の時刻を選んで予定表に入れられます。行き帰りの車の時間も入ります。</small><ul>'+S.sel.s.map(k=>{const p=D.sp[+k.slice(1)],q=spIn(k);return'<li><span>'+E(p.n)+'</span><em>車で片道約'+p.m+'分</em>'+(q?'<em class="spdn">'+(N()>1?DAYN(q.d)+"　":"")+hm(q.it.at)+'に出発で入れました</em>':'<button type="button" class="spad" data-spadd="'+k+'" aria-expanded="'+(S.spO===k)+'">予定に入れる</button>')+(S.spO===k?spPanel(k):'')+'</li>'}).join("")+'</ul><button type="button" class="wzsk" data-goto="'+ix("spot")+'">気になる場所を選び直す</button></div>';
  h+=(S.quick?'<button type="button" class="wznx" data-toplan>細かい予定も組んでみる</button>':'')+'<button type="button" class="wzsk" data-goto="'+ix("exp")+'">体験を選び直す</button></div>';
  let price=0,drive=0,nx=0;for(let d=0;d<n;d++)(S.items[d]||[]).forEach(it=>{if(it.k[0]==="x"){nx++;const e=D.ex[+it.k.slice(1)];if(!(tfree(e,d)&&(it.at==null||it.at===390||it.at===420)))price+=exCost(e,PA(it),PC(it))}else drive+=D.sp[+it.k.slice(1)].m*2});
  const rm=rm0,worst=Math.max(...Ls.map(x=>x.lv)),sc=stayCalc(),stayY=sc&&sc.amt?sc.amt:0,totY=price+stayY;
  // 2026-12-14 施設長の指示: 最後の画面は、お客様が必ず知りたいこと(内容・料金)を先に。あとは必要事項として短く
  const PR='<div class="sum sumt"><div class="nums"><div><b>'+nx+'<small>つ</small></b><span>体験</span></div><div>'+(S.days===0?(()=>{const iv=lay(0).out.filter(o=>o.ex).map(o=>[o.s,o.e]).sort((x,y)=>x[0]-y[0]);let m=0,ce=-1;iv.forEach(([a,b])=>{if(a>=ce){m+=b-a;ce=b}else if(b>ce){m+=b-ce;ce=b}});return'<b>'+(m>=60?Math.floor(m/60)+'<small>時間</small>'+(m%60?m%60+'<small>分</small>':''):m+'<small>分</small>')+'</b><span>体験の時間</span></div>'})():!drive?'<b>'+S.days+'<small>'+NUN(S.days)+'</small></b><span>ご宿泊</span></div>':'<b>'+(drive>=60?Math.floor(drive/60)+'<small>時間</small>'+(drive%60?drive%60+'<small>分</small>':''):drive+'<small>分</small>')+'</b><span>車での移動</span></div>')+'<div><b>'+(price?"¥"+price.toLocaleString():"—")+'</b><span>体験の料金</span></div></div>'+
  (S.days?'<div class="stayy"><div><span>宿泊の目安</span><b>'+(stayY?"¥"+stayY.toLocaleString():sc&&sc.ng?"要相談":"—")+'</b><small>'+(rm?E(rm.n)+"・"+(S.ml?"素泊まりの場合":PL[S.plan])+"・"+WHO(S.ppl,0)+"×"+NN(S.days)+(S.kid?"（子どもの料金は別）":""):"お泊まりの棟を選ぶと表示します")+'</small></div><div class="tot"><span>合計の目安</span><b>'+(S.days&&!stayY?(sc&&sc.ng?"要相談":"—"):totY?"¥"+totY.toLocaleString():"—")+'</b><small>'+(S.days&&!stayY&&price?"体験 ¥"+price.toLocaleString()+"＋宿泊":"宿泊＋体験")+'</small></div></div><p class="kari">'+(sc&&sc.ng?'※ この人数・お食事の組み合わせは、ご相談で料金をご案内します。':'※ 宿泊の金額は、鳴鳳堂の料金表による税込の目安です（大人の料金'+(S.date?'':'・日にち未定のため通常の日の料金')+'）。'+(S.kid||S.inf?'お子様の料金は別にご案内します。':'')+'実際の料金は、スタッフからのご連絡でお知らせします。')+'</p>':'')+'</div>';h=h.replace('<!--PR-->',PR);h+='<div class="sum">'+
  (worst===2?'<p class="tight l2">かなりタイトな日程になります。予定の間にゆとりをもたせると、落ち着いて過ごせます。</p>':worst===1?'<p class="tight l1">少しタイトな日があります。移動や着替えの時間にご注意ください。</p>':'')+
  '<p class="det">体験の料金は税込の目安です。'+(stayY?'':'宿泊・お食事の料金は含みません。')+'<br>時刻は目安です。体験の時間は、ご予約の状況により変わることがあります。</p>'+
  '<div class="shio"><p class="shh">旅のしおりを保存する</p><details class="shd"><summary>保存されるしおりを見る</summary><div class="paper" id="sim-paper">'+shioriHTML()+'</div></details><div class="shs"><button type="button" data-saveimg>画像で保存</button><button type="button" data-savepdf>PDFで保存</button></div><p class="shn">A4の大きさ1枚にまとめて保存します。スマートフォンでは、保存の画面が開きます。「画像を保存」や「“ファイル”に保存」をお選びください。</p></div><button type="button" class="reset" data-reset>'+(S.rz?"もう一度押すと、今の予定を消して最初からになります":"新しいプランを考える（今の予定は消えます）")+'</button></div>'+book(nx)}
 if(cur!=="res"){const sd=S.dv?side():'',sh=HL;h=h.slice(0,sh)+'<div class="sgrid'+(S.dv?' on':'')+'"><div class="smain">'+h.slice(sh)+(S.dv?livePrice('lpm'):'')+NP+'</div>'+sd+'</div>'}
 h+='<div class="toast" role="status" aria-live="polite"></div>'+(S.sheet?sheet():'');
 box.innerHTML=h;whInit();S.fresh=null;S.ni=0;document.documentElement.style.overflow=S.sheet?"hidden":""}
const goStep=i=>{S.step=Math.max(0,Math.min(STEPS().length-1,i));if(STEPS()[S.step]==="res")autoAssign();render();const t=document.getElementById("sim");if(t)t.scrollIntoView({behavior:"smooth",block:"start"})};
function inSim(){const t=document.getElementById("sim");if(!t)return;const r=t.getBoundingClientRect();document.body.classList.toggle("insim",r.top<innerHeight*.45&&r.bottom>innerHeight*.55)}
function cartVis(){inSim();const c=box.querySelector(".cart");if(!c)return;const sec=document.getElementById("sim")||box,r=sec.getBoundingClientRect(),sm=box.querySelector(".sum:not(.sumt)"),sr=sm?sm.getBoundingClientRect():{top:1e9},vh=innerHeight;c.classList.toggle("on",!!S.ni&&!S.sheet&&r.top<vh*.6&&r.bottom>vh*.5&&sr.top>vh-40)}
let cq=0;addEventListener("scroll",()=>{if(!cq){cq=1;requestAnimationFrame(()=>{cq=0;cartVis()})}},{passive:true});addEventListener("resize",cartVis);
let tt;const toast=m=>{const t=box.querySelector(".toast");if(!t)return;t.textContent=m;t.classList.add("on");clearTimeout(tt);tt=setTimeout(()=>t.classList.remove("on"),2000)};
const keep=f=>{const y=scrollY,sc=box.querySelector(".sheet")?box.querySelector(".sheet").scrollTop:0;f();render();scrollTo(0,y);const s2=box.querySelector(".sheet");if(s2)s2.scrollTop=sc};
box.addEventListener("click",ev=>{const b=ev.target.closest("button,[data-close]");if(!b||b.disabled)return;const ds=b.dataset;
 if(ds.close!=null)keep(()=>{S.sheet=null});
 else if(ds.slot)keep(()=>{S.sheet.at=ds.slot==="auto"?"auto":+ds.slot});
 else if(ds.ok!=null){const sh=S.sheet,at=sh.at==="auto"?null:sh.at;let d=S.day,ix;
  const pa=sh.k[0]==="x"?{a:sh.a,c:sh.c}:{};let d2=sh.md!=null?sh.md:d;if(sh.edit!=null){const it=Object.assign(S.items[d][sh.edit],{at:at,fd:1},pa);if(sh.k[0]==="x"){S.pa=S.pa||{};S.pa[sh.k]={a:sh.a,c:sh.c,d:d2,t:at}}if(d2!==d){S.items[d].splice(sh.edit,1);(S.items[d2]=S.items[d2]||[]).push(it);ix=S.items[d2].length-1}else ix=sh.edit}else{(S.items[d2]=S.items[d2]||[]).push(Object.assign({k:sh.k,at:at,fd:1},pa));ix=S.items[d2].length-1;const L=sh.k[0]==="x"?S.sel.x:S.sel.s;L.push(sh.k)}S.day=d2;d=d2;
  S.fresh=d+":"+ix;S.sheet=null;keep(()=>{});const o=lay(d).out.find(o=>o.ix===ix);toast((dname(d)?dname(d)+" ":"")+(o?hm(o.s)+"から":"")+"「"+info(S.items[d][ix].k,d).n+"」"+(sh.edit!=null?"に変えました":"を加えました"))}
 else if(ds.seg)keep(()=>{S[ds.seg]=+ds.v});
 else if(ds.dc)keep(()=>{S.dc=ds.dc});
 else if(ds.md!=null)keep(()=>{S.sheet.md=+ds.md});
 else if(ds.addday!=null)keep(()=>{const d=+ds.addday;S.open=S.open===d?null:d;S.day=d;if(S.cat==="x"&&S.days===0)S.cat="x"});
 else if(ds.noroom!=null){S.room="";goStep(S.step+1)}
 else if(ds.nodate!=null){S.date=null;goStep(S.step+1)}
 else if(ds.noarr!=null){S.arr=null;goStep(S.step+1)}
 else if(ds.pk)keep(()=>{const k=ds.pk,t=ds.pt;S.pa=S.pa||{};const o=S.pa[k]=Object.assign({a:PAK(k),c:PCK(k)},S.pa[k]||{});const mx=t==="a"?S.ppl:S.kid;o[t]=Math.max(0,Math.min(mx,o[t]+ +ds.pv));if(o.a+o.c<1)o[t]=1;
  Object.keys(S.items).forEach(d=>(S.items[d]||[]).forEach(it=>{if(it.k===k){it.a=o.a;it.c=o.c}}))});
 else if(ds.wmode!=null)keep(()=>{S.quick=+ds.wmode;S.mdv=1});
 else if(ds.toplan!=null){S.quick=0;const st=STEPS();goStep(st.indexOf(S.days?"spot":"res"))}
 else if(ds.wdin!=null)keep(()=>{S.din=+ds.wdin});
 else if(ds.dg)keep(()=>{S.dg=ds.dg});
 else if(ds.wdays!=null)keep(()=>{S.days=+ds.wdays;S.dv=1;S.dlong=0;if(!S.days)S.quick=0});
 else if(ds.dlong!=null)keep(()=>{S.dlong=1;S.dv=1;S.days=S.lg});
 else if(ds.nt)keep(()=>{S.lg=Math.max(4,Math.min(14,S.lg+ +ds.nt));S.days=S.lg});
 else if(ds.next!=null)goStep(S.step+1);
 else if(ds.back!=null)goStep(S.step-1);
 else if(ds.goto!=null)goStep(+ds.goto);
 else if(ds.wroom)keep(()=>{S.room=ds.wroom});
 else if(ds.wmeal!=null)keep(()=>{const m=MEALS[+ds.wmeal];S.plan=m[0];S.dc=m[1];S.mv=1;S.ml=0});
 else if(ds.wsel)keep(()=>{const k=ds.wsel,L=k[0]==="x"?S.sel.x:S.sel.s,i=L.indexOf(k);if(i>=0)L.splice(i,1);else L.push(k)});
 else if(ds.arr)keep(()=>{S.arr=+ds.arr;S.arrO=false});
 else if(ds.arrpick!=null)keep(()=>{S.arrO=!S.arrO;S.ciO=false});
 else if(ds.whok!=null)keep(()=>{if(S.depO&&S.days)autoAssign();S.arrO=false;S.ciO=false;S.depO=false;S.bfO=false;S.dnO=false});
 else if(ds.deppick!=null)keep(()=>{S.depO=!S.depO;S.arrO=false;S.ciO=false});
 else if(ds.depm)keep(()=>{S.dep=Object.assign({},S.dep||{},{m:ds.depm})});
 else if(ds.depclr!=null)keep(()=>{S.dep=null;S.depO=false;if(S.days)autoAssign()});
 else if(ds.ci)keep(()=>{S.ci=+ds.ci;S.ciO=false});
 else if(ds.mlpick)keep(()=>{const d=+ds.dd;if(ds.mlpick==="bf")S.bfO=S.bfO===d?false:d;else S.dnO=S.dnO===d?false:d;S.arrO=false;S.ciO=false});
 else if(ds.spadd)keep(()=>{S.spO=S.spO===ds.spadd?null:ds.spadd;S.spD=N()>1?1:0;S.spT=null;S.spS=null});
 else if(ds.spday!=null)keep(()=>{S.spD=+ds.spday});
 else if(ds.spst)keep(()=>{S.spS=+ds.spst});
 else if(ds.spcl!=null)keep(()=>{S.spO=null});
 else if(ds.spok!=null)keep(()=>{if(S.spO==null||S.spT==null)return;const d=Math.min(S.spD,N()-1);S.items[d]=S.items[d]||[];const p=D.sp[+S.spO.slice(1)];S.items[d].push({k:S.spO,at:S.spT,st:S.spS||(p.c==="f"?120:60)});S.spO=null;S.mv=1});
 else if(ds.cipick!=null)keep(()=>{S.ciO=!S.ciO;S.arrO=false});
 else if(ds.reset!=null){if(!S.rz){keep(()=>{S.rz=1});setTimeout(()=>{if(S.rz)keep(()=>{S.rz=0})},4000)}else{const z=JSON.parse(S0);Object.keys(S).forEach(k=>{if(!(k in z))delete S[k]});Object.assign(S,z);render();const t=box.querySelector(".shero");if(t)t.scrollIntoView({behavior:"smooth"})}}
 else if(ds.toreq!=null){const t=box.querySelector(".sbk");if(t)t.scrollIntoView({behavior:"smooth",block:"start"})}
 else if(ds.tosum!=null){const sm=box.querySelector(".sum");if(sm)sm.scrollIntoView({behavior:"smooth",block:"start"})}
 else if(ds.cal!=null)keep(()=>{S.cal=!S.cal});
 else if(ds.cm)keep(()=>{let[y,m]=S.cm;m+=+ds.cm;if(m<0){m=11;y--}if(m>11){m=0;y++}S.cm=[y,m]});
 else if(ds.dayPick){keep(()=>{const x=ds.dayPick;S.cal=false;if(STEPS()[S.step]!=="when"){S.date=x;return}
  if(!S.date||!S.rp||x<S.date){S.date=x;S.rp=1;S.dv=0;S.nodate=0;return}
  const n=Math.round((new Date(x+"T12:00:00")-new Date(S.date+"T12:00:00"))/864e5);S.days=Math.min(n,14);S.rp=0;S.dv=1;S.dlong=S.days>=4?1:0;if(S.dlong)S.lg=S.days;if(!S.days)S.quick=0});if(S.dv&&STEPS()[S.step]==="when")setTimeout(()=>{const nb=box.querySelector(".wznx");if(nb&&nb.getBoundingClientRect().bottom>innerHeight-90)nb.scrollIntoView({behavior:"smooth",block:"center"})},60)}
 else if(ds.sidet!=null)keep(()=>{S.sideO=!S.sideO});
 else if(ds.daytrip!=null)keep(()=>{S.days=0;S.rp=0;S.dv=1;S.dlong=0;S.quick=0});
 else if(ds.nodate2!=null){S.date=null;S.rp=0;S.nodate=1;S.dv=0;goStep(S.step+1)}
 else if(ds.rest!=null)keep(()=>{S.rest[S.day]=!S.rest[S.day];S.open=false});
 else if(ds.saveimg!=null)shioriSave("img");
 else if(ds.savepdf!=null)shioriSave("pdf");
 else if(ds.print!=null)printIt();
 else if(ds.cons!=null)keep(()=>{S.cons=!S.cons});
 else if(ds.again!=null)keep(()=>{S.fst=""});
 else if(ds.send!=null){const f=S.f;if(!(f.name||"").trim()){keep(()=>{S.fst="noname"});return}if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test((f.email||"").trim())){keep(()=>{S.fst="bad"});return}
  keep(()=>{S.fst="sending"});const body=new URLSearchParams({form:"hp-contact",lang:LG,website:"",kind:S.days?"ご宿泊について":"体験について",name:f.name||"",email:f.email,tel:f.tel||"",shiori:"1",resNo:(S.rno=S.rno||resNo()),plan:JSON.stringify(Object.assign({resNo:S.rno,date:S.date||"",nights:S.days||0,adults:S.ppl,kids:S.kid||0,infants:S.inf||0,room:S.room||"",meal:S.days?PLN():"",items:payItems()},shioriData())),message:"【旅のしおりのリクエスト】受付番号 "+S.rno+"\n"+priceLines()+(f.message?"【ご質問・ご希望】\n"+f.message+"\n\n":"")+planText()});
  // 2026-12-14 施設長の指示: スタッフへの知らせは支払いの仕組みの1通だけ(業務管理のお問い合わせには送らない)
  (D.pay?fetch(D.pay,{method:"POST",headers:{"Content-Type":"text/plain"},body:JSON.stringify({action:"request",resNo:body.get("resNo"),name:body.get("name"),email:body.get("email"),tel:body.get("tel"),lang:LG,plan:body.get("plan"),message:body.get("message")})}):fetch(D.post,{method:"POST",body:body})).then(r=>r.json()).then(j=>{if(!j.ok)throw 0;S.mailDone=f.email;S.f={};keep(()=>{S.fst="ok";S.rnoDone=S.rno;S.rno=""});setTimeout(()=>{const d=document.getElementById("sdn");if(d)d.scrollIntoView({behavior:"smooth",block:"start"})},60)}).catch(()=>keep(()=>{S.fst="ng"}))}
 else if(ds.st)keep(()=>{S[ds.st]+=+ds.v;if(S.room){const r=D.rooms.find(r=>r.k===S.room);if(S.ppl+S.kid>r.max)S.room=""}});
 else if(ds.room)keep(()=>{S.room=S.room===ds.room?"":ds.room});
 else if(ds.day)keep(()=>{S.day=+ds.day});
 else if(ds.cat)keep(()=>{S.cat=ds.cat});
 else if(ds.add)keep(()=>{const I=info(ds.add,S.day);S.sheet={k:ds.add,at:I.tf?390:"auto",a:S.ppl,c:S.kid}});
 else if(ds.sp)keep(()=>{const sh=S.sheet,k=ds.sp,mx=k==="a"?S.ppl:S.kid;sh[k]=Math.max(0,Math.min(mx,(sh[k]??mx)+ +ds.v));if(sh.a+sh.c<1)sh[k]=1});
 else if(ds.ed)keep(()=>{if(ds.dd!=null)S.day=+ds.dd;const it=S.items[S.day][+ds.ed],o=lay(S.day).out.find(o=>o.ix===+ds.ed);S.sheet={k:it.k,at:it.at!=null?it.at:(o&&!o.auto?o.s:"auto"),edit:+ds.ed,a:PA(it),c:PC(it)}});
 else if(ds.mvi!=null)keep(()=>mvItem(+ds.dd,+ds.mvi,+ds.dir));
 else if(ds.rm)keep(()=>{if(ds.dd!=null)S.day=+ds.dd;const it=S.items[S.day].splice(+ds.rm,1)[0];if(it){const L=it.k[0]==="x"?S.sel.x:S.sel.s,i=L.indexOf(it.k);if(i>=0)L.splice(i,1)}});
 else if(b.classList.contains("addb"))keep(()=>{S.open=!S.open})});
box.addEventListener("input",ev=>{const t=ev.target;if(t.closest(".scf")&&t.name){S.f[t.name]=t.value;if(S.fst&&S.fst!=="sending")S.fst=""}});
box.addEventListener("focusout",ev=>{const t=ev.target;if(t.id==="sim-date"&&t.dataset.dirty)setTimeout(()=>keep(()=>{}),0)});
/* long-press drag to rearrange */
let dg=null;const DGT=420,NODRAG=1;
function dgStart(li,x,y){if(dg)return;const r=li.getBoundingClientRect(),ph=document.createElement("li");ph.className="dgph";ph.style.height=r.height+"px";li.parentNode.insertBefore(ph,li);
 const w=document.createElement("ol");w.className="tl dgw";w.style.width=r.width+"px";w.style.left=r.left+"px";w.style.top=r.top+"px";w.appendChild(li.cloneNode(true));box.appendChild(w);li.classList.add("dgsrc");
 dg={li,w,ph,oy:y-r.top,from:+li.dataset.dd,ix:+li.dataset.di,y};if(navigator.vibrate)try{navigator.vibrate(15)}catch(e){}document.documentElement.classList.add("dging")}
function dgMove(x,y){if(!dg)return;dg.y=y;dg.w.style.top=(y-dg.oy)+"px";dg.w.style.visibility="hidden";const el=document.elementFromPoint(x,y);dg.w.style.visibility="";
 const ol=el&&el.closest?el.closest(".rday ol.tl"):null;if(ol){const cs=[...ol.children].filter(c=>c!==dg.ph&&c!==dg.li);let ref=null;for(const c of cs){const r=c.getBoundingClientRect();if(y<r.top+r.height/2){ref=c;break}}ol.insertBefore(dg.ph,ref)}
 if(y<70)scrollBy(0,-12);else if(y>innerHeight-70)scrollBy(0,12)}
function dgEnd(){if(!dg)return;const{li,w,ph,from,ix}=dg;w.remove();dg=null;document.documentElement.classList.remove("dging");const ol=ph.parentNode,day=+(ol.closest(".rday").dataset.day);
 const order=[...ol.children].filter(c=>c!==li).map(c=>c===ph?"P":(c.dataset&&c.dataset.di!=null&&+c.dataset.dd===day?+c.dataset.di:null)).filter(v=>v!==null);li.remove();ph.remove();
 keep(()=>{const src=S.items[from]||[],it=src[ix];if(!it)return;const L=S.items[day]=S.items[day]||[],keepL=order.map(v=>v==="P"?it:L[v]).filter(Boolean);
  if(from!==day){src.splice(ix,1);if(!keepL.includes(it))keepL.push(it)}const rest=L.filter(x=>!keepL.includes(x)&&x!==it);S.items[day]=keepL.concat(rest);
  it.at=null;it.fd=1;S.mo=S.mo||{};S.mo[day]=1;if(it.k[0]==="x"&&S.pa&&S.pa[it.k]){S.pa[it.k].d=day;S.pa[it.k].t=null}})}
box.addEventListener("touchstart",ev=>{if(NODRAG)return;const li=ev.target.closest&&ev.target.closest("li[data-di]");if(!li||ev.target.closest("button,.grip")||ev.touches.length>1)return;const t=ev.touches[0],sx=t.clientX,sy=t.clientY;
 const tm=setTimeout(()=>{dgStart(li,sx,sy)},DGT),cancel=e=>{const u=e.touches&&e.touches[0];if(!dg&&u&&Math.hypot(u.clientX-sx,u.clientY-sy)>8){clearTimeout(tm);cl()}},
 cl=()=>{li.removeEventListener("touchmove",cancel);removeEventListener("touchend",fin);removeEventListener("touchcancel",fin)},fin=()=>{clearTimeout(tm);cl();dgEnd()};
 li.addEventListener("touchmove",cancel,{passive:true});addEventListener("touchend",fin);addEventListener("touchcancel",fin)},{passive:true});
document.addEventListener("touchmove",ev=>{if(!dg||dg.ptr)return;ev.preventDefault();const t=ev.touches[0];dgMove(t.clientX,t.clientY)},{passive:false});
box.addEventListener("mousedown",ev=>{if(NODRAG)return;const li=ev.target.closest&&ev.target.closest("li[data-di]");if(!li||ev.target.closest("button,.grip")||ev.button)return;ev.preventDefault();const sx=ev.clientX,sy=ev.clientY,tm=setTimeout(()=>dgStart(li,sx,sy),DGT);
 const mv=e=>{if(dg)dgMove(e.clientX,e.clientY);else if(Math.hypot(e.clientX-sx,e.clientY-sy)>6)clearTimeout(tm)},up=()=>{clearTimeout(tm);removeEventListener("mousemove",mv);removeEventListener("mouseup",up);dgEnd()};
 addEventListener("mousemove",mv);addEventListener("mouseup",up)});
box.addEventListener("pointerdown",ev=>{if(NODRAG)return;const g=ev.target.closest&&ev.target.closest(".grip");if(!g)return;const li=g.closest("li[data-di]");if(!li)return;ev.preventDefault();try{g.setPointerCapture(ev.pointerId)}catch(e){}dgStart(li,ev.clientX,ev.clientY);
 const mv=e=>{if(e.pointerId===ev.pointerId){e.preventDefault();dgMove(e.clientX,e.clientY)}},up=e=>{if(e.pointerId!==ev.pointerId)return;g.removeEventListener("pointermove",mv);g.removeEventListener("pointerup",up);g.removeEventListener("pointercancel",up);dgEnd()};
 g.addEventListener("pointermove",mv);g.addEventListener("pointerup",up);g.addEventListener("pointercancel",up)});
box.addEventListener("click",ev=>{if(ev.target.closest&&ev.target.closest("[data-next],[data-whok],[data-goto],[data-back]"))box.querySelectorAll(".whw[data-mv]").forEach(w=>whSet(w))},true);
box.addEventListener("contextmenu",ev=>{if(ev.target.closest&&ev.target.closest("li[data-di]"))ev.preventDefault()});
box.addEventListener("change",ev=>{const t=ev.target;if(t.dataset&&(t.dataset.pd!=null||t.dataset.ptm!=null)){const k=t.dataset.pd||t.dataset.ptm;S.pa=S.pa||{};const o=S.pa[k]=Object.assign({a:PAK(k),c:PCK(k)},S.pa[k]||{});if(t.dataset.pd!=null){o.d=t.value===""?null:+t.value;if(o.d===0&&S.days&&o.t!=null&&(o.t<CI()*60||o.t>1020))o.t=null;keep(()=>{});return}else o.t=t.value===""?null:+t.value;SV();return}if(t.id==="sim-nights"){keep(()=>{S.lg=Math.max(4,Math.min(14,Math.round(+t.value)||4));S.days=S.lg});return}if(t.id==="sim-date"){S.date=t.value;if(document.activeElement===t)t.dataset.dirty=1;else keep(()=>{})}else if(t.id==="sim-arr")keep(()=>{S.arr=+t.value})});
document.addEventListener("keydown",ev=>{if(ev.key==="Escape"&&S.sheet)keep(()=>{S.sheet=null})});
try{const q=new URLSearchParams(location.search).get("plan"),P0=PLANP[q];if(P0){localStorage.removeItem("mh-sim");Object.assign(S,JSON.parse(S0));S.sel={x:[],s:[]};S.pa={};P0.x.forEach(([n,d,t])=>{const i=D.ex.findIndex(e=>e.k===n);if(i>=0){S.sel.x.push("x"+i);S.pa["x"+i]={d:d,t:t}}});P0.s.forEach(n=>{const i=D.sp.findIndex(p=>p.nj===n);if(i>=0)S.sel.s.push("s"+i)});S.plan=P0.plan;S.dc="kappo";S.mv=1;S.fromPlan=P0.t;S.fromFree=!!P0.free;if(P0.ci)S.ci=P0.ci;S.fromOpt=!!P0.opt;history.replaceState(null,"",location.pathname+"#sim")}}catch(e){}
try{const sv=S.fromPlan?null:JSON.parse(localStorage.getItem("mh-sim")||"null");if(sv&&sv.s&&Date.now()-sv.t<7*864e5)Object.assign(S,sv.s,{sheet:null,cal:false,fst:"",cons:false,fresh:null,f:{},rz:0});const back=!!sessionStorage.getItem("mh-sim-back"),y=+sessionStorage.getItem("mh-sim-y")||0;sessionStorage.removeItem("mh-sim-back");if(back&&y)setTimeout(()=>scrollTo(0,y),120)}catch(e){}
box.addEventListener("click",ev=>{const a=ev.target.closest("a[data-leave]");if(!a)return;SV();try{if(a.host!==location.host)return;sessionStorage.setItem("mh-sim-back",a.pathname);sessionStorage.setItem("mh-sim-y",String(scrollY))}catch(e){}},true);
S.quick=0;if(S.step>=STEPS().length)S.step=STEPS().length-1;render()}</script>'''
    PL_ = {k: dict(v, t=I18.t1(v['t'], lang, 'planp')) for k, v in PLANP.items()}
    js = I18.tr(js.replace('__I18N__', I18.helper(lang)).replace('__LG__', lang), lang, 'sim-js')
    js = js.replace('__DATA__', data).replace('const D=', 'const PLANP=' + _j.dumps(PL_, ensure_ascii=False) + ',D=', 1)
    return I18.tr(css, lang, 'sim-css') + '<div class="sim" id="simbox"></div>' + js
