# -*- coding: utf-8 -*-
"""団体滞在プラン「集い」のサンプルページ(5言語)を /sample/ に書き出す。 python3 scripts/site/tsudoi_sample.py
2026-12-17 施設長の指示: claude.ai の「集い」のページを meihodo.com に移す。まだ公開しない(サンプル・noindex)。
各言語の sample/<lang>/contact.html を型に使い、見出しと本文だけを差し替える(ヘッダー・フッター・問い合わせフォームの仕組みは同じ)。
決めたこと(2026-12-17): 販売中の6棟が主役。宿泊は棟ごとの料金(公式の平日・定員いっぱいの料金の10%引き)、休前日は+10%。
迎賓館・鴻臚館は4名以上。江戸館は2名まで(3〜4名は相談)。チェックイン15:00・アウト11:00。夕食は懐石16,500円(鮨33,000円も選べる)。
焚き火1人5,000円、鳴鳳堂ツアー+体験1人10,000円、小学生は半額・未就学は無料。キャンセル料は団体用。年末年始・GW・お盆は販売しない。
雨の日は焚き火をせず、武道場を集まりに使える(有料)。食事・アレルギーは3日前まで。"""
import os, re, json, html
G = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(G))
E = html.escape

# 棟: キー, 平日の料金, 最少, 最大
B = [('geihinkan', 213336, 4, 8), ('korokan', 213336, 4, 8), ('seiseisya', 108500, 1, 4),
     ('bunshinkan', 108500, 1, 4), ('edokan', 46750, 1, 4), ('hinokinoma', 71500, 1, 2)]
# 2026-12-18 施設長の決定: ページの宿泊料金は公式料金(定員いっぱい・平日)の目安だけ。割引は見積書の中だけで示す(12/16の決まり)。休前日の上乗せは公式の料金が日で違うので出さない
EVE = 1.0
FIRE_T = [(30, 30000), (20, 20000), (10, 10000)]   # 焚き火: 1回・人数ごと(10〜19名1万/20〜29名2万/30名〜3万)。10名の段の金額は確認中
GRP_MIN = 10   # 集いは10名から
TOUR = 10000
EDO_EX = 23375   # 江戸館の3〜4名: 1名追加ごと(2026-12-17決定)
CHILD = 8800     # 小学生 1名1泊、棟の料金に足す(2026-12-17決定)
MEALS = [('kaiseki', 19250), ('sushi', 35750), ('bf', 2750), ('none', 0)]

T = {}
T['ja'] = dict(
 title='集い ― 仲間と泊まる鳴鳳堂', small='TSUDOI', h1='集い', sub='仲間と泊まる、鳴鳳堂',
 lead='阿蘇の一つの敷地に、一棟貸しの宿が6棟。家族で、仲間で、会社で、棟を分けて泊まり、集まる。大太鼓に迎えられ、夜は焚き火を囲み、翌朝は希望する方だけが日本文化の体験にふれます。',
 stats=[('6棟', '一棟貸し・最大30名'), ('15:00 / 11:00', 'チェックイン・アウト'), ('1棟ごと', '宿泊の料金')],
 h_about='集いとは',
 about='文化体験は、全員に求めません。棟ごとに分かれて過ごし、食事や焚き火で集まる。その間の時間も、この滞在の一部です。',
 pillars=[('迎', '到着の日、大太鼓でお迎えし、各棟へご案内します。そのあとは自由な時間です。'),
          ('火', '夕食のあと、焚き火を囲みます（ご希望の場合）。雨の日は無理に集まらず、武道場を集まりに使うこともできます（有料）。'),
          ('稽', '翌朝、希望する方だけが鳴鳳堂ツアーへ。敷地を歩き、和太鼓・弓道・茶道のうち一つを体験します。')],
 h_day='一日の流れ', day1='一日目', day2='二日目', opt='希望の方',
 day=[('15:00', 1, '到着、大太鼓のお迎え', 'フロントで受付をして、各棟へご案内します。荷物を解いて、敷地を歩くのも、棟で過ごすのも自由です。', 0),
      ('18:30', 0, '夕食', '料亭で懐石、または鮨のコース。素泊まりもできます。', 0),
      ('20:00', 0, '焚き火', '薪と火の番はこちらで用意します。雨の日は行いません。', 1),
      ('7:30', 2, '朝食', '料亭で和朝食（7:30〜9:00）。', 0),
      ('9:00', 0, '鳴鳳堂ツアーと体験', '弓道場・武道場・茶室を歩き、和太鼓・弓道・茶道のうち一つを60〜90分。参加しない方は棟でゆっくりお過ごしください。', 1),
      ('11:00', 0, 'チェックアウト', '延泊もご相談ください。', 0)],
 h_villa='お泊まりの棟', villa_note='棟の割り当ては自由です。1棟を定員いっぱいにする必要はありません。料金は1棟ごとです（江戸館の3〜4名と小学生のお子様は追加あり）。',
 th_b='棟', th_p='人数', th_w='平日', th_e='休前日', th_pp='定員いっぱいの1名あたり', more='棟のくわしい案内',
 edo_note='江戸館の料金は2名までのもので、3名から1名ごとに21,000円（休前日23,100円）を足します。', min_note='迎賓館・鴻臚館は4名様から。',
 h_price='料金', tax='1泊・素泊まり・税込',
 formula='宿泊（1棟ごと） ＋ お食事 ＋ 焚き火 ＋ 鳴鳳堂ツアー',
 h_meal='お食事（1名1泊）', meals={'kaiseki': '懐石コース＋和朝食', 'sushi': '鮨 割烹コース＋和朝食', 'bf': '和朝食のみ', 'none': 'お食事なし'},
 meal_note='夕食は料亭で、懐石16,500円・鮨 割烹33,000円。和朝食2,750円。棟ごと・人ごとに違うコースも選べます。お飲み物は別です。お子様のお食事は大人と同じ料金です。',
 h_extra='夜と朝（1名）', fire='焚き火', tour='鳴鳳堂ツアー＋体験1つ', child_rule='焚き火・ツアーは小学生が半額、未就学のお子様は無料です。',
 h_dojo='武道場', dojo='雨の日の集まりや、研修・懇親の場として使えます。2時間まで15,000円、延長1時間ごと5,000円、暖房（11月〜3月）1回5,000円。座る形で約50名様。',
 h_calc='見積もり', calc_note='棟ごとに泊まる人数を入れてください（0＝使わない）。',
 c_nights='泊数', c_eve='そのうち休前日', c_child='そのうち小学生', c_infant='そのうち未就学', c_meal='お食事', c_fire='焚き火', c_tour='鳴鳳堂ツアー＋体験',
 c_lodge='宿泊', c_ch='小学生の宿泊', c_meals='お食事', c_total='合計', c_pp='大人1名あたり', c_guests='名', c_nightsu='泊', c_send='この内容で問い合わせる',
 w_min='迎賓館・鴻臚館は4名以上でご利用ください。', w_max='定員を超えています。', w_none='棟の人数を入れてください。',
 h_terms='条件とご予約',
 flow=[('お問い合わせ', '人数・日程・目的・棟の割り当てのご希望をお知らせください。'), ('見積もりと仮押さえ', '見積書をお送りし、14日間、棟をお取りします。'), ('確定', '人数は14日前まで、お食事の内容・人数・アレルギーは3日前まで。お支払いは請求書で、7日前までにお願いします。')],
 rows=[('チェックイン／アウト', '15:00／11:00'), ('人数の変更', '14日前まで無料。それ以降も、確定人数の10%までの減少は無料です。'),
       ('キャンセル料', '20〜10日前 10%／9〜2日前 20%／前日 80%／当日 100%'), ('お天気', '雨の日は焚き火を行いません（料金はいただきません）。'),
       ('送迎', 'JR市ノ川駅・JR阿蘇駅まで無料で送迎します（事前にご連絡ください）。空港の送迎は行っていません。'),
       ('お子様', '小学生は1名1泊8,800円を棟の料金に足します。未就学のお子様の宿泊は無料です。焚き火・ツアーは小学生が半額、未就学は無料。お食事は大人と同じ料金です。'),
       ('休前日', '休前日の宿泊は、1棟ごとの料金に10%を上乗せします。'), ('販売しない時期', '年末年始・ゴールデンウィーク・お盆')],
 h_form='お問い合わせ', form_lead='見積もりの内容は、下の欄に入ります。ご希望の日程などを書き足して送ってください。',
 note='料金は2026年12月時点のものです。お見積書の金額を優先します。',
)
T['en'] = dict(
 title='Tsudoi — Stay together at Meihodo', small='TSUDOI', h1='Tsudoi', sub='Stay together at Meihodo',
 lead='Six private houses on one estate in Aso. Families, friends and companies take a house each and gather. The great drum welcomes you, a fire is lit at night, and in the morning those who wish try a Japanese art.',
 stats=[('6 houses', 'Private use · up to 30 guests'), ('15:00 / 11:00', 'Check-in / out'), ('Per house', 'Lodging rate')],
 h_about='What Tsudoi is',
 about='No one is required to take part in the culture. Guests stay in separate houses and gather for meals and the fire; the time in between is part of the stay too.',
 pillars=[('Welcome', 'On arrival the great drum welcomes you and we take each group to its house. Then the time is yours.'),
          ('Fire', 'After dinner, a campfire (if you wish). On rainy days there is no need to gather; the dojo can be used for a gathering (charged).'),
          ('Practice', 'Next morning, those who wish join the Meihodo Tour: a walk through the estate and one of taiko, kyudo or tea.')],
 h_day='The day', day1='Day 1', day2='Day 2', opt='Optional',
 day=[('15:00', 1, 'Arrival and the great drum', 'Check in at the front desk; we take you to your houses. Then unpack, walk the estate or stay in.', 0),
      ('18:30', 0, 'Dinner', 'Kaiseki or sushi course at the ryotei. Room only is also possible.', 0),
      ('20:00', 0, 'Campfire', 'We bring the wood and keep the fire. Not held in rain.', 1),
      ('7:30', 2, 'Breakfast', 'Japanese breakfast at the ryotei (7:30–9:00).', 0),
      ('9:00', 0, 'Meihodo Tour and one experience', 'Walk the kyudo hall, dojo and tea room, then 60–90 minutes of taiko, kyudo or tea. Others rest in their houses.', 1),
      ('11:00', 0, 'Check-out', 'Ask us about extra nights.', 0)],
 h_villa='The houses', villa_note='Allocate the houses as you like; a house does not need to be full. The rate is per house (extra for Edokan\'s 3rd–4th guests and for primary-school children).',
 th_b='House', th_p='Guests', th_w='Weekday', th_e='Before holiday', th_pp='Per person when full', more='About the house',
 edo_note='Edokan rates are for up to 2 guests; add ¥21,000 (¥23,100 before a holiday) for each 3rd and 4th guest.', min_note='Geihinkan and Korokan from 4 guests.',
 h_price='Rates', tax='per night · room only · tax incl.',
 formula='Lodging (per house) + Meals + Campfire + Meihodo Tour',
 h_meal='Meals (per person per night)', meals={'kaiseki': 'Kaiseki course + breakfast', 'sushi': 'Sushi kappo course + breakfast', 'bf': 'Breakfast only', 'none': 'No meals'},
 meal_note='Dinner at the ryotei: kaiseki ¥16,500, sushi kappo ¥33,000. Japanese breakfast ¥2,750. Different courses per house or per guest are possible. Drinks not included. Children\'s meals are the same price as adults\'.',
 h_extra='Evening and morning (per person)', fire='Campfire', tour='Meihodo Tour + one experience', child_rule='Campfire and tour: primary-school children half price, pre-school children free.',
 h_dojo='Dojo', dojo='For a gathering on a rainy day, or for training and receptions. Up to 2 hours ¥15,000, each extra hour ¥5,000, heating (Nov–Mar) ¥5,000. About 50 seated.',
 h_calc='Quote', calc_note='Enter the number of guests in each house (0 = not used).',
 c_nights='Nights', c_eve='of which before a holiday', c_child='of which primary-school children', c_infant='of which pre-school children', c_meal='Meals', c_fire='Campfire', c_tour='Meihodo Tour + experience',
 c_lodge='Lodging', c_ch='Children\'s lodging', c_meals='Meals', c_total='Total', c_pp='Per adult', c_guests=' guests', c_nightsu=' nights', c_send='Send this quote with an enquiry',
 w_min='Geihinkan and Korokan need at least 4 guests.', w_max='Over the house capacity.', w_none='Enter the number of guests.',
 h_terms='Terms and booking',
 flow=[('Enquiry', 'Tell us the group size, dates, purpose and preferred allocation of houses.'), ('Quote and hold', 'We send a quotation and hold the houses for 14 days.'), ('Confirmation', 'Numbers by 14 days before; meals, numbers for meals and allergies by 3 days before. Payment by invoice, 7 days before arrival.')],
 rows=[('Check-in / out', '15:00 / 11:00'), ('Changes', 'Free up to 14 days before; after that, reductions of up to 10% of the confirmed number are free.'),
       ('Cancellation', '20–10 days 10% / 9–2 days 20% / day before 80% / same day 100%'), ('Weather', 'No campfire in rain (no charge).'),
       ('Transfers', 'Free transfers to and from JR Ichinokawa and JR Aso stations (please tell us in advance). No airport transfers.'),
       ('Children', 'Primary-school children add ¥8,800 per child per night to the house rate; pre-school children stay free. Campfire and tour: primary-school half price, pre-school free. Meals are the same price as adults\'.'),
       ('Before holidays', 'Nights before a public holiday add 10% to the house rate.'), ('Not available', 'New Year, Golden Week and Obon')],
 h_form='Enquiry', form_lead='Your quote is copied into the box below. Add your dates and anything else, then send.',
 note='Rates as of December 2026. The quotation prevails.',
)
T['zh-cn'] = dict(
 title='集 ― 与亲友同住鸣凤堂', small='TSUDOI', h1='集', sub='与亲友同住鸣凤堂',
 lead='阿苏的一片庭园里，有6栋包栋住宿。家人、朋友、公司同事分栋入住，相聚一堂。抵达时以大太鼓迎接，夜晚围着篝火，次日早晨有意者可体验日本文化。',
 stats=[('6栋', '包栋 · 最多30位'), ('15:00 / 11:00', '入住 · 退房'), ('按栋计费', '住宿费用')],
 h_about='关于“集”',
 about='文化体验并不要求每个人都参加。大家分栋而住，在用餐和篝火时相聚，其间的时光也是这次停留的一部分。',
 pillars=[('迎', '抵达当天以大太鼓迎接，并带您前往各栋。之后自由活动。'), ('火', '晚餐后围着篝火（如有需要）。雨天不必勉强相聚，也可使用武道场聚会（另收费）。'), ('稽', '次日早晨，有意者参加鸣凤堂导览，漫步园内，并从和太鼓、弓道、茶道中选一项体验。')],
 h_day='一天的流程', day1='第一天', day2='第二天', opt='自愿参加',
 day=[('15:00', 1, '抵达，大太鼓迎接', '在前台办理入住后，带您前往各栋。之后可在园内散步，或在栋内休息。', 0),
      ('18:30', 0, '晚餐', '料亭的怀石或寿司套餐。也可只住宿不含餐。', 0),
      ('20:00', 0, '篝火', '木柴和看火由我们准备。雨天不举行。', 1),
      ('7:30', 2, '早餐', '在料亭享用日式早餐（7:30〜9:00）。', 0),
      ('9:00', 0, '鸣凤堂导览与体验', '参观弓道场、武道场、茶室，并体验和太鼓、弓道、茶道中的一项（60〜90分钟）。不参加的客人可在栋内休息。', 1),
      ('11:00', 0, '退房', '如需续住请与我们联系。', 0)],
 h_villa='住宿的各栋', villa_note='分栋方式自由，不必住满。费用按栋计算（江户馆第3〜4位及小学生另加）。',
 th_b='栋', th_p='人数', th_w='平日', th_e='节假日前一天', th_pp='住满时每人', more='查看详情',
 edo_note='江户馆的费用为2位以内，第3位起每人加收21,000日元（节假日前一天23,100日元）。', min_note='迎宾馆、鸿胪馆4位起。',
 h_price='费用', tax='每晚 · 不含餐 · 含税',
 formula='住宿（按栋）＋ 餐食 ＋ 篝火 ＋ 鸣凤堂导览',
 h_meal='餐食（每人每晚）', meals={'kaiseki': '怀石套餐＋日式早餐', 'sushi': '寿司割烹套餐＋日式早餐', 'bf': '仅日式早餐', 'none': '不含餐'},
 meal_note='晚餐在料亭：怀石16,500日元，寿司割烹33,000日元。日式早餐2,750日元。各栋、各人可选择不同套餐。饮品另计。儿童餐费与成人相同。',
 h_extra='夜晚与早晨（每人）', fire='篝火', tour='鸣凤堂导览＋一项体验', child_rule='篝火与导览：小学生半价，学龄前儿童免费。',
 h_dojo='武道场', dojo='可用于雨天聚会或研修、交流。2小时以内15,000日元，每延长1小时5,000日元，暖气（11月〜3月）每次5,000日元。坐着约可容纳50位。',
 h_calc='估价', calc_note='请输入每栋入住的人数（0＝不使用）。',
 c_nights='住宿晚数', c_eve='其中节假日前一天', c_child='其中小学生', c_infant='其中学龄前儿童', c_meal='餐食', c_fire='篝火', c_tour='鸣凤堂导览＋体验',
 c_lodge='住宿', c_ch='小学生住宿', c_meals='餐食', c_total='合计', c_pp='每位成人', c_guests='位', c_nightsu='晚', c_send='以此内容咨询',
 w_min='迎宾馆、鸿胪馆需4位以上。', w_max='超过定员。', w_none='请输入各栋的人数。',
 h_terms='条件与预订',
 flow=[('咨询', '请告知人数、日期、目的及分栋的希望。'), ('报价与暂时保留', '我们会寄送报价单，并为您保留14天。'), ('确定', '人数请于14天前确定，餐食内容、人数及过敏情况请于3天前告知。费用以请款单支付，请于7天前付款。')],
 rows=[('入住 / 退房', '15:00 / 11:00'), ('人数变更', '14天前免费。之后，减少确定人数的10%以内也免费。'),
       ('取消费', '20〜10天前 10% / 9〜2天前 20% / 前一天 80% / 当天 100%'), ('天气', '雨天不举行篝火（不收费）。'),
       ('接送', 'JR市之川站、JR阿苏站免费接送（请提前联系）。不提供机场接送。'),
       ('儿童', '小学生每人每晚8,800日元，加在按栋费用上；学龄前儿童住宿免费。篝火与导览小学生半价、学龄前儿童免费。餐费与成人相同。'),
       ('节假日前一天', '节假日前一天的住宿，按栋费用加收10%。'), ('不接受预订的时期', '年末年初、黄金周、盂兰盆节')],
 h_form='咨询', form_lead='估价内容会填入下方栏位。请补充希望的日期等后发送。',
 note='费用为2026年12月的价格。以报价单金额为准。',
)
T['zh-tw'] = dict(
 title='集 ― 與親友同住鳴鳳堂', small='TSUDOI', h1='集', sub='與親友同住鳴鳳堂',
 lead='阿蘇的一片園區裡，有6棟包棟住宿。家人、朋友、公司同事分棟入住，相聚一堂。抵達時以大太鼓迎接，夜晚圍著篝火，隔天早晨有意者可體驗日本文化。',
 stats=[('6棟', '包棟 · 最多30位'), ('15:00 / 11:00', '入住 · 退房'), ('按棟計費', '住宿費用')],
 h_about='關於「集」',
 about='文化體驗並不要求每個人都參加。大家分棟而住，在用餐和篝火時相聚，其間的時光也是這次停留的一部分。',
 pillars=[('迎', '抵達當天以大太鼓迎接，並帶您前往各棟。之後自由活動。'), ('火', '晚餐後圍著篝火（如有需要）。雨天不必勉強相聚，也可使用武道場聚會（另收費）。'), ('稽', '隔天早晨，有意者參加鳴鳳堂導覽，漫步園內，並從和太鼓、弓道、茶道中選一項體驗。')],
 h_day='一天的流程', day1='第一天', day2='第二天', opt='自由參加',
 day=[('15:00', 1, '抵達，大太鼓迎接', '在櫃台辦理入住後，帶您前往各棟。之後可在園內散步，或在棟內休息。', 0),
      ('18:30', 0, '晚餐', '料亭的懷石或壽司套餐。也可只住宿不含餐。', 0),
      ('20:00', 0, '篝火', '木柴和看火由我們準備。雨天不舉行。', 1),
      ('7:30', 2, '早餐', '在料亭享用日式早餐（7:30〜9:00）。', 0),
      ('9:00', 0, '鳴鳳堂導覽與體驗', '參觀弓道場、武道場、茶室，並體驗和太鼓、弓道、茶道中的一項（60〜90分鐘）。不參加的客人可在棟內休息。', 1),
      ('11:00', 0, '退房', '如需續住請與我們聯絡。', 0)],
 h_villa='住宿的各棟', villa_note='分棟方式自由，不必住滿。費用按棟計算（江戶館第3〜4位及小學生另加）。',
 th_b='棟', th_p='人數', th_w='平日', th_e='假日前一天', th_pp='住滿時每人', more='查看詳情',
 edo_note='江戶館的費用為2位以內，第3位起每人加收21,000日圓（假日前一天23,100日圓）。', min_note='迎賓館、鴻臚館4位起。',
 h_price='費用', tax='每晚 · 不含餐 · 含稅',
 formula='住宿（按棟）＋ 餐食 ＋ 篝火 ＋ 鳴鳳堂導覽',
 h_meal='餐食（每人每晚）', meals={'kaiseki': '懷石套餐＋日式早餐', 'sushi': '壽司割烹套餐＋日式早餐', 'bf': '僅日式早餐', 'none': '不含餐'},
 meal_note='晚餐在料亭：懷石16,500日圓，壽司割烹33,000日圓。日式早餐2,750日圓。各棟、各人可選擇不同套餐。飲品另計。兒童餐費與成人相同。',
 h_extra='夜晚與早晨（每人）', fire='篝火', tour='鳴鳳堂導覽＋一項體驗', child_rule='篝火與導覽：小學生半價，學齡前兒童免費。',
 h_dojo='武道場', dojo='可用於雨天聚會或研修、交流。2小時以內15,000日圓，每延長1小時5,000日圓，暖氣（11月〜3月）每次5,000日圓。坐著約可容納50位。',
 h_calc='估價', calc_note='請輸入每棟入住的人數（0＝不使用）。',
 c_nights='住宿晚數', c_eve='其中假日前一天', c_child='其中小學生', c_infant='其中學齡前兒童', c_meal='餐食', c_fire='篝火', c_tour='鳴鳳堂導覽＋體驗',
 c_lodge='住宿', c_ch='小學生住宿', c_meals='餐食', c_total='合計', c_pp='每位成人', c_guests='位', c_nightsu='晚', c_send='以此內容詢問',
 w_min='迎賓館、鴻臚館需4位以上。', w_max='超過定員。', w_none='請輸入各棟的人數。',
 h_terms='條件與預訂',
 flow=[('詢問', '請告知人數、日期、目的及分棟的希望。'), ('報價與暫時保留', '我們會寄送報價單，並為您保留14天。'), ('確定', '人數請於14天前確定，餐食內容、人數及過敏情況請於3天前告知。費用以請款單支付，請於7天前付款。')],
 rows=[('入住 / 退房', '15:00 / 11:00'), ('人數變更', '14天前免費。之後，減少確定人數的10%以內也免費。'),
       ('取消費', '20〜10天前 10% / 9〜2天前 20% / 前一天 80% / 當天 100%'), ('天氣', '雨天不舉行篝火（不收費）。'),
       ('接送', 'JR市之川站、JR阿蘇站免費接送（請提前聯絡）。不提供機場接送。'),
       ('兒童', '小學生每人每晚8,800日圓，加在按棟費用上；學齡前兒童住宿免費。篝火與導覽小學生半價、學齡前兒童免費。餐費與成人相同。'),
       ('假日前一天', '假日前一天的住宿，按棟費用加收10%。'), ('不接受預訂的時期', '年末年初、黃金週、盂蘭盆節')],
 h_form='詢問', form_lead='估價內容會填入下方欄位。請補充希望的日期等後送出。',
 note='費用為2026年12月的價格。以報價單金額為準。',
)
T['ko'] = dict(
 title='츠도이 ― 함께 머무는 메이호도', small='TSUDOI', h1='츠도이', sub='함께 머무는 메이호도',
 lead='아소의 한 부지 안에 독채 숙소가 6동. 가족, 친구, 회사 동료가 동을 나누어 머물며 함께 모입니다. 도착하면 큰 북으로 맞이하고, 밤에는 모닥불을 둘러싸며, 다음 날 아침에는 원하는 분만 일본 문화를 체험합니다.',
 stats=[('6동', '독채 · 최대 30명'), ('15:00 / 11:00', '체크인 · 체크아웃'), ('동별 요금', '숙박 요금')],
 h_about='츠도이란',
 about='문화 체험은 모두에게 요구하지 않습니다. 동별로 나누어 지내고 식사와 모닥불에서 모입니다. 그 사이의 시간도 이번 머무름의 일부입니다.',
 pillars=[('맞이', '도착한 날 큰 북으로 맞이하고 각 동으로 안내합니다. 그 다음은 자유 시간입니다.'), ('불', '저녁 식사 후 모닥불을 둘러쌉니다(희망 시). 비 오는 날에는 무리하게 모이지 않아도 되며, 무도장을 모임에 사용할 수 있습니다(유료).'), ('수련', '다음 날 아침, 원하는 분만 메이호도 투어에 참여해 부지를 걷고 와다이코·궁도·다도 중 하나를 체험합니다.')],
 h_day='하루의 흐름', day1='첫째 날', day2='둘째 날', opt='희망자',
 day=[('15:00', 1, '도착, 큰 북의 맞이', '프런트에서 접수 후 각 동으로 안내합니다. 짐을 풀고 부지를 산책하거나 동에서 쉬셔도 됩니다.', 0),
      ('18:30', 0, '저녁 식사', '요정에서 가이세키 또는 스시 코스. 식사 없는 숙박도 가능합니다.', 0),
      ('20:00', 0, '모닥불', '장작과 불 관리는 저희가 준비합니다. 비 오는 날에는 하지 않습니다.', 1),
      ('7:30', 2, '아침 식사', '요정에서 일본식 아침 식사(7:30〜9:00).', 0),
      ('9:00', 0, '메이호도 투어와 체험', '궁도장·무도장·다실을 둘러보고 와다이코·궁도·다도 중 하나를 60〜90분 체험합니다. 참여하지 않는 분은 동에서 쉬세요.', 1),
      ('11:00', 0, '체크아웃', '연박도 상담해 주세요.', 0)],
 h_villa='숙박하는 동', villa_note='동 배정은 자유입니다. 정원을 채울 필요는 없습니다. 요금은 동별입니다(에도칸 3〜4명째와 초등학생은 추가).',
 th_b='동', th_p='인원', th_w='평일', th_e='공휴일 전날', th_pp='정원 기준 1인당', more='자세히 보기',
 edo_note='에도칸 요금은 2명까지 기준이며, 3명부터 1명마다 21,000엔(공휴일 전날 23,100엔)을 더합니다.', min_note='게이힌칸·고로칸은 4명부터.',
 h_price='요금', tax='1박 · 식사 없음 · 세금 포함',
 formula='숙박(동별) ＋ 식사 ＋ 모닥불 ＋ 메이호도 투어',
 h_meal='식사(1인 1박)', meals={'kaiseki': '가이세키 코스＋일본식 아침', 'sushi': '스시 갓포 코스＋일본식 아침', 'bf': '일본식 아침만', 'none': '식사 없음'},
 meal_note='저녁은 요정에서: 가이세키 16,500엔, 스시 갓포 33,000엔. 일본식 아침 2,750엔. 동별·인원별로 다른 코스도 선택할 수 있습니다. 음료는 별도입니다. 어린이 식사는 성인과 같은 요금입니다.',
 h_extra='밤과 아침(1인)', fire='모닥불', tour='메이호도 투어＋체험 1가지', child_rule='모닥불·투어는 초등학생 반값, 미취학 어린이는 무료입니다.',
 h_dojo='무도장', dojo='비 오는 날의 모임이나 연수·교류 장소로 사용할 수 있습니다. 2시간까지 15,000엔, 연장 1시간마다 5,000엔, 난방(11월〜3월) 1회 5,000엔. 앉는 형태로 약 50명.',
 h_calc='견적', calc_note='동별로 숙박할 인원을 입력해 주세요(0＝사용 안 함).',
 c_nights='숙박 수', c_eve='그중 공휴일 전날', c_child='그중 초등학생', c_infant='그중 미취학 어린이', c_meal='식사', c_fire='모닥불', c_tour='메이호도 투어＋체험',
 c_lodge='숙박', c_ch='초등학생 숙박', c_meals='식사', c_total='합계', c_pp='성인 1인당', c_guests='명', c_nightsu='박', c_send='이 내용으로 문의하기',
 w_min='게이힌칸·고로칸은 4명 이상이 필요합니다.', w_max='정원을 넘었습니다.', w_none='동별 인원을 입력해 주세요.',
 h_terms='조건과 예약',
 flow=[('문의', '인원, 일정, 목적, 동 배정 희망을 알려 주세요.'), ('견적과 가예약', '견적서를 보내 드리고 14일간 동을 잡아 둡니다.'), ('확정', '인원은 14일 전까지, 식사 내용·인원·알레르기는 3일 전까지. 결제는 청구서로 7일 전까지 부탁드립니다.')],
 rows=[('체크인 / 체크아웃', '15:00 / 11:00'), ('인원 변경', '14일 전까지 무료. 그 이후에도 확정 인원의 10%까지 감소는 무료입니다.'),
       ('취소료', '20〜10일 전 10% / 9〜2일 전 20% / 전날 80% / 당일 100%'), ('날씨', '비 오는 날에는 모닥불을 하지 않습니다(요금 없음).'),
       ('송영', 'JR 이치노카와역·JR 아소역까지 무료로 송영합니다(사전에 연락해 주세요). 공항 송영은 하지 않습니다.'),
       ('어린이', '초등학생은 1인 1박 8,800엔을 동별 요금에 더합니다. 미취학 어린이 숙박은 무료입니다. 모닥불·투어는 초등학생 반값, 미취학 무료. 식사는 성인과 같은 요금입니다.'),
       ('공휴일 전날', '공휴일 전날 숙박은 동별 요금에 10%를 더합니다.'), ('판매하지 않는 기간', '연말연시, 골든위크, 오본')],
 h_form='문의', form_lead='견적 내용이 아래 칸에 들어갑니다. 희망 일정 등을 덧붙여 보내 주세요.',
 note='요금은 2026년 12월 기준입니다. 견적서 금액이 우선합니다.',
)

NEW = {}
NEW['ja'] = dict(
 stats=[('6棟', '一棟貸し・最大30名'), ('10名様から', '団体でのご利用'), ('15:00 / 11:00', 'チェックイン・アウト')],
 cta_from='宿泊 1名 ¥26,667から', cta_basis='迎賓館・鴻臚館を8名でご利用の場合（1泊・素泊まり・税込）', cta_btn='見積もりをつくる',
 day=[('15:00', 1, '到着、大太鼓のお迎え', 'フロントで受付をして、各棟へご案内します。荷物を解いて、敷地を歩くのも、棟で過ごすのも自由です。', 0, 'top/odaiko2.w800.webp'),
      ('18:30', 0, '夕食', '料亭で懐石、または鮨のコース。素泊まりもできます。', 0, 'top/ryotei.w800.webp'),
      ('20:00', 0, '焚き火', '薪と火の番はこちらで用意します。雨の日は行いません。', 1, ''),
      ('6:30', 2, '朝の滝行', '毎週金曜の朝は、ご宿泊の方が無料で参加できます（前日までにお知らせください）。ほかの日はご相談ください。', 1, 'top/taki.webp'),
      ('7:30', 0, '朝食', '料亭で和朝食（7:30〜9:00）。', 0, ''),
      ('9:00', 0, '鳴鳳堂ツアーと体験', '弓道場・武道場・茶室を歩き、和太鼓・弓道・茶道のうち一つを60〜90分。参加しない方は棟でゆっくりお過ごしください。', 1, 'top/kyudojo2.w800.webp'),
      ('11:00', 0, 'チェックアウト', '延泊もご相談ください。', 0, '')],
 h_day2='二泊する場合の二日目',
 day2n=[('午前', '鳴鳳堂ツアーと体験', '一泊のときと同じく、希望する方が参加します。'), ('午後', '阿蘇へ出かける、または体験をもう一つ', '草千里や大観峰へ。敷地に残って、別の体験を受けることもできます。'),
        ('夜', '夕食と、武道場での集まり', '二日目の夜は、武道場を懇親や発表の場に使えます（有料・23時まで）。'), ('三日目', '朝食のあと、11:00にチェックアウト', '')],
 villa_note='棟の割り当ては自由です。下の料金は、公式料金（平日・定員いっぱいの場合）の目安です。',
 th_w='1泊（定員いっぱい）', th_pp='1名あたり',
 edo_note='江戸館の料金は2名の場合です。3〜4名は1名ごとに23,375円を足した目安です。', min_note='迎賓館・鴻臚館は4名様から。',
 grp_note='金曜・土曜・祝前日などは料金が変わります。人数・泊数・時期に応じた団体の料金は、お見積もりでご案内します。',
 h_extra='夜と朝', fire='焚き火（1回）', fire_t=['10〜19名', '20〜29名', '30名〜'], taki='朝の滝行（毎週金曜 6:30）', free='無料', tour='鳴鳳堂ツアー＋体験1つ（1名）',
 child_rule='ツアーは小学生が半額、未就学のお子様は無料です。',
 calc_note='棟ごとに泊まる人数を入れてください（0＝使わない）。集いは10名様からのご案内です。',
 calc_dis='公式料金（平日・定員いっぱいの場合）をもとにした目安です。人数が少ない棟や、金曜・土曜・祝前日は金額が変わります。正式な金額は見積書でご案内します。',
 c_fire='焚き火', c_tour='鳴鳳堂ツアー＋体験', c_total='合計（目安）', w_grp='集いは10名様からのご案内です。',
 rows=[('人数', '10名様から、約30名様まで。'), ('チェックイン／アウト', '15:00／11:00'), ('料金', '金曜・土曜・祝前日などは料金が変わります。人数・泊数・時期に応じた団体の料金は、お見積もりでご案内します。'),
       ('人数の変更', '14日前まで無料。それ以降も、確定人数の10%までの減少は無料です。'),
       ('団体（集い）のキャンセル料', '20〜10日前 10%／9〜2日前 20%／前日 80%／当日 100%'), ('お天気', '雨の日は焚き火を行いません（料金はいただきません）。'),
       ('送迎', 'JR市ノ川駅・JR阿蘇駅まで無料で送迎します（事前にご連絡ください）。空港の送迎は行っていません。'),
       ('お子様', '小学生は1名1泊8,800円を棟の料金に足します。未就学のお子様の宿泊は無料です。ツアーは小学生が半額、未就学は無料。お食事は大人と同じ料金です。'),
       ('販売しない時期', '年末年始・ゴールデンウィーク・お盆')],
)
NEW['en'] = dict(
 stats=[('6 houses', 'Private use · up to 30 guests'), ('From 10 guests', 'For groups'), ('15:00 / 11:00', 'Check-in / out')],
 cta_from='Lodging from ¥26,667 per person', cta_basis='When 8 guests share Geihinkan or Korokan (per night, room only, tax incl.)', cta_btn='Make a quote',
 day=[('15:00', 1, 'Arrival and the great drum', 'Check in at the front desk; we take you to your houses. Then unpack, walk the estate or stay in.', 0, 'top/odaiko2.w800.webp'),
      ('18:30', 0, 'Dinner', 'Kaiseki or sushi course at the ryotei. Room only is also possible.', 0, 'top/ryotei.w800.webp'),
      ('20:00', 0, 'Campfire', 'We bring the wood and keep the fire. Not held in rain.', 1, ''),
      ('6:30', 2, 'Morning takigyo', 'On Friday mornings, staying guests can join the waterfall practice free of charge (tell us by the day before). Ask us about other days.', 1, 'top/taki.webp'),
      ('7:30', 0, 'Breakfast', 'Japanese breakfast at the ryotei (7:30–9:00).', 0, ''),
      ('9:00', 0, 'Meihodo Tour and one experience', 'Walk the kyudo hall, dojo and tea room, then 60–90 minutes of taiko, kyudo or tea. Others rest in their houses.', 1, 'top/kyudojo2.w800.webp'),
      ('11:00', 0, 'Check-out', 'Ask us about extra nights.', 0, '')],
 h_day2='Day 2, if you stay two nights',
 day2n=[('Morning', 'Meihodo Tour and one experience', 'As on a one-night stay, for those who wish.'), ('Afternoon', 'Out into Aso, or one more experience', 'To Kusasenri or Daikanbo. You can also stay on the estate and take another experience.'),
        ('Evening', 'Dinner, then a gathering in the dojo', 'On the second night the dojo can be used for a reception or presentations (charged, until 23:00).'), ('Day 3', 'Breakfast, then check-out at 11:00', '')],
 villa_note='Allocate the houses as you like. The rates below are a guide based on our public rates (weekday, house at full capacity).',
 th_w='Per night (full house)', th_pp='Per person',
 edo_note='The Edokan rate is for 2 guests; for 3–4 the guide adds ¥23,375 per guest.', min_note='Geihinkan and Korokan from 4 guests.',
 grp_note='Rates change on Fridays, Saturdays and nights before holidays. Group rates by size, nights and season are given in your quotation.',
 h_extra='Evening and morning', fire='Campfire (per evening)', fire_t=['10–19 guests', '20–29 guests', '30 guests or more'], taki='Morning takigyo (Fridays 6:30)', free='Free', tour='Meihodo Tour + one experience (per person)',
 child_rule='Tour: primary-school children half price, pre-school children free.',
 calc_note='Enter the number of guests in each house (0 = not used). Tsudoi is for groups of 10 or more.',
 calc_dis='A guide based on our public rates (weekday, house at full capacity). The amount changes for houses with fewer guests and on Fridays, Saturdays and nights before holidays. The quotation gives the final amount.',
 c_fire='Campfire', c_tour='Meihodo Tour + experience', c_total='Total (guide)', w_grp='Tsudoi is for groups of 10 or more.',
 rows=[('Group size', 'From 10 to about 30 guests.'), ('Check-in / out', '15:00 / 11:00'), ('Rates', 'Rates change on Fridays, Saturdays and nights before holidays. Group rates by size, nights and season are given in your quotation.'),
       ('Changes', 'Free up to 14 days before; after that, reductions of up to 10% of the confirmed number are free.'),
       ('Group (Tsudoi) cancellation', '20–10 days 10% / 9–2 days 20% / day before 80% / same day 100%'), ('Weather', 'No campfire in rain (no charge).'),
       ('Transfers', 'Free transfers to and from JR Ichinokawa and JR Aso stations (please tell us in advance). No airport transfers.'),
       ('Children', "Primary-school children add ¥8,800 per child per night to the house rate; pre-school children stay free. Tour: primary-school half price, pre-school free. Meals are the same price as adults'."),
       ('Not available', 'New Year, Golden Week and Obon')],
)
NEW['zh-cn'] = dict(
 stats=[('6栋', '包栋 · 最多30位'), ('10位起', '团体使用'), ('15:00 / 11:00', '入住 · 退房')],
 cta_from='住宿 每位 ¥26,667起', cta_basis='迎宾馆、鸿胪馆8位入住时（每晚 · 不含餐 · 含税）', cta_btn='制作估价',
 day=[('15:00', 1, '抵达，大太鼓迎接', '在前台办理入住后，带您前往各栋。之后可在园内散步，或在栋内休息。', 0, 'top/odaiko2.w800.webp'),
      ('18:30', 0, '晚餐', '料亭的怀石或寿司套餐。也可只住宿不含餐。', 0, 'top/ryotei.w800.webp'),
      ('20:00', 0, '篝火', '木柴和看火由我们准备。雨天不举行。', 1, ''),
      ('6:30', 2, '清晨的瀑布修行', '每周五早晨，住宿客人可免费参加（请于前一天告知）。其他日期请与我们商量。', 1, 'top/taki.webp'),
      ('7:30', 0, '早餐', '在料亭享用日式早餐（7:30〜9:00）。', 0, ''),
      ('9:00', 0, '鸣凤堂导览与体验', '参观弓道场、武道场、茶室，并体验和太鼓、弓道、茶道中的一项（60〜90分钟）。不参加的客人可在栋内休息。', 1, 'top/kyudojo2.w800.webp'),
      ('11:00', 0, '退房', '如需续住请与我们联系。', 0, '')],
 h_day2='住两晚时的第二天',
 day2n=[('上午', '鸣凤堂导览与体验', '与住一晚时相同，有意者参加。'), ('下午', '前往阿苏游览，或再体验一项', '可前往草千里、大观峰。也可留在园内，参加其他体验。'),
        ('晚上', '晚餐与武道场的聚会', '第二晚可将武道场用于交流或发表（另收费，至23点）。'), ('第三天', '早餐后，11:00退房', '')],
 villa_note='分栋方式自由。以下费用为公开价格（平日 · 住满时）的参考。',
 th_w='每晚（住满）', th_pp='每位',
 edo_note='江户馆的费用为2位入住时；3〜4位按每增加1位加23,375日元估算。', min_note='迎宾馆、鸿胪馆4位起。',
 grp_note='周五、周六及节假日前一天等，费用会有变动。按人数、晚数、时期的团体价格，将在报价单中说明。',
 h_extra='夜晚与早晨', fire='篝火（每次）', fire_t=['10〜19位', '20〜29位', '30位以上'], taki='清晨的瀑布修行（每周五 6:30）', free='免费', tour='鸣凤堂导览＋一项体验（每位）',
 child_rule='导览：小学生半价，学龄前儿童免费。',
 calc_note='请输入每栋入住的人数（0＝不使用）。“集”适用于10位以上的团体。',
 calc_dis='此为根据公开价格（平日 · 住满时）计算的参考。人数较少的栋，以及周五、周六、节假日前一天，金额会有变动。正式金额以报价单为准。',
 c_fire='篝火', c_tour='鸣凤堂导览＋体验', c_total='合计（参考）', w_grp='“集”适用于10位以上的团体。',
 rows=[('人数', '10位起，约30位为止。'), ('入住 / 退房', '15:00 / 11:00'), ('费用', '周五、周六及节假日前一天等，费用会有变动。按人数、晚数、时期的团体价格，将在报价单中说明。'),
       ('人数变更', '14天前免费。之后，减少确定人数的10%以内也免费。'),
       ('团体（集）的取消费', '20〜10天前 10% / 9〜2天前 20% / 前一天 80% / 当天 100%'), ('天气', '雨天不举行篝火（不收费）。'),
       ('接送', 'JR市之川站、JR阿苏站免费接送（请提前联系）。不提供机场接送。'),
       ('儿童', '小学生每人每晚8,800日元，加在按栋费用上；学龄前儿童住宿免费。导览小学生半价、学龄前儿童免费。餐费与成人相同。'),
       ('不接受预订的时期', '年末年初、黄金周、盂兰盆节')],
)
NEW['zh-tw'] = dict(
 stats=[('6棟', '包棟 · 最多30位'), ('10位起', '團體使用'), ('15:00 / 11:00', '入住 · 退房')],
 cta_from='住宿 每位 ¥26,667起', cta_basis='迎賓館、鴻臚館8位入住時（每晚 · 不含餐 · 含稅）', cta_btn='製作估價',
 day=[('15:00', 1, '抵達，大太鼓迎接', '在櫃台辦理入住後，帶您前往各棟。之後可在園內散步，或在棟內休息。', 0, 'top/odaiko2.w800.webp'),
      ('18:30', 0, '晚餐', '料亭的懷石或壽司套餐。也可只住宿不含餐。', 0, 'top/ryotei.w800.webp'),
      ('20:00', 0, '篝火', '木柴和看火由我們準備。雨天不舉行。', 1, ''),
      ('6:30', 2, '清晨的瀑布修行', '每週五早晨，住宿客人可免費參加（請於前一天告知）。其他日期請與我們商量。', 1, 'top/taki.webp'),
      ('7:30', 0, '早餐', '在料亭享用日式早餐（7:30〜9:00）。', 0, ''),
      ('9:00', 0, '鳴鳳堂導覽與體驗', '參觀弓道場、武道場、茶室，並體驗和太鼓、弓道、茶道中的一項（60〜90分鐘）。不參加的客人可在棟內休息。', 1, 'top/kyudojo2.w800.webp'),
      ('11:00', 0, '退房', '如需續住請與我們聯絡。', 0, '')],
 h_day2='住兩晚時的第二天',
 day2n=[('上午', '鳴鳳堂導覽與體驗', '與住一晚時相同，有意者參加。'), ('下午', '前往阿蘇遊覽，或再體驗一項', '可前往草千里、大觀峰。也可留在園內，參加其他體驗。'),
        ('晚上', '晚餐與武道場的聚會', '第二晚可將武道場用於交流或發表（另收費，至23點）。'), ('第三天', '早餐後，11:00退房', '')],
 villa_note='分棟方式自由。以下費用為公開價格（平日 · 住滿時）的參考。',
 th_w='每晚（住滿）', th_pp='每位',
 edo_note='江戶館的費用為2位入住時；3〜4位按每增加1位加23,375日圓估算。', min_note='迎賓館、鴻臚館4位起。',
 grp_note='週五、週六及假日前一天等，費用會有變動。按人數、晚數、時期的團體價格，將在報價單中說明。',
 h_extra='夜晚與早晨', fire='篝火（每次）', fire_t=['10〜19位', '20〜29位', '30位以上'], taki='清晨的瀑布修行（每週五 6:30）', free='免費', tour='鳴鳳堂導覽＋一項體驗（每位）',
 child_rule='導覽：小學生半價，學齡前兒童免費。',
 calc_note='請輸入每棟入住的人數（0＝不使用）。「集」適用於10位以上的團體。',
 calc_dis='此為根據公開價格（平日 · 住滿時）計算的參考。人數較少的棟，以及週五、週六、假日前一天，金額會有變動。正式金額以報價單為準。',
 c_fire='篝火', c_tour='鳴鳳堂導覽＋體驗', c_total='合計（參考）', w_grp='「集」適用於10位以上的團體。',
 rows=[('人數', '10位起，約30位為止。'), ('入住 / 退房', '15:00 / 11:00'), ('費用', '週五、週六及假日前一天等，費用會有變動。按人數、晚數、時期的團體價格，將在報價單中說明。'),
       ('人數變更', '14天前免費。之後，減少確定人數的10%以內也免費。'),
       ('團體（集）的取消費', '20〜10天前 10% / 9〜2天前 20% / 前一天 80% / 當天 100%'), ('天氣', '雨天不舉行篝火（不收費）。'),
       ('接送', 'JR市之川站、JR阿蘇站免費接送（請提前聯絡）。不提供機場接送。'),
       ('兒童', '小學生每人每晚8,800日圓，加在按棟費用上；學齡前兒童住宿免費。導覽小學生半價、學齡前兒童免費。餐費與成人相同。'),
       ('不接受預訂的時期', '年末年初、黃金週、盂蘭盆節')],
)
NEW['ko'] = dict(
 stats=[('6동', '독채 · 최대 30명'), ('10명부터', '단체 이용'), ('15:00 / 11:00', '체크인 · 체크아웃')],
 cta_from='숙박 1인 ¥26,667부터', cta_basis='게이힌칸·고로칸을 8명이 이용할 경우(1박 · 식사 없음 · 세금 포함)', cta_btn='견적 만들기',
 day=[('15:00', 1, '도착, 큰 북의 맞이', '프런트에서 접수 후 각 동으로 안내합니다. 짐을 풀고 부지를 산책하거나 동에서 쉬셔도 됩니다.', 0, 'top/odaiko2.w800.webp'),
      ('18:30', 0, '저녁 식사', '요정에서 가이세키 또는 스시 코스. 식사 없는 숙박도 가능합니다.', 0, 'top/ryotei.w800.webp'),
      ('20:00', 0, '모닥불', '장작과 불 관리는 저희가 준비합니다. 비 오는 날에는 하지 않습니다.', 1, ''),
      ('6:30', 2, '아침 폭포 수행', '매주 금요일 아침에는 숙박하시는 분이 무료로 참여할 수 있습니다(전날까지 알려 주세요). 다른 날은 상담해 주세요.', 1, 'top/taki.webp'),
      ('7:30', 0, '아침 식사', '요정에서 일본식 아침 식사(7:30〜9:00).', 0, ''),
      ('9:00', 0, '메이호도 투어와 체험', '궁도장·무도장·다실을 둘러보고 와다이코·궁도·다도 중 하나를 60〜90분 체험합니다. 참여하지 않는 분은 동에서 쉬세요.', 1, 'top/kyudojo2.w800.webp'),
      ('11:00', 0, '체크아웃', '연박도 상담해 주세요.', 0, '')],
 h_day2='2박하실 때의 둘째 날',
 day2n=[('오전', '메이호도 투어와 체험', '1박 때와 같이 원하는 분이 참여합니다.'), ('오후', '아소 나들이 또는 체험 하나 더', '구사센리나 다이칸보로. 부지에 남아 다른 체험을 할 수도 있습니다.'),
        ('밤', '저녁 식사와 무도장 모임', '둘째 날 밤에는 무도장을 교류나 발표 장소로 쓸 수 있습니다(유료, 23시까지).'), ('셋째 날', '아침 식사 후 11:00 체크아웃', '')],
 villa_note='동 배정은 자유입니다. 아래 요금은 공식 요금(평일 · 정원 기준)의 기준 금액입니다.',
 th_w='1박(정원 기준)', th_pp='1인당',
 edo_note='에도칸 요금은 2명 기준이며, 3〜4명은 1명마다 23,375엔을 더한 기준 금액입니다.', min_note='게이힌칸·고로칸은 4명부터.',
 grp_note='금요일·토요일·공휴일 전날 등은 요금이 달라집니다. 인원·숙박 수·시기에 따른 단체 요금은 견적서로 안내해 드립니다.',
 h_extra='밤과 아침', fire='모닥불(1회)', fire_t=['10〜19명', '20〜29명', '30명 이상'], taki='아침 폭포 수행(매주 금요일 6:30)', free='무료', tour='메이호도 투어＋체험 1가지(1인)',
 child_rule='투어는 초등학생 반값, 미취학 어린이는 무료입니다.',
 calc_note='동별로 숙박할 인원을 입력해 주세요(0＝사용 안 함). 츠도이는 10명 이상 단체를 위한 안내입니다.',
 calc_dis='공식 요금(평일 · 정원 기준)을 바탕으로 한 기준 금액입니다. 인원이 적은 동이나 금요일·토요일·공휴일 전날은 금액이 달라집니다. 정식 금액은 견적서로 안내해 드립니다.',
 c_fire='모닥불', c_tour='메이호도 투어＋체험', c_total='합계(기준)', w_grp='츠도이는 10명 이상 단체를 위한 안내입니다.',
 rows=[('인원', '10명부터 약 30명까지.'), ('체크인 / 체크아웃', '15:00 / 11:00'), ('요금', '금요일·토요일·공휴일 전날 등은 요금이 달라집니다. 인원·숙박 수·시기에 따른 단체 요금은 견적서로 안내해 드립니다.'),
       ('인원 변경', '14일 전까지 무료. 그 이후에도 확정 인원의 10%까지 감소는 무료입니다.'),
       ('단체(츠도이) 취소료', '20〜10일 전 10% / 9〜2일 전 20% / 전날 80% / 당일 100%'), ('날씨', '비 오는 날에는 모닥불을 하지 않습니다(요금 없음).'),
       ('송영', 'JR 이치노카와역·JR 아소역까지 무료로 송영합니다(사전에 연락해 주세요). 공항 송영은 하지 않습니다.'),
       ('어린이', '초등학생은 1인 1박 8,800엔을 동별 요금에 더합니다. 미취학 어린이 숙박은 무료입니다. 투어는 초등학생 반값, 미취학 무료. 식사는 성인과 같은 요금입니다.'),
       ('판매하지 않는 기간', '연말연시, 골든위크, 오본')],
)
for _k in T: T[_k].update(NEW[_k])

CSS = """<style>
.ts{max-width:960px}.ts p{line-height:2.05;letter-spacing:.04em}
.ts h2{margin:64px 0 20px;font-weight:300;font-size:22px;letter-spacing:.2em;color:var(--kin)}
.ts .ld{font-size:17px;margin:24px 0 0}.ts .cta{margin:26px 0 0;text-align:center}.ts .cta b{display:block;font-weight:300;font-size:26px;color:#fff;letter-spacing:.06em}.ts .cta small{display:block;font-size:12.5px;color:var(--kami2);margin:4px 0 16px;line-height:1.7}.ts .cta a{display:inline-block;border:1px solid var(--kin);color:var(--kami);padding:13px 30px;letter-spacing:.2em;text-decoration:none;font-size:15px}.ts .dy figure{margin:12px 0 0}.ts .dy figure img{display:block;width:100%;max-width:420px;aspect-ratio:16/9;object-fit:cover}.ts .dy2{margin-top:10px}.ts h3.d2{font-weight:300;font-size:17px;letter-spacing:.14em;color:var(--kami2);margin:38px 0 6px}.ts .dy .t.w{font-size:16px;font-family:inherit;letter-spacing:.1em}.ts .dis{font-size:12.5px;color:var(--kami2);line-height:1.8;margin:10px 0 0}.ts .hero::after,.ts .hero::before{content:none!important}.ts .hero img{filter:none!important}.ts .hero{position:relative;width:min(100vw,1280px);margin:0 0 0 50%;transform:translateX(-50%);height:auto;aspect-ratio:1707/1280;-webkit-mask-image:linear-gradient(90deg,transparent,#000 7%,#000 93%,transparent),linear-gradient(transparent,#000 10%,#000 86%,transparent);-webkit-mask-composite:source-in;mask-image:linear-gradient(90deg,transparent,#000 7%,#000 93%,transparent),linear-gradient(transparent,#000 10%,#000 86%,transparent);mask-composite:intersect;display:flex;align-items:flex-end;overflow:hidden}
.ts .hero img{position:absolute!important;inset:0;width:100%!important;height:100%!important;max-width:none;object-fit:cover}
.ts .hero .sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,14,23,.1),rgba(11,14,23,.85))}
.ts .hero p{position:relative;padding:28px 24px;font-size:16px;margin:0}
.ts .st{display:grid;grid-template-columns:repeat(3,1fr);border:1px solid var(--line);margin:28px 0}
.ts .st div{padding:14px 10px;text-align:center;border-right:1px solid var(--line)}.ts .st div:last-child{border:0}
.ts .st b{display:block;font-weight:400;font-size:20px;color:#fff}.ts .st span{font-size:12px;color:var(--kami2);letter-spacing:.1em}
.ts .pl{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:var(--line);border:1px solid var(--line);margin-top:24px}
.ts .pl div{background:var(--yami);padding:22px 18px}.ts .pl b{display:block;font-size:24px;font-weight:300;color:var(--kin);margin-bottom:6px}.ts .pl p{font-size:14px;line-height:1.9;margin:0}
.ts .dy{border-top:1px solid var(--line)}.ts .dy>div{display:grid;grid-template-columns:110px 1fr;gap:6px 28px;padding:20px 0;border-bottom:1px solid var(--line)}
.ts .dy .t{font-size:24px;color:#fff;font-family:"Cormorant Garamond",serif}.ts .dy .t small{display:block;font-size:12px;color:var(--kami2);font-family:inherit;letter-spacing:.15em}
.ts .dy h3{margin:0 0 4px;font-weight:400;font-size:18px}.ts .dy p{margin:0;font-size:14px;color:var(--kami2);line-height:1.9}
.ts .op{font-size:11px;border:1px solid var(--kin);color:var(--kin);padding:0 6px;margin-left:8px;vertical-align:2px;letter-spacing:.1em}
.ts table{width:100%;border-collapse:collapse;font-size:14px}.ts th{font-weight:400;font-size:12px;letter-spacing:.12em;color:var(--kin);text-align:left;padding:10px 8px;border-bottom:1px solid var(--line)}
.ts td{padding:12px 8px;border-bottom:1px solid var(--line);vertical-align:middle}.ts td.r,.ts th.r{text-align:right;white-space:nowrap}
.ts .bn{display:flex;align-items:center;gap:12px}.ts .bn img{width:72px;height:52px;object-fit:cover;display:block}.ts .bn a{font-size:12px;color:var(--kami2);text-decoration:underline}
.ts .nt{font-size:13px;color:var(--kami2);line-height:1.9;margin-top:10px}
.ts .fm{font-size:17px;text-align:center;border-top:1px solid var(--kin);border-bottom:1px solid var(--line);padding:18px 8px;margin:0 0 28px}
.ts .two{display:grid;grid-template-columns:1fr 1fr;gap:32px}
.ts h3.s{font-weight:400;font-size:16px;margin:0 0 10px}
.ts .calc{border:1px solid var(--line);padding:22px}.ts .cb{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.ts .cb label{border:1px solid var(--line);padding:10px;font-size:13px;display:block}.ts .cb input{width:100%;margin-top:4px}
.ts .cr{display:grid;grid-template-columns:1fr 1fr;gap:10px 24px;margin:18px 0}.ts .cr label{font-size:14px;display:flex;justify-content:space-between;align-items:center;gap:10px}
.ts input[type=number],.ts select{background:transparent;color:var(--kami);border:1px solid var(--line);padding:6px 8px;font:inherit;font-size:15px}.ts input[type=number]{width:80px;text-align:right}
.ts .cb input[type=number]{width:100%}
.ts .cr input[type=checkbox]{-webkit-appearance:checkbox;appearance:auto;width:22px;height:22px;min-height:0;padding:0;margin:0;border:0;background:none;accent-color:#c2a165;flex:none}
.ts .cr label{white-space:nowrap}.ts .cr select{max-width:70%}
.ts .out{border-top:1px solid var(--kin);padding-top:14px;font-size:14px;line-height:1.9}.ts .out .big{font-size:30px;color:#fff;font-family:"Cormorant Garamond",serif}
.ts .warn{color:#e0a072;font-size:14px}.ts .send{margin-top:14px;background:none;border:1px solid var(--kin);color:var(--kami);padding:12px 20px;cursor:pointer;letter-spacing:.1em}
.ts ol.fl{list-style:none;padding:0;margin:0 0 24px}.ts ol.fl li{display:grid;grid-template-columns:40px 1fr;gap:16px;padding:16px 0;border-bottom:1px solid var(--line)}
.ts ol.fl .n{font-size:24px;color:var(--kin);font-family:"Cormorant Garamond",serif}.ts ol.fl b{font-weight:400;display:block}.ts ol.fl span{font-size:14px;color:var(--kami2)}
.ts dl.rw div{display:grid;grid-template-columns:170px 1fr;gap:4px 20px;padding:12px 0;border-bottom:1px solid var(--line);font-size:14px}.ts dl.rw dt{color:var(--kin)}.ts dl.rw dd{margin:0}
@media (max-width:760px){.ts .pl,.ts .two,.ts .cr{grid-template-columns:1fr}.ts .cb{grid-template-columns:repeat(2,1fr)}.ts .dy>div{grid-template-columns:1fr}.ts dl.rw div{grid-template-columns:1fr}.ts .st b{font-size:16px}.ts .bn img{width:64px;height:46px}.ts table.vt tr:first-child{display:none}.ts table.vt tr{display:grid;grid-template-columns:1fr 1fr;border-bottom:1px solid var(--line);padding:10px 0}.ts table.vt td{border:0;padding:4px 2px;text-align:left}.ts table.vt td:first-child{grid-column:1/-1}.ts table.vt td[data-l]::before{content:attr(data-l);display:block;font-size:11px;color:var(--kin);letter-spacing:.08em}}
</style>"""

def yen(n): return '¥{:,}'.format(n)

def build(lang):
    t = T[lang]; pre = '' if lang == 'ja' else lang + '/'
    tpl = open(f'{ROOT}/sample/{pre}contact.html', encoding='utf-8').read()
    mod = {'ja': 'content_ja', 'en': 'content_en', 'zh-cn': 'content_zhcn', 'zh-tw': 'content_zhtw', 'ko': 'content_ko'}[lang]
    src = open(f'{G}/{mod}.py', encoding='utf-8').read()
    names = {}
    for k, *_ in B:
        m = re.search(r"(?:k|d)?['\"]?%s['\"]?[^\n]{0,40}?n='([^']+)'" % k, src)
        names[k] = m.group(1) if m else k
    base = '/sample/' if lang == 'ja' else f'/sample/{lang}/'
    P = []
    P.append(f'<div class="hero"><img src="/images/hp/tsudoi-group.w1200.webp" srcset="/images/hp/tsudoi-group.w1200.webp 1200w, /images/hp/tsudoi-group.webp 1707w" sizes="(max-width:960px) 100vw, 960px" alt="" loading="eager" style="object-position:50% 62%"></div><p class="ld">{E(t["lead"])}</p>'
             f'<div class="cta"><b>{E(t["cta_from"])}</b><small>{E(t["cta_basis"])}</small><a href="#calc">{E(t["cta_btn"])}</a></div>')
    P.append('<div class="st">' + ''.join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in t['stats']) + '</div>')
    P.append(f'<h2>{E(t["h_about"])}</h2><p>{E(t["about"])}</p><div class="pl">' + ''.join(f'<div><b>{E(a)}</b><p>{E(b)}</p></div>' for a, b in t['pillars']) + '</div>')
    d = ''
    for tm, dd, h, p, opt, im in t['day']:
        sm = f'<small>{E(t["day1"] if dd == 1 else t["day2"])}</small>' if dd else ''
        op = f'<span class="op">{E(t["opt"])}</span>' if opt else ''
        fg = f'<figure><img src="/images/{im}" alt="" loading="lazy"></figure>' if im else ''
        d += f'<div><div class="t">{tm}{sm}</div><div><h3>{E(h)}{op}</h3><p>{E(p)}</p>{fg}</div></div>'
    d2 = ''.join(f'<div><div class="t w">{E(a)}</div><div><h3>{E(h)}</h3>' + (f'<p>{E(p)}</p>' if p else '') + '</div></div>' for a, h, p in t['day2n'])
    P.append(f'<h2>{E(t["h_day"])}</h2><div class="dy">{d}</div><h3 class="d2">{E(t["h_day2"])}</h3><div class="dy dy2">{d2}</div>')
    rows = ''
    for k, w, mn, mx in B:
        cap = f'{mn}〜{mx}' if lang in ('ja', 'zh-cn', 'zh-tw') else f'{mn}–{mx}'
        rows += (f'<tr><td><div class="bn"><img src="/images/yado/{k}-0.webp" alt="" loading="lazy"><div>{E(names[k])}<br><a href="{base}yado-{k}.html">{E(t["more"])}</a></div></div></td>'
                 f'<td class="r" data-l="{E(t["th_p"])}">{cap}</td><td class="r" data-l="{E(t["th_w"])}">{yen(w)}</td><td class="r" data-l="{E(t["th_pp"])}">{yen(round(w / (2 if k == 'edokan' else mx)))}</td></tr>')
    par = ('（', '）') if lang in ('ja', 'zh-cn', 'zh-tw') else ('(', ') ')
    P.append(f'<h2>{E(t["h_villa"])}</h2><p>{E(t["villa_note"])}</p><table class="vt"><tr><th>{E(t["th_b"])}</th><th class="r">{E(t["th_p"])}</th><th class="r">{E(t["th_w"])}</th><th class="r">{E(t["th_pp"])}</th></tr>{rows}</table>'
             f'<p class="nt">{par[0]}{E(t["tax"])}{par[1]}{E(t["min_note"])} {E(t["edo_note"])} {E(t["grp_note"])}</p>')
    mrows = ''.join(f'<tr><td>{E(t["meals"][k])}</td><td class="r">{yen(v) if v else "—"}</td></tr>' for k, v in MEALS)
    P.append(f'<h2>{E(t["h_price"])}</h2><p class="fm">{E(t["formula"])}</p><div class="two">'
             f'<div><h3 class="s">{E(t["h_meal"])}</h3><table>{mrows}</table><p class="nt">{E(t["meal_note"])}</p></div>'
             f'<div><h3 class="s">{E(t["h_extra"])}</h3><table>' + ''.join(f'<tr><td>{E(t["fire"])} {E(lb)}</td><td class="r">{yen(v)}</td></tr>' for lb, (_, v) in zip(t['fire_t'], reversed(FIRE_T))) + f'<tr><td>{E(t["tour"])}</td><td class="r">{yen(TOUR)}</td></tr><tr><td>{E(t["taki"])}</td><td class="r">{E(t["free"])}</td></tr></table><p class="nt">{E(t["child_rule"])}</p>'
             f'<h3 class="s" style="margin-top:22px">{E(t["h_dojo"])}</h3><p class="nt">{E(t["dojo"])}</p></div></div>')
    cb = ''.join(f'<label>{E(names[k])}<input type="number" min="0" max="{mx}" value="{8 if k == "geihinkan" else 4 if k == "seiseisya" else 0}" data-k="{k}" data-w="{w}" data-mn="{mn}" data-mx="{mx}" data-ex="{EDO_EX if k == 'edokan' else 0}" data-n="{E(names[k])}"></label>' for k, w, mn, mx in B)
    mopt = ''.join(f'<option value="{v}">{E(t["meals"][k])}{" (+" + yen(v) + ")" if v else ""}</option>' for k, v in MEALS)
    P.append(f'<h2 id="calc">{E(t["h_calc"])}</h2><div class="calc"><p class="nt" style="margin-top:0">{E(t["calc_note"])}</p><div class="cb">{cb}</div><div class="cr">'
             f'<label>{E(t["c_nights"])}<input type="number" id="tn" min="1" max="7" value="1"></label><span></span>'
             f'<label>{E(t["c_child"])}<input type="number" id="tc" min="0" value="0"></label><label>{E(t["c_infant"])}<input type="number" id="ti" min="0" value="0"></label>'
             f'<label>{E(t["c_meal"])}<select id="tm">{mopt}</select></label><span></span>'
             f'<label>{E(t["c_fire"])}<input type="checkbox" id="tf" checked></label><label>{E(t["c_tour"])} ({yen(TOUR)})<input type="checkbox" id="tt" checked></label>'
             f'</div><div class="out" id="to"></div><p class="dis">{E(t["calc_dis"])}</p><button type="button" class="send" id="ts">{E(t["c_send"])}</button></div>')
    fl = ''.join(f'<li><span class="n">{i}</span><div><b>{E(a)}</b><span>{E(b)}</span></div></li>' for i, (a, b) in enumerate(t['flow'], 1))
    rw = ''.join(f'<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a, b in t['rows'])
    P.append(f'<h2>{E(t["h_terms"])}</h2><ol class="fl">{fl}</ol><dl class="rw">{rw}</dl>')
    # フォーム: contact.html のものをそのまま使い、ご用件を団体にする
    fm = re.search(r'<form id="cf".*?</form>', tpl, re.S).group(0)
    P.append(f'<h2 id="form">{E(t["h_form"])}</h2><p>{E(t["form_lead"])}</p>{fm}<p class="nt">{E(t["note"])}</p>')
    body = ''.join(P)
    L = dict(lodge=t['c_lodge'], chl=t['c_ch'], meals=t['c_meals'], fire=t['fire'], tour=t['tour'], total=t['c_total'], pp=t['c_pp'], g=t['c_guests'], nu=t['c_nightsu'],
             wgrp=t['w_grp'], wmin=t['w_min'], wmax=t['w_max'], wnone=t['w_none'], h=t['h1'], eve=t['c_eve'], child=t['c_child'], infant=t['c_infant'], meal=t['c_meal'])
    js = ("<script>(function(){const L=" + json.dumps(L, ensure_ascii=False) + ",EVE=" + str(EVE) + ",FT=" + json.dumps(FIRE_T) + ",GMIN=" + str(GRP_MIN) + ",TOUR=" + str(TOUR) + ",CH=" + str(CHILD) + ";"
          "const y=n=>'¥'+Math.round(n).toLocaleString('ja-JP'),$=i=>document.getElementById(i),ins=[...document.querySelectorAll('.cb input')];let txt='';"
          "function c(){let g=0,w=0,ok=true,msg='',lines=[];const n=Math.max(1,+$('tn').value||1),e=0;"
          "ins.forEach(i=>{let v=Math.max(0,Math.min(+i.dataset.mx,+i.value||0));i.value=v;if(!v)return;if(v<+i.dataset.mn){ok=false;msg=L.wmin}"
          "g+=v;const b=+i.dataset.w+Math.max(0,v-2)*(+i.dataset.ex),p=b*(n-e)+Math.round(b*EVE)*e;w+=p;lines.push(i.dataset.n+' '+v+L.g+' : '+y(p))});"
          "if(!g){$('to').innerHTML='<span class=warn>'+L.wnone+'</span>';txt='';return}"
          "if(g<GMIN)msg=msg||L.wgrp;const ch=Math.min(g,Math.max(0,+$('tc').value||0)),inf=Math.min(g-ch,Math.max(0,+$('ti').value||0)),ad=g-ch-inf;"
          "const m=+$('tm').value,cl=CH*ch*n,meal=m*(ad+ch)*n,unit=(ad+ch*.5),fi=$('tf').checked?(FT.find(x=>g>=x[0])||FT[FT.length-1])[1]:0,to=$('tt').checked?TOUR*unit:0,tot=w+cl+meal+fi+to;"
          "lines.push(L.lodge+' ('+n+L.nu+(e?', '+L.eve+' '+e:'')+') : '+y(w));if(cl)lines.push(L.chl+' : '+y(cl));if(meal)lines.push(L.meals+' : '+y(meal));if(fi)lines.push(L.fire+' : '+y(fi));if(to)lines.push(L.tour+' : '+y(to));"
          "$('to').innerHTML=lines.join('<br>')+'<div class=big>'+L.total+' '+y(tot)+'</div>'+(ad?L.pp+' '+y(tot/ad)+' / ':'')+g+L.g+(ch?' ('+L.child+' '+ch+')':'')+(inf?' ('+L.infant+' '+inf+')':'')+(msg?'<div class=warn>'+msg+'</div>':'');"
          "txt='【'+L.h+'】\\n'+lines.join('\\n')+'\\n'+L.total+' '+y(tot)+' / '+g+L.g+(ch?' ('+L.child+' '+ch+')':'')+(inf?' ('+L.infant+' '+inf+')':'')+'\\n'+L.meal+' : '+$('tm').selectedOptions[0].text+'\\n\\n'}"
          "document.querySelectorAll('.calc input,.calc select').forEach(x=>{x.addEventListener('input',c);x.addEventListener('change',c)});c();"
          "$('ts').addEventListener('click',()=>{const k=$('c-kind'),m=$('c-msg');if(k){const o=[...k.options].findIndex(x=>/団体|Group|团体|團體|단체/.test(x.text));if(o>=0)k.selectedIndex=o}if(m)m.value=txt+(m.value.replace(/^【[\\s\\S]*?\\n\\n/,''));$('form').scrollIntoView({behavior:'smooth'});setTimeout(()=>m&&m.focus(),500)});"
          "})()</script>")
    out = re.sub(r'<title>[^<]*', '<title>' + E(t['title']), tpl, 1)
    out = re.sub(r'<section class="ph2">.*?</section><main class="wrap ct">.*?</main>',
                 lambda _: f'<section class="ph2"><small>{t["small"]}</small><h1>{E(t["h1"])}</h1><p class="sub" style="letter-spacing:.2em;color:var(--kami2)">{E(t["sub"])}</p></section><main class="wrap ct ts">{body}</main>', out, 1, flags=re.S)
    out = out.replace('</head>', CSS + '</head>', 1)
    out = out.replace('</body>', js + '</body>', 1)
    # 言語の切り替えは各言語の tsudoi.html へ
    out = re.sub(r'(href="/sample/(?:(?:en|zh-cn|zh-tw|ko)/)?)contact\.html"', r'\1tsudoi.html"', out)
    dst = f'{ROOT}/sample/{pre}tsudoi.html'
    open(dst, 'w', encoding='utf-8').write(out)
    return dst

if __name__ == '__main__':
    for lang in T: print(build(lang))
