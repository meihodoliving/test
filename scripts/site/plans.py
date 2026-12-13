# -*- coding: utf-8 -*-
"""Stay plans page (/<lang>/plans/). Plan codes and room-type codes are the
ones on the official booking engine (hpdsp.net/meihodo). No prices here on
purpose: the engine shows the price for the chosen date, so this page never
goes stale when rates change in Neppan."""
BOOK = ('https://www.hpdsp.net/meihodo/hw/hwp3200/hww3201init.do?stayYear=&amp;stayMonth=&amp;stayDay=&amp;roomCount=1'
        '&amp;dateUndecided=1&amp;adultNum=2&amp;roomCrack=200000&amp;yadNo=309467&amp;screenId=HWW3101&amp;planCd={plan}&amp;roomTypeCd={room}')
PLANS = [('sushi', 'L3186367', 'images/restaurant/sushi.jpg'), ('kappo', 'L2979886', 'images/restaurant/kaiseki.jpg'),
         ('yu', 'L2979885', 'images/zz/shoku.webp'), ('asa', 'L2978694', 'images/restaurant/breakfast.webp'), ('su', 'L2979881', 'images/zz/yado.webp')]
T = {
'ja': dict(h='ご宿泊プラン', foot='ご宿泊プラン', lead='お食事の内容でプランを選び、お泊まりの棟を選ぶと、日にちの選択とお支払いの画面に進みます。',
  nav='プランの一覧', pick='お泊まりの棟を選ぶ', upto='{}まで', see='空室と料金を見る',
  note=['チェックイン 15:00　チェックアウト 11:00', 'お支払いは、ご予約時のクレジットカード決済です。', '料金は、日にちを選ぶと表示されます。', 'お風呂は、阿蘇の水を沸かしたお湯です（温泉ではありません）。'],
  desc='鳴鳳堂（熊本県阿蘇市）のご宿泊プランの一覧です。鮨割烹コースまたは割烹コースの夕食付き、和朝食付き、お食事なしの5つのプランから選び、6棟の一棟貸しの宿泊棟ごとに空室と料金を確認して予約できます。',
  p=dict(sushi=('朝食・夕食付き', '鮨割烹コースの夕食と和朝食', '夕食は、職人がカウンターで目の前で握る鮨割烹コースです。魚介は天草から届きます。夕食は1日1組までです。'),
         kappo=('朝食・夕食付き', '割烹コースの夕食と和朝食', '夕食は割烹コース、朝は和朝食をご用意します。夕食は1日2組までです。'),
         yu=('夕食付き', '割烹コースの夕食（朝食なし）', '夕食に割烹コースをご用意します。朝食は付きません。夕食は1日2組までです。'),
         asa=('朝食付き', '和朝食', '朝に和朝食をご用意します。夕食は付きません。'),
         su=('素泊まり', 'お食事なし', 'お食事の付かないプランです。お部屋への飲食物のお持ち込みができます。'))),
'en': dict(h='Stay Plans', foot='Stay Plans', lead='Choose a plan by meals, then choose your building. You will go on to pick dates and pay.',
  nav='Plans', pick='Choose your building', upto='Up to {}', see='Availability and price',
  note=['Check-in 15:00  Check-out 11:00', 'Payment is by credit card at the time of booking.', 'The price is shown once you choose your dates.', 'The baths use heated Aso water (not a hot spring).'],
  desc='Stay plans at Meihodo in Aso, Kumamoto: five plans with a sushi kappo or kappo dinner, a Japanese breakfast, or no meals. Choose one of six private buildings and check availability and price to book.',
  p=dict(sushi=('Breakfast and dinner', 'Sushi kappo dinner and Japanese breakfast', 'Dinner is a sushi kappo course made in front of you at the counter. The seafood comes from Amakusa. Dinner is for one group per day.'),
         kappo=('Breakfast and dinner', 'Kappo dinner and Japanese breakfast', 'A kappo course for dinner and a Japanese breakfast in the morning. Dinner is for up to two groups per day.'),
         yu=('Dinner', 'Kappo dinner (no breakfast)', 'A kappo course for dinner. Breakfast is not included. Dinner is for up to two groups per day.'),
         asa=('Breakfast', 'Japanese breakfast', 'A Japanese breakfast in the morning. Dinner is not included.'),
         su=('Room only', 'No meals', 'A plan without meals. You may bring food and drink into your building.'))),
'zh-cn': dict(h='住宿方案', foot='住宿方案', lead='先按餐食选择方案，再选择入住的栋，即可进入选择日期和付款的页面。',
  nav='方案一览', pick='选择入住的栋', upto='最多{}', see='查看空房与价格',
  note=['入住 15:00　退房 11:00', '付款方式为预约时信用卡支付。', '选择日期后显示价格。', '浴室使用加热的阿苏水（非温泉）。'],
  desc='鸣凤堂（熊本县阿苏市）的住宿方案一览。可从含寿司割烹或割烹晚餐、含日式早餐、不含餐的5个方案中选择，并按6栋包栋住宿分别查看空房与价格后预约。',
  p=dict(sushi=('含早餐・晚餐', '寿司割烹晚餐与日式早餐', '晚餐为师傅在吧台现场捏制的寿司割烹套餐。海鲜来自天草。晚餐每天限1组。'),
         kappo=('含早餐・晚餐', '割烹晚餐与日式早餐', '晚餐为割烹套餐，早上为日式早餐。晚餐每天限2组。'),
         yu=('含晚餐', '割烹晚餐（不含早餐）', '晚餐为割烹套餐。不含早餐。晚餐每天限2组。'),
         asa=('含早餐', '日式早餐', '早上提供日式早餐。不含晚餐。'),
         su=('不含餐', '不含餐食', '不含餐食的方案。可自带食物和饮料进入房间。'))),
'zh-tw': dict(h='住宿方案', foot='住宿方案', lead='先依餐食選擇方案，再選擇入住的棟，即可進入選擇日期與付款的頁面。',
  nav='方案一覽', pick='選擇入住的棟', upto='最多{}', see='查看空房與價格',
  note=['入住 15:00　退房 11:00', '付款方式為預約時信用卡付款。', '選擇日期後顯示價格。', '浴室使用加熱的阿蘇水（非溫泉）。'],
  desc='鳴鳳堂（熊本縣阿蘇市）的住宿方案一覽。可從含壽司割烹或割烹晚餐、含日式早餐、不含餐的5個方案中選擇，並依6棟包棟住宿分別查看空房與價格後預約。',
  p=dict(sushi=('含早餐・晚餐', '壽司割烹晚餐與日式早餐', '晚餐為師傅在吧台現場捏製的壽司割烹套餐。海鮮來自天草。晚餐每天限1組。'),
         kappo=('含早餐・晚餐', '割烹晚餐與日式早餐', '晚餐為割烹套餐，早上為日式早餐。晚餐每天限2組。'),
         yu=('含晚餐', '割烹晚餐（不含早餐）', '晚餐為割烹套餐。不含早餐。晚餐每天限2組。'),
         asa=('含早餐', '日式早餐', '早上提供日式早餐。不含晚餐。'),
         su=('不含餐', '不含餐食', '不含餐食的方案。可自行攜帶食物與飲料進入房間。'))),
'ko': dict(h='숙박 플랜', foot='숙박 플랜', lead='식사 내용으로 플랜을 고르고 숙박할 동을 선택하면, 날짜 선택과 결제 화면으로 이동합니다.',
  nav='플랜 목록', pick='숙박할 동 선택', upto='최대 {}', see='빈 객실과 요금 보기',
  note=['체크인 15:00　체크아웃 11:00', '결제는 예약 시 신용카드 결제입니다.', '요금은 날짜를 선택하면 표시됩니다.', '욕실은 아소의 물을 데운 물입니다(온천이 아닙니다).'],
  desc='메이호도(구마모토현 아소시)의 숙박 플랜 목록입니다. 스시 갓포 또는 갓포 코스 석식 포함, 일본식 조식 포함, 식사 없음의 5개 플랜 중에서 선택하고, 독채 6동별로 빈 객실과 요금을 확인해 예약할 수 있습니다.',
  p=dict(sushi=('조식・석식 포함', '스시 갓포 코스 석식과 일본식 조식', '석식은 장인이 카운터에서 눈앞에서 쥐어 주는 스시 갓포 코스입니다. 해산물은 아마쿠사에서 옵니다. 석식은 하루 1팀까지입니다.'),
         kappo=('조식・석식 포함', '갓포 코스 석식과 일본식 조식', '석식은 갓포 코스, 아침은 일본식 조식을 준비합니다. 석식은 하루 2팀까지입니다.'),
         yu=('석식 포함', '갓포 코스 석식(조식 없음)', '석식으로 갓포 코스를 준비합니다. 조식은 포함되지 않습니다. 석식은 하루 2팀까지입니다.'),
         asa=('조식 포함', '일본식 조식', '아침에 일본식 조식을 준비합니다. 석식은 포함되지 않습니다.'),
         su=('식사 없음', '식사 없음', '식사가 포함되지 않는 플랜입니다. 객실에 음식과 음료를 가져오실 수 있습니다.'))),
}
CSS = """<style>
.pnav{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;max-width:900px;margin:0 auto 10px;padding:0 16px}
.pnav a{display:inline-flex;align-items:center;min-height:44px;padding:0 14px;border:1px solid var(--line);font-size:12.5px;letter-spacing:.1em;color:var(--kami2);transition:color .5s,border-color .5s}
.pnav a:hover{color:var(--kami);border-color:var(--kin)}
.plead{text-wrap:balance;max-width:640px;margin:0 auto 30px;padding:0 22px;text-align:center;font-size:14px;line-height:2.1;letter-spacing:.06em;color:var(--kami2)}
.pl{max-width:980px;margin:0 auto;padding:clamp(40px,7vh,80px) 22px;display:grid;grid-template-columns:1fr 1fr;gap:26px 44px;border-top:1px solid var(--line);scroll-margin-top:20px}
.pl .ph{aspect-ratio:4/3;background-size:cover;background-position:center;filter:saturate(.92) brightness(.9)}
.pl .tx{align-self:center}.pl .tx small{display:block;font-size:12px;letter-spacing:.3em;color:var(--kin);margin-bottom:14px}
.pl h2{margin:0 0 16px;font-weight:300;font-size:clamp(21px,2.6vw,28px);letter-spacing:.14em;line-height:1.6}
.pl p{margin:0;font-size:14.5px;line-height:2.1;letter-spacing:.05em;color:var(--kami2)}
.rms{grid-column:1/-1;display:grid;grid-template-columns:1fr 1fr;column-gap:44px}.rh{grid-column:1/-1;font-size:12px;letter-spacing:.3em;color:var(--kin);padding:0 2px 12px}
.rm{display:grid;grid-template-columns:76px 1fr auto;align-items:center;gap:16px;padding:10px 2px;border-top:1px solid var(--line);min-height:76px;transition:background .5s}
.rm:hover{background:rgba(194,161,101,.07)}
.rm img{width:76px;height:56px;object-fit:cover;filter:brightness(.9)}
.rm .n{font-size:17px;letter-spacing:.2em;color:var(--kami)}.rm .n small{display:block;margin-top:4px;font-size:11.5px;letter-spacing:.08em;color:var(--kami2)}
.rm .p{display:inline-flex;align-items:center;gap:10px;font-size:12px;letter-spacing:.08em;color:var(--kin);white-space:nowrap}
.rm .p i{display:block;width:20px;height:1px;background:var(--kin);transition:width .5s}.rm:hover .p i{width:32px}
.rms::after{content:"";grid-column:1/-1;border-top:1px solid var(--line)}
.pnote{max-width:640px;margin:0 auto;padding:40px 22px 10px;text-align:center;font-size:13px;line-height:2.1;letter-spacing:.05em;color:var(--kami2);border-top:1px solid var(--line)}
@media (max-width:700px){.pl{grid-template-columns:1fr;gap:20px}.pl .ph{aspect-ratio:16/10;margin:0 -22px}.rms{grid-template-columns:1fr}.rm{grid-template-columns:64px 1fr auto;gap:12px}.rm img{width:64px;height:48px}.rm .n{font-size:16px;letter-spacing:.14em}.rm .p{font-size:11.5px}.rm .p i{width:14px}}
</style>"""
