# -*- coding: utf-8 -*-
"""2026-12-13 施設長の指示: 「魅力が伝わり、予約につながる」ための改善のサンプル(確認用)。
gen.py に --sample を付けたときだけ使う。本番のページは変わらない。日本語のみ。"""
import html
E = html.escape

# 体験ごとの「情景」: 手順の前に、何をするのかが目に浮かぶ一文(事実のみ)
SCENE = {
 'samurai': ['武道着に着替え、', '居合道、茶の湯、弓道を順に体験し、', '最後に大太鼓を打ち鳴らします。'],
 'kyudo':   ['弓道着に着替え、', '的まで28メートルの弓道場に立ちます。', '射法八節を一つずつ学び、', '最後はご自身の手で矢を放ちます。'],
 'iaido':   ['武道着に着替え、', '刀の扱いと礼法を学びます。', 'いくつかの型を稽古し、', '最後はご自身で演武をします。'],
 'kendo':   ['武道着に着替え、', '武道場で基本の刀法と刀礼を学びます。', '最後は防具をつけて、実践します。'],
 'karate':  ['空手着に着替え、', '武道場で礼法と突きなどの基本動作、', '型を学びます。'],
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

CSS = """<style id="smp">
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
</style><div class="smp-tag" aria-hidden="true">サンプル（確認用）</div>"""

# 予約・電話・フォームのタップを記録する(見た目は変わらない)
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
DAYS = [
 ('yukkuri', '阿蘇観光', ['阿蘇の景色と、宿で過ごす時間を中心に。', '体験はひとつだけ選んで。'], [
  [('13:30', '大観峰', '外輪山の展望所から、阿蘇五岳とカルデラを望みます。鳴鳳堂まで車で約30分です。', None, 'around.html', '周辺情報を見る'),
   ('15:00', 'ご到着', 'フロントで受付をして、一棟貸しの宿泊棟へ。お部屋の鍵は暗証番号式です。', 'images/zz/shikichi2.webp', None, None),
   ('16:00', 'お部屋で過ごす', '一棟貸しの宿泊棟で、夕食までの時間をゆっくりと。檜風呂は、阿蘇の水を沸かしたお湯です（温泉ではありません）。', 'images/yado/seiseisya-0.webp', 'yado.html', 'お宿を見る'),
   ('18:30', '夕食', '料亭 鳴鳳堂で、四季の食材を生かした割烹料理を。目の前で職人が握る鮨のコースもお選びいただけます。', 'images/restaurant/kaiseki.jpg', 'shoku.html', '料亭を見る')],
  [('8:00', '朝食', '料亭で、和朝食をご用意します。', 'images/restaurant/breakfast.webp', None, None),
   ('9:30', '茶道', '茶室「青蓮舎」で一服のお茶をいただき、お茶の点て方と礼法を学びます（60分）。', 'images/experience/sadou.webp', 'taiken-chado.html', '茶道の体験を見る'),
   ('11:00', 'ご出発', '帰り道に、阿蘇神社（車で約20分）へ立ち寄ることもできます。事前にご連絡いただければ、JR市ノ川駅・阿蘇駅まで無料でお送りします。', None, 'around.html', '周辺情報を見る')]]),
 ('sukoshi', 'ちょっと体験', ['宿とお食事に、体験をふたつ。', '初めての方にも参加しやすい組み合わせです。'], [
  [('15:00', 'ご到着', 'フロントで受付をして、一棟貸しの宿泊棟へ。お部屋の鍵は暗証番号式です。', 'images/zz/shikichi2.webp', None, None),
   ('16:00', '弓道', '弓道着に着替え、的まで28メートルの弓道場へ。指導者のもとで、ご自身の手で矢を放ちます（60分）。', 'images/experience/kyudo-shido.webp', 'taiken-kyudo.html', '弓道の体験を見る'),
   ('17:30', 'お風呂', 'お泊まりの棟の檜風呂へ。阿蘇の水を沸かしたお湯です（温泉ではありません）。', 'images/yado/korokan-0.webp', 'yado.html', 'お宿を見る'),
   ('18:30', '夕食', '料亭 鳴鳳堂で、四季の食材を生かした割烹料理を。目の前で職人が握る鮨のコースもお選びいただけます。', 'images/restaurant/kaiseki.jpg', 'shoku.html', '料亭を見る')],
  [('8:00', '朝食', '料亭で、和朝食をご用意します。', 'images/restaurant/breakfast.webp', None, None),
   ('9:30', '茶道', '茶室「青蓮舎」で一服のお茶をいただき、お茶の点て方と礼法を学びます（60分）。', 'images/experience/sadou.webp', 'taiken-chado.html', '茶道の体験を見る'),
   ('11:00', 'ご出発', '事前にご連絡いただければ、JR市ノ川駅・阿蘇駅まで無料でお送りします。', None, 'access.html', 'アクセスを見る')]]),
 ('jikkuri', 'じっくり体験', ['到着した日から体験を重ねて。', '武道も、茶も、太鼓も、滝行も。'], [
  [('12:30', 'ご到着', 'フロントで体験の受付をします。', 'images/zz/shikichi2.webp', None, None),
   ('13:00', '侍体験', '武道着に着替え、居合道・茶の湯・弓道・大太鼓を順に体験します（約3時間）。', 'images/experience/samurai.webp', 'taiken-samurai.html', '侍体験を見る'),
   ('16:00', 'チェックイン', '一棟貸しの宿泊棟へ。檜風呂は、阿蘇の水を沸かしたお湯です（温泉ではありません）。', 'images/yado/korokan-0.webp', 'yado.html', 'お宿を見る'),
   ('18:30', '夕食', '料亭 鳴鳳堂で、目の前で職人が握る鮨割烹コースを。', 'images/restaurant/kaiseki.jpg', 'shoku.html', '料亭を見る')],
  [('7:00', '滝行', '朝7時から滝行にご参加いただけます。滝行の服に着替えてお滝場へ。講師の手本のあと、ご自身で滝に入り、呼吸と心を整えます（60分）。ご宿泊のお客様は、この朝の滝行に無料でご参加いただけます（前日までにお知らせください）。ほかの時間をご希望の場合は、ご相談ください。', 'images/experience/takigyo.webp', 'taiken-takigyo.html', '滝行の体験を見る'),
   ('8:00', '朝食', '料亭で、和朝食をご用意します。', 'images/restaurant/breakfast.webp', None, None),
   ('9:30', '盆石', '黒い盆の上に、白い砂と石で景色を描きます。講師の手本を見てから、ご自身で形を決めて作ります（60分）。', 'images/experience/bonseki.webp', 'taiken-bonseki.html', '盆石の体験を見る'),
   ('11:00', 'ご出発', '事前にご連絡いただければ、JR市ノ川駅・阿蘇駅まで無料でお送りします。', None, 'access.html', 'アクセスを見る')]]),
]
DAY = [x for _, _, _, ds in DAYS[1:2] for d in ds for x in d]

def day_page(P, exps=None):
    def ol(items):
        return '<ol class="day">' + ''.join(f'<li class="f"><time>{t}</time><div><h3>{E(h)}</h3>' + (f'<figure><img src="{P}{img}" alt="{E(h)}" loading="lazy"></figure>' if img else '') + f'<p>{E(p)}</p>' + (f'<a class="lk2" href="{href}">{E(lb)}</a>' if href else '') + '</div></li>' for t, h, p, img, href, lb in items) + '</ol>'
    tabs = ''.join(f'<button type="button" role="tab" id="dt-{k}" aria-controls="dp-{k}" aria-selected="{str(i == 1).lower()}">{E(n)}</button>' for i, (k, n, _, _) in enumerate(DAYS)) + '<button type="button" role="tab" id="dt-sim" aria-controls="dp-sim" aria-selected="false">予定を組み立てる</button>'
    panes = ''.join(f'<section class="dpane" id="dp-{k}" role="tabpanel" aria-labelledby="dt-{k}"' + ('' if i == 1 else ' hidden') + '>'
                    + f'<p class="dlead">' + ''.join(f'<span class="nw">{E(x)}</span>' for x in lead) + '</p>'
                    + f'<h2 class="dayh">一日目</h2>{ol(d1)}<h2 class="dayh">二日目</h2>{ol(d2)}</section>' for i, (k, n, lead, (d1, d2)) in enumerate(DAYS)) + '<section class="dpane" id="dp-sim" role="tabpanel" aria-labelledby="dt-sim" hidden>' + (sim_html(exps) if exps else '') + '</section>'
    css = ('<style>.dtabs{display:flex;justify-content:center;flex-wrap:wrap;gap:6px 26px;margin:6px 0 clamp(30px,5vh,46px)}'
           '.dtabs button{font:inherit;font-weight:300;font-size:15px;letter-spacing:.16em;color:var(--kami2);background:linear-gradient(#c2a165,#c2a165) 50% 100%/0 1px no-repeat;border:0;padding:10px 2px 12px;cursor:pointer;transition:color .3s,background-size .4s;touch-action:manipulation}'
           '.dtabs button[aria-selected=true]{color:var(--kami);background-size:100% 1px}.dtabs button:focus-visible{outline:1px solid var(--kin);outline-offset:4px}'
           '.dlead{text-align:center;margin:0 0 6px;font-size:15px;line-height:2.1;letter-spacing:.08em;color:#ddd4c2}.dpane .dayh{margin-top:clamp(30px,5vh,48px)}.dpane .day li{opacity:1;transform:none}'
           '@media (max-width:600px){.dtabs{flex-direction:column;align-items:center;gap:2px}}@media (min-width:1025px){.dtabs button{font-size:18px}.dlead{font-size:18px}}</style>')
    js = ('<script>{const b=[...document.querySelectorAll(".dtabs button")],go=(k,sc)=>{b.forEach(x=>{const on=x.id==="dt-"+k;x.setAttribute("aria-selected",on);document.getElementById(x.getAttribute("aria-controls")).hidden=!on});'
          'if(sc)document.querySelector(".dtabs").scrollIntoView({behavior:"smooth",block:"start"})};'
          'b.forEach(x=>x.addEventListener("click",()=>{const k=x.id.slice(3);go(k,false);history.replaceState(null,"","#"+k)}));'
          'const h=location.hash.slice(1);if(h&&document.getElementById("dt-"+h))go(h,false)}</script>')
    return (f'<section class="ph2"><small>A DAY AT MEIHODO</small><h1>鳴鳳堂での一日</h1></section><main class="wrap">'
            '<section class="lead f"><p><span class="nw">武道場も、茶室も、大太鼓も、</span><span class="nw">宿も、料亭も、</span><span class="nw">ひとつの敷地の中にあります。</span></p><p><span class="nw">過ごし方に合わせた一泊二日を、</span><span class="nw">三つの例でご紹介します。</span></p><p><span class="nw">ご自分で予定を組み立てることもできます。</span></p></section>'
            '<i class="sen" aria-hidden="true"></i>'
            f'{css}<div class="dtabs f" role="tablist" aria-label="過ごし方">{tabs}</div>{panes}{js}'
            + '<ul class="notes f"><li>上の過ごし方は一例です。体験は10種類からお選びいただけます。</li><li>体験は、チェックインの前やチェックアウトの後にもご参加いただけます。チェックアウトの日の体験は、次のご予約の状況により、レイトチェックアウトでご参加いただける場合と、チェックアウトを済ませてからご参加いただく場合があります。</li><li>体験とお食事は、事前のご予約が必要です。お食事は、ご宿泊の3日前までにお知らせください。</li><li>ご予約の状況により、ご希望に添えない場合があります。</li><li>ご宿泊されない方も、体験のみ・お食事のみでご利用いただけます。居合道・茶の湯・弓道・大太鼓を通して体験する「侍体験」（約3時間）もあります。</li></ul>'
            '<section class="book f"><p><span class="nw">お泊まりの棟とお食事を選んで、</span><span class="nw">ご予約いただけます。</span></p>'
            '<a class="bk bka" href="plans.html"><span class="m">宿泊プランを見る</span><span class="s">空き状況を見る　→</span></a>'
            '<div class="qa"><div class="qd" aria-hidden="true"><i></i><b></b><i></i></div><p><span class="nw">体験の組み合わせや日程のご相談は、</span><span class="nw">どうぞお気軽にお尋ねください。</span></p>QAROW</div></section></main>')

# 2026-12-13 施設長の指示:「鳴鳳堂について」の上の文章は、一か所に滞在しながらさまざまな日本文化を体験できる魅力をもっと伝える
ABOUT_LINK = (''
              + '<p style="margin-top:26px"><a class="lk3" href="ichinichi.html">鳴鳳堂での一日を見る</a></p>'
              + '<style>.lk3{display:inline-block;padding:6px 2px 10px;font-size:14px;letter-spacing:.22em;color:var(--kami);background:linear-gradient(#c2a165,#c2a165) 50% 100%/100% 1px no-repeat}</style>')

# 2026-12-13 施設長の指示: トップの「鳴鳳堂」の欄(見出しは「鳴鳳堂」のまま)の文章も、滞在しながら体験できる魅力を伝える
# TOP_ABOUT / ABOUT_LEAD の文章は 2026-12-13 に本番へ反映済み(content_*.py)


# 2026-12-13 施設長の指示: 「鳴鳳堂での一日」に、自分で滞在の予定を組み立てるシミュレーションを加える(まずサンプル)
# 観光の車の時間は周辺情報ページと同じ(ROAD=Googleマップの道のり、無ければ周辺情報の目安)。鳴鳳堂からの往復で計算する。
def sim_html(exps):
    import json as _j, re as _re, near as _n
    ex = []
    for o in exps:
        d = o.get('dur') or '60分'
        m = _re.search(r'(\d+)\s*時間', d); mins = int(m.group(1)) * 60 if m else int(_re.search(r'(\d+)', d).group(1))
        kid = [v for l, v in o['price'] if l.startswith('子ども')]
        grp = [v for l, v in o['price'] if '4名' in l]
        ex.append({'k': o['s'], 'n': o['n'], 'm': mins, 'p': o['price'][0][1], 'c': kid[0] if kid else None, 'g4': grp[0] if grp else None})
    cat = {'s': '観光', 'o': '温泉', 'a': 'アクティビティ', 'e': '昼食（周辺のお店）', 'f': '少し足をのばして'}
    sp = []
    for o in _n.items():
        if o['c'] not in cat or o['n']['ja'] in _n.CLOSED: continue
        r = _n.ROAD.get(o['n']['ja'])
        mins = r[1] if r else o['m']
        if not mins: continue
        sp.append({'c': o['c'], 'n': o['n']['ja'], 'm': mins, 'st': 60 if o['c'] != 'e' else 60})
    data = _j.dumps({'ex': ex, 'sp': sp, 'cat': cat}, ensure_ascii=False)
    css = ('<style>.sim{max-width:760px;margin:0 auto}.sim .row{display:flex;flex-wrap:wrap;gap:12px 22px;justify-content:center;align-items:center;margin:0 0 22px}'
           '.sim label{font-size:14px;letter-spacing:.1em;color:var(--kami2)}.sim select{font:inherit;font-size:15px;color:var(--kami);background:rgba(255,255,255,.04);border:1px solid rgba(194,161,101,.35);border-radius:0;padding:10px 12px;min-height:44px;margin-left:8px}'
           '.sim .dcard{border-top:1px solid rgba(194,161,101,.25);padding:22px 0 8px;margin-top:10px}.sim .dcard h3{margin:0 0 14px;text-align:center;font-weight:300;font-size:16px;letter-spacing:.4em;color:var(--kin)}'
           '.sim ul{list-style:none;margin:0;padding:0}.sim li{display:grid;grid-template-columns:96px minmax(0,1fr) auto;gap:4px 14px;align-items:start;padding:12px 2px;border-bottom:1px solid rgba(194,161,101,.12)}'
           '.sim li time{font:400 15px/1.6 "Cormorant Garamond","Noto Serif JP",serif;color:var(--kin);letter-spacing:.04em}.sim li b{font-weight:400;font-size:15px;letter-spacing:.1em;color:var(--kami)}'
           '.sim li small{display:block;font-size:12.5px;line-height:1.8;color:var(--kami2);letter-spacing:.04em}.sim li.fx b{color:#cfc5b2}.sim li .ops{display:flex;gap:2px}'
           '.sim li .ops button{font:inherit;font-size:14px;color:var(--kami2);background:none;border:0;min-width:36px;min-height:36px;cursor:pointer}.sim li .ops button:hover{color:var(--kami)}'
           '.sim .warn{color:#e3a26b}.sim .add{display:flex;justify-content:center;margin:16px 0 6px}.sim .add select{margin:0;max-width:100%}'
           '.sim .sum{margin:30px 0 0;padding:22px 0;border-top:1px solid rgba(194,161,101,.35);text-align:center;font-size:14.5px;line-height:2.1;letter-spacing:.06em;color:#ddd4c2}.sim .sum b{color:var(--kin);font-weight:400}'
           '@media (max-width:600px){.sim li{grid-template-columns:78px minmax(0,1fr) auto}.sim select{margin:6px 0 0;width:100%}.sim .row label{width:100%;text-align:center}}</style>')
    js = r'''<script>{const D=__DATA__,box=document.getElementById("simbox"),S={days:2,ppl:2,kid:0,inf:0,arr:13,dinner:true,bf:true,plan:{}};
const hm=m=>{const h=Math.floor(m/60),mm=m%60;return h+":"+String(mm).padStart(2,"0")},E=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const opt=()=>{let o='<option value="">＋ 予定を足す</option><optgroup label="体験">'+D.ex.map((e,i)=>'<option value="x'+i+'">'+E(e.n)+'（'+(e.m>=60&&e.m%60==0&&e.m>60?'約'+e.m/60+'時間':e.m+'分')+'）</option>').join("")+'</optgroup>';
 for(const c of ["s","o","a","e","f"]){const l=D.sp.map((s,i)=>[s,i]).filter(([s])=>s.c===c);if(l.length)o+='<optgroup label="'+E(D.cat[c])+'">'+l.map(([s,i])=>'<option value="s'+i+'">'+E(s.n)+'（車で片道約'+s.m+'分）</option>').join("")+'</optgroup>'}return o};
const exAd=e=>(e.g4&&S.ppl>=4?e.g4:e.p),exCost=e=>exAd(e)*S.ppl+(S.kid&&e.c?e.c*S.kid:0),exNote=e=>"大人"+S.ppl+"名 ¥"+(exAd(e)*S.ppl).toLocaleString()+(S.kid?(e.c?"・子ども"+S.kid+"名 ¥"+(e.c*S.kid).toLocaleString():"・子どもの料金はお問い合わせください"):"")+(S.inf?"・7歳未満"+S.inf+"名 無料":"");const N=()=>S.days===0?1:S.days+1;
function lay(d){const n=N(),stay=S.days>0,first=d===0,last=d===n-1,fx=[],items=(S.plan[d]||[]),out=[],w=[];
 if(stay&&first)fx.push({s:15*60,e:15*60,n:"チェックイン",note:"一棟貸しの宿泊棟へ"});
 if(stay&&!first&&S.bf)fx.push({s:8*60,e:9*60,n:"朝食",note:"料亭で和朝食（7:30〜9:00）"});
 if(stay&&!last&&S.dinner)fx.push({s:18*60+30,e:20*60,n:"夕食",note:"料亭 鳴鳳堂（18:30〜20:00）"});
 if(stay&&last)fx.push({s:11*60,e:11*60,n:"チェックアウト",note:"体験はチェックアウトの後にもご参加いただけます"});
 let cur=first?S.arr*60:(S.bf?9*60:8*60);const start=cur;
 const place=(dur,fixedAt)=>{if(fixedAt!=null)return fixedAt;let t=cur;for(let g=0;g<20;g++){const hit=fx.find(f=>f.e>f.s&&t<f.e&&t+dur>f.s);if(!hit)break;t=hit.e}return t};
 items.forEach((it,ix)=>{let dur,lab,note,at=null;
  if(it[0]==="x"){const e=D.ex[+it.slice(1)];dur=e.m;lab=e.n;note=(e.k==="takigyo"&&stay&&!first?"ご宿泊のお客様は朝7時の回が無料（前日までにお知らせください）":"体験 "+exNote(e));if(e.k==="takigyo"&&stay&&!first)at=7*60}
  else{const s=D.sp[+it.slice(1)];const st=s.c==="e"?60:(s.c==="f"?120:60);dur=s.m*2+st;lab=s.n;note="車で片道約"+s.m+"分・現地で約"+st+"分（鳴鳳堂からの往復）"}
  const t=place(dur,at);out.push({s:t,e:t+dur,n:lab,note:note,ix:ix,x:it[0]==="x"});if(at==null)cur=t+dur;
  if(at!=null&&fx.concat(out.slice(0,-1)).some(f=>f.e>f.s&&t<f.e&&t+dur>f.s))w.push(lab+"が、ほかの予定と重なっています。")});
 const all=out.concat(fx.map(f=>Object.assign({fx:1},f))).sort((a,b)=>a.s-b.s||(a.fx?-1:1));
 if(stay&&!last&&S.dinner&&out.some(o=>o.s<18*60+30&&o.e>18*60+30))w.push("夕食（18:30）の前に終わらない予定があります。");
 if(all.length&&Math.max(...all.map(a=>a.e))>21*60)w.push("21時を過ぎる予定があります。");
 if(stay&&first&&out.some(o=>o.s>=15*60&&o.s<15*60+1))0;
 return {all,w,start}}
function render(){const n=N();let h="";let price=0,drive=0;
 for(let d=0;d<n;d++){const L=lay(d);(S.plan[d]||[]).forEach(it=>{if(it[0]==="x"){const e=D.ex[+it.slice(1)];if(!(e.k==="takigyo"&&S.days>0&&d>0))price+=exCost(e)}else drive+=D.sp[+it.slice(1)].m*2});
  h+='<div class="dcard"><h3>'+(S.days===0?"日帰り":(d+1)+"日目")+'</h3>'+(d===0?'<div class="row"><label>到着の時刻<select data-a="arr">'+[9,10,11,12,13,14,15].map(x=>'<option value="'+x+'"'+(x===S.arr?" selected":"")+'>'+x+':00</option>').join("")+'</select></label></div>':'')+'<ul>'+
  L.all.map(a=>'<li class="'+(a.fx?"fx":"")+'"><time>'+hm(a.s)+(a.e>a.s?"〜"+hm(a.e):"")+'</time><div><b>'+E(a.n)+'</b><small>'+E(a.note)+'</small></div><div class="ops">'+(a.fx?"":'<button type="button" data-u="'+d+','+a.ix+'" aria-label="前へ">↑</button><button type="button" data-r="'+d+','+a.ix+'" aria-label="外す">×</button>')+'</div></li>').join("")+
  (L.all.length?"":'<li><span></span><small>下から予定を足してください。</small><span></span></li>')+'</ul>'+(L.w.length?'<p class="warn">'+L.w.map(E).join("<br>")+'</p>':'')+'<div class="add"><select data-add="'+d+'">'+opt()+'</select></div></div>'}
 h+='<div class="sum">体験の料金の目安（大人'+S.ppl+'名'+(S.kid?'・子ども'+S.kid+'名':'')+(S.inf?'・7歳未満'+S.inf+'名':'')+'）：<b>¥'+price.toLocaleString()+'</b>（税込）<br>観光の車の時間：合計 約'+Math.floor(drive/60)+'時間'+drive%60+'分<br><small style="color:var(--kami2)">時刻は目安です。体験の時間は予約の状況により変わります。宿泊・お食事の料金は含みません。</small></div>';
 document.getElementById("simdays").innerHTML=h}
box.addEventListener("change",ev=>{const t=ev.target;if(t.dataset.add!=null&&t.value){const d=+t.dataset.add;(S.plan[d]=S.plan[d]||[]).push(t.value);render()}else if(t.dataset.a==="arr"){S.arr=+t.value;render()}else if(t.id==="sim-days"){S.days=+t.value;render()}else if(t.id==="sim-ppl"){S.ppl=+t.value;render()}else if(t.id==="sim-kid"){S.kid=+t.value;render()}else if(t.id==="sim-inf"){S.inf=+t.value;render()}else if(t.id==="sim-din"){S.dinner=t.checked;render()}});
box.addEventListener("click",ev=>{const b=ev.target.closest("button");if(!b)return;if(b.dataset.r){const[d,i]=b.dataset.r.split(",").map(Number);S.plan[d].splice(i,1);render()}else if(b.dataset.u){const[d,i]=b.dataset.u.split(",").map(Number);if(i>0){const p=S.plan[d];[p[i-1],p[i]]=[p[i],p[i-1]];render()}}});
render()}</script>'''.replace('__DATA__', data)
    head = ('<div class="row"><label>滞在<select id="sim-days"><option value="0">日帰り</option><option value="1">1泊2日</option><option value="2" selected>2泊3日</option></select></label>'
            '<label>大人<select id="sim-ppl">' + ''.join(f'<option value="{i}"' + (' selected' if i == 2 else '') + f'>{i}名</option>' for i in range(1, 9)) + '</select></label>'
            '<label>子ども（小学生）<select id="sim-kid">' + ''.join(f'<option value="{i}">{i}名</option>' for i in range(0, 7)) + '</select></label>'
            '<label>7歳未満<select id="sim-inf">' + ''.join(f'<option value="{i}">{i}名</option>' for i in range(0, 7)) + '</select></label>'
            '<label><input type="checkbox" id="sim-din" checked style="accent-color:#c2a165;width:18px;height:18px;vertical-align:-3px;margin-right:6px">料亭で夕食</label></div>')
    return css + f'<div class="sim" id="simbox"><p class="dlead"><span class="nw">日数と、行きたい場所・受けたい体験を選ぶと、</span><span class="nw">時刻と車の時間を計算します。</span></p>{head}<div id="simdays"></div></div>' + js
