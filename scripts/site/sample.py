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
 ('yukkuri', 'ゆっくり阿蘇を楽しむ', ['阿蘇の景色と、宿で過ごす時間を中心に。', '体験はひとつだけ選んで。'], [
  [('13:30', '大観峰', '外輪山の展望所から、阿蘇五岳とカルデラを望みます。鳴鳳堂まで車で約30分です。', None, 'around.html', '周辺情報を見る'),
   ('15:00', 'ご到着', 'フロントで受付をして、一棟貸しの宿泊棟へ。お部屋の鍵は暗証番号式です。', 'images/zz/shikichi2.webp', None, None),
   ('16:00', 'お部屋で過ごす', '一棟貸しの宿泊棟で、夕食までの時間をゆっくりと。檜風呂は、阿蘇の水を沸かしたお湯です（温泉ではありません）。', 'images/yado/seiseisya-0.webp', 'yado.html', 'お宿を見る'),
   ('18:30', '夕食', '料亭 鳴鳳堂で、四季の食材を生かした割烹料理を。目の前で職人が握る鮨のコースもお選びいただけます。', 'images/restaurant/kaiseki.jpg', 'shoku.html', '料亭を見る')],
  [('8:00', '朝食', '料亭で、和朝食をご用意します。', 'images/restaurant/breakfast.webp', None, None),
   ('9:30', '茶道', '茶室「青蓮舎」で一服のお茶をいただき、お茶の点て方と礼法を学びます（60分）。', 'images/experience/sadou.webp', 'taiken-chado.html', '茶道の体験を見る'),
   ('11:00', 'ご出発', '帰り道に、阿蘇神社（車で約20分）へ立ち寄ることもできます。事前にご連絡いただければ、JR市ノ川駅・阿蘇駅まで無料でお送りします。', None, 'around.html', '周辺情報を見る')]]),
 ('sukoshi', '少し体験する', ['宿とお食事に、体験をふたつ。', '初めての方にも参加しやすい組み合わせです。'], [
  [('15:00', 'ご到着', 'フロントで受付をして、一棟貸しの宿泊棟へ。お部屋の鍵は暗証番号式です。', 'images/zz/shikichi2.webp', None, None),
   ('16:00', '弓道', '弓道着に着替え、的まで28メートルの弓道場へ。指導者のもとで、ご自身の手で矢を放ちます（60分）。', 'images/experience/kyudo-shido.webp', 'taiken-kyudo.html', '弓道の体験を見る'),
   ('17:30', 'お風呂', 'お泊まりの棟の檜風呂へ。阿蘇の水を沸かしたお湯です（温泉ではありません）。', 'images/yado/korokan-0.webp', 'yado.html', 'お宿を見る'),
   ('18:30', '夕食', '料亭 鳴鳳堂で、四季の食材を生かした割烹料理を。目の前で職人が握る鮨のコースもお選びいただけます。', 'images/restaurant/kaiseki.jpg', 'shoku.html', '料亭を見る')],
  [('8:00', '朝食', '料亭で、和朝食をご用意します。', 'images/restaurant/breakfast.webp', None, None),
   ('9:30', '茶道', '茶室「青蓮舎」で一服のお茶をいただき、お茶の点て方と礼法を学びます（60分）。', 'images/experience/sadou.webp', 'taiken-chado.html', '茶道の体験を見る'),
   ('11:00', 'ご出発', '事前にご連絡いただければ、JR市ノ川駅・阿蘇駅まで無料でお送りします。', None, 'access.html', 'アクセスを見る')]]),
 ('jikkuri', 'じっくり体験する', ['到着した日から体験を重ねて。', '武道も、茶も、太鼓も、滝行も。'], [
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

def day_page(P):
    def ol(items):
        return '<ol class="day">' + ''.join(f'<li class="f"><time>{t}</time><div><h3>{E(h)}</h3>' + (f'<figure><img src="{P}{img}" alt="{E(h)}" loading="lazy"></figure>' if img else '') + f'<p>{E(p)}</p>' + (f'<a class="lk2" href="{href}">{E(lb)}</a>' if href else '') + '</div></li>' for t, h, p, img, href, lb in items) + '</ol>'
    tabs = ''.join(f'<button type="button" role="tab" id="dt-{k}" aria-controls="dp-{k}" aria-selected="{str(i == 1).lower()}">{E(n)}</button>' for i, (k, n, _, _) in enumerate(DAYS))
    panes = ''.join(f'<section class="dpane" id="dp-{k}" role="tabpanel" aria-labelledby="dt-{k}"' + ('' if i == 1 else ' hidden') + '>'
                    + f'<p class="dlead">' + ''.join(f'<span class="nw">{E(x)}</span>' for x in lead) + '</p>'
                    + f'<h2 class="dayh">一日目</h2>{ol(d1)}<h2 class="dayh">二日目</h2>{ol(d2)}</section>' for i, (k, n, lead, (d1, d2)) in enumerate(DAYS))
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
            '<section class="lead f"><p><span class="nw">武道場も、茶室も、大太鼓も、</span><span class="nw">宿も、料亭も、</span><span class="nw">ひとつの敷地の中にあります。</span></p><p><span class="nw">過ごし方に合わせた一泊二日を、</span><span class="nw">三つの例でご紹介します。</span></p></section>'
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
