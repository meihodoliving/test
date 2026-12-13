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
                    + f'<h2 class="dayh">一日目</h2>{ol(d1)}<h2 class="dayh">二日目</h2>{ol(d2)}</section>' for i, (k, n, lead, (d1, d2)) in enumerate(DAYS)) + '<section class="dpane" id="dp-sim" role="tabpanel" aria-labelledby="dt-sim" hidden>' + (sim_html(exps, P) if exps else '') + '</section>'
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
def sim_html(exps, P=''):
    # 2026-12-13 施設長の指示: 「予定を組み立てる」は、かっこよく、予定を立てていてワクワクするページにする(サンプル)。
    # 宿泊の棟は、予約台帳のその日の欄が埋まっていれば満室(選べない)。体験は、その時間帯に台帳に体験が入っていれば種類を問わず「要相談」。
    # 空き状況と宿泊料金は、業務管理に読み取り専用の入口を足してから組み込む(施設長が帰宅後にログイン)。それまでは表示しない。
    import json as _j, re as _re, near as _n, content_ja as _c
    ex = []
    for o in exps:
        d = o.get('dur') or '60分'
        m = _re.search(r'(\d+)\s*時間', d); mins = int(m.group(1)) * 60 if m else int(_re.search(r'(\d+)', d).group(1))
        kid = [v for l, v in o['price'] if l.startswith('子ども')]
        grp = [v for l, v in o['price'] if '4名' in l]
        ex.append({'k': o['s'], 'n': o['n'], 'r': o.get('r', ''), 'm': mins, 'p': o['price'][0][1], 'c': kid[0] if kid else None, 'g4': grp[0] if grp else None,
                   'i': P + 'images/experience/' + o['img']})
    cat = {'s': '観光', 'o': '温泉', 'a': 'アクティビティ', 'e': '昼食', 'f': '少し遠くへ'}
    sp = []
    for o in _n.items():
        if o['c'] not in cat or o['n']['ja'] in _n.CLOSED: continue
        r = _n.ROAD.get(o['n']['ja'])
        mins = r[1] if r else o['m']
        if not mins: continue
        sp.append({'c': o['c'], 'n': o['n']['ja'], 'm': mins, 'd': o['d']['ja']})
    rooms = [{'k': r['k'], 'n': r['n'], 'r': r['r'], 'max': int(_re.search(r'\d+', r['max']).group()), 'i': P + f"images/yado/{r['k']}-0s.webp"} for r in _c.ROOMS]
    data = _j.dumps({'ex': ex, 'sp': sp, 'cat': cat, 'rooms': rooms}, ensure_ascii=False)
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
.sim .sh b{font-weight:300;font-size:17px;letter-spacing:.3em;color:var(--kami)}
.sim .sh span{margin-left:auto;font-size:12px;letter-spacing:.1em;color:var(--kami2)}
.sim .grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px 26px}
.sim .fld>label,.sim .fld>.lb{display:block;font-size:12px;letter-spacing:.22em;color:var(--kami2);margin:0 0 9px}
.sim .seg{display:flex;border:1px solid var(--g2)}
.sim .seg button{flex:1;font:inherit;font-size:14px;letter-spacing:.08em;color:var(--kami2);background:none;border:0;border-left:1px solid var(--g3);min-height:46px;padding:0 6px;cursor:pointer;transition:background .3s,color .3s;touch-action:manipulation}
.sim .seg button:first-child{border-left:0}
.sim .seg button[aria-pressed=true]{background:var(--g);color:#14120d}
.sim input[type=date]{width:100%;font:inherit;font-size:15px;letter-spacing:.06em;color:var(--kami);background:transparent;border:1px solid var(--g2);border-radius:0;min-height:46px;padding:0 12px;color-scheme:dark}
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
.sim .it.new .cd{animation:simIn .7s cubic-bezier(.2,.8,.2,1)}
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
.sim .toast{position:fixed;left:50%;bottom:26px;transform:translate(-50%,20px);opacity:0;z-index:50;background:rgba(20,18,13,.94);border:1px solid var(--g2);color:var(--kami);font-size:13px;letter-spacing:.1em;padding:12px 20px;transition:opacity .35s,transform .35s;pointer-events:none;white-space:nowrap}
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
@media (prefers-reduced-motion:reduce){.sim *{animation:none!important;transition:none!important}}
</style>'''
    js = r'''<script>{const D=__DATA__,box=document.getElementById("simbox"),
S={date:"",days:1,ppl:2,kid:0,inf:0,plan:2,room:"",arr:13,day:0,items:{},open:false,cat:"x",fresh:null};
const hm=m=>Math.floor(m/60)+":"+String(m%60).padStart(2,"0"),E=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c])),Y=n=>"¥"+n.toLocaleString();
const WK="日月火水木金土",N=()=>S.days===0?1:S.days+1,KJ=["一","二","三","四","五"];
const dlabel=d=>{if(!S.date)return"";const t=new Date(S.date+"T00:00:00");t.setDate(t.getDate()+d);return(t.getMonth()+1)+"/"+t.getDate()+"（"+WK[t.getDay()]+"）"};
const MK={s:"観",o:"湯",a:"遊",e:"食",f:"遠"},dur=m=>m>60&&m%60==0?"約"+m/60+"時間":m+"分";
const exAd=e=>(e.g4&&S.ppl>=4?e.g4:e.p),exCost=e=>exAd(e)*S.ppl+(S.kid&&e.c?e.c*S.kid:0);
const exNote=e=>"大人"+S.ppl+"名 "+Y(exAd(e)*S.ppl)+(S.kid?(e.c?"・子ども"+S.kid+"名 "+Y(e.c*S.kid):"・子どもの料金はお問い合わせください"):"")+(S.inf?"・7歳未満は無料":"");
const free=(e,d)=>e.k==="takigyo"&&S.days>0&&d>0;
function lay(d){const n=N(),stay=S.days>0,first=d===0,last=d===n-1,bf=S.plan>=1,din=S.plan===2,fx=[],out=[],w=[],items=S.items[d]||[];
 if(first&&!(stay&&S.arr>=15))fx.push({s:S.arr*60,e:S.arr*60,n:"ご到着",note:stay?"フロントで受付をします":"フロントで体験の受付をします",mk:"着"});
 if(stay&&first){const ci=Math.max(15,S.arr)*60;fx.push({s:ci,e:ci,n:"チェックイン",note:"フロントで受付をして、一棟貸しの宿泊棟へ",mk:"宿"})}
 if(stay&&!first&&bf)fx.push({s:8*60,e:9*60,n:"朝食",note:"料亭で和朝食",mk:"食"});
 if(stay&&!last&&din)fx.push({s:18*60+30,e:20*60,n:"夕食",note:"料亭 鳴鳳堂",mk:"食"});
 if(stay&&last)fx.push({s:11*60,e:11*60,n:"チェックアウト",note:"体験はチェックアウトの後にもご参加いただけます",mk:"発"});
 let cur=first?S.arr*60:(bf?9*60:8*60);
 const place=dd=>{let t=cur;for(let g=0;g<20;g++){const hit=fx.find(f=>f.e>f.s&&t<f.e&&t+dd>f.s);if(!hit)break;t=hit.e}return t};
 items.forEach((it,ix)=>{let dd,o={ix:ix,key:it};
  if(it[0]==="x"){const e=D.ex[+it.slice(1)];dd=e.m;o.n=e.n;o.th=e.i;if(free(e,d)){o.at=7*60;o.note="ご宿泊の方は朝7時の回が無料（前日までにお知らせください）";o.free=1}else o.note=dur(e.m)+"・"+exNote(e)}
  else{const s=D.sp[+it.slice(1)],st=s.c==="f"?120:60;dd=s.m*2+st;o.n=s.n;o.mk=MK[s.c];o.note="車で片道約"+s.m+"分・現地で約"+st+"分"}
  const t=o.at!=null?o.at:place(dd);o.s=t;o.e=t+dd;out.push(o);if(o.at==null)cur=t+dd;
  if(o.at!=null&&fx.concat(out.slice(0,-1)).some(f=>f.e>f.s&&t<f.e&&t+dd>f.s))w.push(o.n+"が、ほかの予定と重なっています。")});
 const all=out.concat(fx.map(f=>Object.assign({fx:1},f))).sort((a,b)=>a.s-b.s||(a.fx?-1:1));
 if(stay&&!last&&din&&out.some(o=>o.s<18*60+30&&o.e>18*60+30))w.push("夕食（18:30）までに終わらない予定があります。");
 if(all.length&&Math.max(...all.map(a=>a.e))>21*60)w.push("21時を過ぎる予定があります。");
 return{all,w}}
const seg=(id,v,list)=>'<div class="seg" role="group">'+list.map(([x,l])=>'<button type="button" data-seg="'+id+'" data-v="'+x+'" aria-pressed="'+(x===v)+'">'+l+'</button>').join("")+'</div>';
const stp=(id,l,sub,min,max)=>'<div class="stp"><span>'+l+(sub?'<small>'+sub+'</small>':'')+'</span><div><button type="button" data-st="'+id+'" data-v="-1" aria-label="'+l+'を減らす"'+(S[id]<=min?" disabled":"")+'>−</button><output>'+S[id]+'</output><button type="button" data-st="'+id+'" data-v="1" aria-label="'+l+'を増やす"'+(S[id]>=max?" disabled":"")+'>＋</button></div></div>';
function render(){const n=N();if(S.day>=n)S.day=n-1;const tot=S.ppl+S.kid;let h="";
 h+='<div class="shero"><small>PLAN YOUR STAY</small><h2>あなたの鳴鳳堂</h2><p><span class="nw">日にちと人数、お泊まりの棟を選んで、</span><span class="nw">体験や行きたい場所を足していきます。</span></p></div>';
 h+='<section class="step"><div class="sh"><i>01</i><b>いつ・どなたと</b></div><div class="grid">'+
  '<div class="fld"><label for="sim-date">ご到着の日</label><input type="date" id="sim-date" value="'+S.date+'"></div>'+
  '<div class="fld"><span class="lb">ご滞在</span>'+seg("days",S.days,[[0,"日帰り"],[1,"1泊"],[2,"2泊"],[3,"3泊"]])+'</div>'+
  '<div class="fld"><span class="lb">人数</span><div class="ppl">'+stp("ppl","大人","",1,12)+stp("kid","子ども","小学生",0,8)+stp("inf","7歳未満","体験は無料",0,8)+'</div></div>'+
  (S.days?'<div class="fld"><span class="lb">お食事</span>'+seg("plan",S.plan,[[0,"素泊まり"],[1,"朝食付き"],[2,"朝夕2食付き"]])+'</div>':'<div class="fld"><span class="lb">お食事</span><p class="soon" style="margin:0">日帰りの方も、料亭でのお食事をご予約いただけます（3日前まで）。</p></div>')+
  '</div></section>';
 if(S.days){h+='<section class="step"><div class="sh"><i>02</i><b>お泊まりの棟</b><span>'+(S.room?E(D.rooms.find(r=>r.k===S.room).n)+"を選択中":"一棟貸しの6棟")+'</span></div><div class="rooms">'+
  D.rooms.map(r=>{const over=tot>r.max;return'<button type="button" class="rm" data-room="'+r.k+'" aria-pressed="'+(S.room===r.k)+'"'+(over?" disabled":"")+'><i style="background-image:url('+r.i+')"></i>'+(over?'<span class="tag">'+r.max+'名様まで</span>':'')+'<b>'+E(r.n)+'</b><small>'+r.r+'・最大'+r.max+'名様</small></button>'}).join("")+
  '</div><p class="soon">空き状況は、準備ができしだいここに表示します。満室の棟は選べなくなります。</p></section>'}
 h+='<section class="step"><div class="sh"><i>'+(S.days?"03":"02")+'</i><b>予定</b><span>時刻は自動で並びます</span></div>';
 if(n>1)h+='<div class="dtab" role="tablist">'+Array.from({length:n},(_,d)=>{const c=(S.items[d]||[]).length;return'<button type="button" role="tab" data-day="'+d+'" aria-selected="'+(d===S.day)+'"><b>'+KJ[d]+'日目'+(c?'<em>'+c+'</em>':'')+'</b><small>'+(dlabel(d)||"&nbsp;")+'</small></button>'}).join("")+'</div>';
 else if(S.date)h+='<p class="soon" style="margin:0 0 6px">'+dlabel(0)+'</p>';
 const L=lay(S.day);
 h+='<ol class="tl">'+L.all.map(a=>'<li class="it'+(a.fx?" fx":"")+(!a.fx&&S.fresh===S.day+":"+a.ix?" new":"")+'"><time><b>'+hm(a.s)+'</b>'+(a.e>a.s?'<span>〜'+hm(a.e)+'</span>':'')+'</time><i class="dt"></i><div class="cd">'+
   (a.th?'<i class="th" style="background-image:url('+a.th+')"></i>':'<i class="mk">'+(a.mk||"・")+'</i>')+'<div class="tx"><b>'+E(a.n)+'</b><small'+(a.free?' class="free"':'')+'>'+E(a.note)+'</small></div>'+
   (a.fx?'':'<div class="op"><button type="button" data-up="'+a.ix+'" aria-label="'+E(a.n)+'を前へ">↑</button><button type="button" data-rm="'+a.ix+'" aria-label="'+E(a.n)+'を外す">×</button></div>')+'</div></li>').join("")+'</ol>';
 if(S.day===0)h+='<div class="arr"><label for="sim-arr">ご到着の時刻</label><select id="sim-arr">'+[9,10,11,12,13,14,15,16,17].map(x=>'<option value="'+x+'"'+(x===S.arr?" selected":"")+'>'+x+':00</option>').join("")+'</select></div>';
 if(L.w.length)h+='<p class="warn">'+L.w.map(E).join("<br>")+'</p>';
 h+='<button type="button" class="addb" aria-expanded="'+S.open+'">'+(n>1?KJ[S.day]+"日目に":"")+'予定を足す</button>';
 if(S.open){const cnt={};(S.items[S.day]||[]).forEach(k=>cnt[k]=(cnt[k]||0)+1);
  h+='<div class="pick"><div class="chips">'+[["x","体験"]].concat(Object.keys(D.cat).map(c=>[c,D.cat[c]])).map(([c,l])=>'<button type="button" data-cat="'+c+'" aria-pressed="'+(S.cat===c)+'">'+E(l)+'</button>').join("")+'</div><div class="pks">'+
  (S.cat==="x"?D.ex.map((e,i)=>'<button type="button" class="pk" data-add="x'+i+'">'+(cnt["x"+i]?'<span class="cnt">'+cnt["x"+i]+'</span>':'')+'<i class="th" style="background-image:url('+e.i+')"></i><b>'+E(e.n)+'</b><small>'+dur(e.m)+'・'+(free(e,S.day)?"朝7時は無料":"大人"+Y(e.p))+'</small></button>').join("")
   :D.sp.map((s,i)=>[s,i]).filter(([s])=>s.c===S.cat).map(([s,i])=>'<button type="button" class="pk" data-add="s'+i+'">'+(cnt["s"+i]?'<span class="cnt">'+cnt["s"+i]+'</span>':'')+'<i class="mk">'+MK[s.c]+'</i><b>'+E(s.n)+'</b><small>車で片道約'+s.m+'分</small><em>'+E(s.d)+'</em></button>').join(""))+'</div></div>'}
 h+='</section>';
 let price=0,drive=0,nx=0;for(let d=0;d<n;d++)(S.items[d]||[]).forEach(it=>{if(it[0]==="x"){nx++;const e=D.ex[+it.slice(1)];if(!free(e,d))price+=exCost(e)}else drive+=D.sp[+it.slice(1)].m*2});
 const rm=S.room?D.rooms.find(r=>r.k===S.room):null;
 h+='<div class="sum"><h3>旅のしおり</h3><p class="who">'+(S.date?dlabel(0)+"から・":"")+(S.days?S.days+"泊"+(S.days+1)+"日":"日帰り")+"・大人"+S.ppl+"名"+(S.kid?"・子ども"+S.kid+"名":"")+(S.inf?"・7歳未満"+S.inf+"名":"")+(S.days?'<br>'+(rm?E(rm.n):"お泊まりの棟は未選択")+"・"+["素泊まり","朝食付き","朝夕2食付き"][S.plan]:"")+'</p>'+
  '<div class="nums"><div><b>'+nx+'<small>つ</small></b><span>体験</span></div><div><b>'+(drive>=60?Math.floor(drive/60)+'<small>時間</small>'+(drive%60?drive%60+'<small>分</small>':''):drive+'<small>分</small>')+'</b><span>車での移動</span></div><div><b>'+(price?"¥"+price.toLocaleString():"—")+'</b><span>体験の料金</span></div></div>'+
  '<p class="det">体験の料金は税込の目安です。宿泊・お食事の料金は含みません。<br>時刻は目安です。体験の時間は、ご予約の状況により変わることがあります。</p>'+
  '<div class="acts"><a class="m" href="plans.html">宿泊プランを見る</a><a href="contact.html">この内容で相談する</a></div></div>';
 h+='<div class="toast" role="status" aria-live="polite"></div>';
 box.innerHTML=h;S.fresh=null}
let tt;const toast=m=>{const t=box.querySelector(".toast");if(!t)return;t.textContent=m;t.classList.add("on");clearTimeout(tt);tt=setTimeout(()=>t.classList.remove("on"),1800)};
const keep=f=>{const y=scrollY;f();render();scrollTo(0,y)};
box.addEventListener("click",ev=>{const b=ev.target.closest("button");if(!b||b.disabled)return;const ds=b.dataset;
 if(ds.seg)keep(()=>{S[ds.seg]=+ds.v});
 else if(ds.st)keep(()=>{S[ds.st]+=+ds.v;if(S.room){const r=D.rooms.find(r=>r.k===S.room);if(S.ppl+S.kid>r.max)S.room=""}});
 else if(ds.room)keep(()=>{S.room=S.room===ds.room?"":ds.room});
 else if(ds.day)keep(()=>{S.day=+ds.day});
 else if(ds.cat)keep(()=>{S.cat=ds.cat});
 else if(ds.add){const d=S.day;(S.items[d]=S.items[d]||[]).push(ds.add);S.fresh=d+":"+(S.items[d].length-1);const nm=ds.add[0]==="x"?D.ex[+ds.add.slice(1)].n:D.sp[+ds.add.slice(1)].n;keep(()=>{});toast((N()>1?KJ[d]+"日目に":"")+"「"+nm+"」を加えました")}
 else if(ds.rm)keep(()=>{S.items[S.day].splice(+ds.rm,1)});
 else if(ds.up)keep(()=>{const p=S.items[S.day],i=+ds.up;if(i>0)[p[i-1],p[i]]=[p[i],p[i-1]]});
 else if(b.classList.contains("addb"))keep(()=>{S.open=!S.open})});
box.addEventListener("change",ev=>{const t=ev.target;if(t.id==="sim-date")keep(()=>{S.date=t.value});else if(t.id==="sim-arr")keep(()=>{S.arr=+t.value})});
render()}</script>'''.replace('__DATA__', data)
    return css + '<div class="sim" id="simbox"></div>' + js
