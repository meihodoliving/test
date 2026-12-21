# English
HTMLLANG = 'en'
LIVELANG = 'en'
ASO = 'en'
CJK_NOWRAP = False
FONT = None

COMMON_NOTES = ['Children cannot take part on their own. A parent or guardian must come with them.',
                'You can book an experience without staying overnight.',
                'Depending on our instructors\' schedules and other bookings, we may suggest another date or time, or may not be able to accept a request.',
                'All experiences take place at Meihodo, 1943-28 Nagakusa, Aso City, Kumamoto.']

EXP_T = {
 'samurai': dict(n='Samurai Experience', r='SAMURAI EXPERIENCE', dur='About 3 hours',
   lead=['Iaido, the tea ceremony, kyudo and the great taiko drum,', 'taken together in about three hours.'],
   body=['A programme for experiencing the martial arts and culture that people of the Edo period learned and handed down. You change into training wear, then take part in iaido, the tea ceremony, kyudo and the great taiko drum in turn.'],
   flow=[('Reception', 'You check in at the front desk.'), ('Change into training wear', 'You change into the training wear we provide.'), ('Iaido', 'You hear about the samurai experience and the sword, and watch a demonstration by the instructor. You then learn how to handle the sword (toho), sword etiquette (torei) and several forms.'), ('Tea ceremony', 'You move to the tea room, hear about the tea ceremony and are served a bowl of tea. After settling your mind, you head to the kyudo hall.'), ('Kyudo', 'In the kyudo hall you hear about kyudo and watch a demonstration by the instructor. You learn the eight stages of shooting, then shoot at the target and feel the 28-metre distance.'), ('Great taiko drum', 'You move to Meihodo\'s great taiko drum, one of the largest in the world, and strike it to close the experience.')],
   learn=[('The martial way', 'Handling the sword and the bow, and the etiquette of iaido and kyudo.'), ('Tea', 'How to receive and drink a bowl of tea.'), ('The great drum', 'Striking the great taiko and feeling its sound through your body.')],
   price=[('Adult (1 person)', 35000), ('Child (7–12, elementary school)', 17500)],
   notes=['Instruction is available in Japanese, English and Chinese.', 'Advance booking is required.', 'Training wear is provided.', 'Please wear clothes that are easy to change out of.']),
 'kyudo': dict(flow=[('Reception', 'You check in at the front desk.'), ('Change into kyudo wear', 'You change into the kyudo wear we provide and move to the dojo.'), ('About kyudo', 'An explanation of the history of kyudo, the bow and arrow, the eight stages of shooting (shaho hassetsu), and the texts Raiki Shagi and Shaho-kun.'), ('Demonstration and bow', 'You watch a demonstration by the instructor, then make a formal bow.'), ('Warm-up', 'You loosen your body before drawing the bow.'), ('Practising the eight stages', 'You practise in order the eight movements from taking your stance to releasing the arrow.'), ('Shooting', 'You shoot arrows under the instructor.'), ('The 28 metres', 'You feel the 28-metre distance to the target.')], n='Kyudo', r='JAPANESE ARCHERY',
   lead=['Through kyudo, the traditional Japanese martial art of archery,', 'you practise focus and a settled mind.'],
   body=['In the kyudo experience you learn traditional Japanese archery hands-on. An instructor teaches the basic posture and shooting form step by step, so first-timers can take part.'],
   learn=[('Etiquette', 'The etiquette at the core of kyudo.'), ('Basic form', 'How to hold, stand and draw the bow, in order.'), ('Focus', 'The concentration of the moment you draw.')],
   price=[('Adult (1 person)', 15000), ('Child (7–12, elementary school)', 7500)],
   notes=['Kyudo wear is provided.', 'Please book about 3 days ahead (same-day booking is sometimes possible).', 'Please wear clothes that are easy to change out of.']),
 'iaido': dict(flow=[('Reception', 'You check in at the front desk.'), ('Change into training wear', 'You change into the training wear we provide and move to the dojo.'), ('Greeting', 'A formal greeting in the dojo.'), ('About iaido', 'An explanation of the history of iaido and of the sword.'), ('Demonstration', 'The instructor gives a demonstration.'), ('Handling the sword and sword etiquette', 'You learn how to handle the sword (toho) and the etiquette shown to the sword (torei).'), ('Practising the forms', 'You practise several forms.'), ('Your own demonstration', 'At the end, you perform the forms yourself.')], n='Iaido', r='THE WAY OF THE SWORD',
   lead=['Through iaido,', 'you learn the mindset and etiquette of the samurai.'],
   body=['An experience in iaido etiquette and the basic forms of drawing and sheathing the sword (batto and noto). Under an instructor you learn correct posture and how to handle the sword, one step at a time.'],
   learn=[('Handling the sword', 'How to hold and handle the sword correctly and safely.'), ('Basic forms', 'The basic forms of drawing and sheathing.'), ('Etiquette', 'The etiquette at the core of iaido.')],
   price=[('Adult (1 person)', 15000), ('Child (7–12, elementary school)', 7500)],
   notes=['Martial arts wear is provided.', 'Please book about 3 days ahead (same-day booking is sometimes possible).', 'Please wear clothes that are easy to change out of.']),
 'kendo': dict(flow=[('Reception', 'You check in at the front desk.'), ('Change into training wear', 'You change into training wear and move to the martial arts hall.'), ('About kendo', 'An explanation of kendo.'), ('Sword handling and etiquette', 'You learn the basic sword handling (toho) and sword etiquette (torei) of kendo.'), ('Practice in armour', 'At the end, you put on the armour and practise.')], n='Kendo', r='JAPANESE FENCING',
   lead=['Through kendo,', 'you train etiquette and inner strength.'],
   body=['Using bamboo swords (shinai) and armour, an instructor teaches the basic techniques, footwork and etiquette of kendo in order.', 'It takes place in the indoor dojo, so you can join on rainy days too.'],
   learn=[('Basic movement', 'Correct posture and how to swing the shinai.'), ('Footwork', 'The footwork that kendo is built on.'), ('Etiquette', 'The etiquette at the core of kendo.')],
   price=[('Adult (1 person)', 15000), ('Child (7–12, elementary school)', 7500)],
   notes=['Kendo wear is provided.', 'Please book about 3 days ahead (same-day booking is sometimes possible).', 'Please wear clothes that are easy to change out of.']),
 'karate': dict(flow=[('Reception', 'You check in at the front desk.'), ('Change into karate wear', 'You change into karate wear and move to the martial arts hall.'), ('About karate', 'An explanation of karate.'), ('Demonstration', 'The instructor gives a demonstration.'), ('Etiquette', 'You learn the etiquette of karate.'), ('Using the body, and the punch', 'You learn stance and posture, then practise the punch repeatedly.'), ('Self-defence', 'At the end, you learn self-defence using karate movements.')], n='Karate', r='KARATE',
   lead=['Karate, born in Okinawa:', 'how to use the body, the punch, and self-defence.'],
   body=['An instructor teaches how the body is used in karate and the punch, step by step. At the end, you learn self-defence.', 'It takes place in the indoor dojo where armour and weapons are displayed, so you can join on rainy days too.'],
   learn=[('Using the body', 'Stance, posture and how force is passed through the body.'), ('The punch', 'The basic punch, practised repeatedly until you can do it.'), ('Self-defence', 'Ways to protect yourself using karate movements.')],
   price=[('Adult (1 person)', 15000), ('Child (7–12, elementary school)', 7500)],
   notes=['Karate wear is provided.', 'Please book about 3 days ahead (same-day booking is sometimes possible).', 'Please wear clothes that are easy to change out of.']),
 'bonseki': dict(flow=[('Reception', 'You check in at the front desk.'), ('To the Jujutsu Hall', 'You move to the Jujutsu Hall, where bonseki is held.'), ('About bonseki, and quiet sitting', 'You hear about bonseki and its history, then sit quietly to settle your mind.'), ('Demonstration by the instructor', 'The instructor shows how a piece is made.'), ('Making your piece', 'You decide the form you want to make and create your own piece.'), ('Viewing', 'Everyone views the finished pieces together.')], n='Bonseki', r='TRAY LANDSCAPES',
   lead=['A traditional Japanese art that draws mountains and water', 'with white sand and small stones.'],
   body=['Bonseki is a Japanese miniature-landscape art: natural stones and white sand are laid on a black tray to depict a scene from nature. An instructor teaches the techniques in order, so first-timers can take part.', 'It takes place in the indoor jujutsu hall, so you can join on rainy days too.'],
   learn=[('Sand and stones', 'Using white sand and small stones to show mountains and water.'), ('The tools', 'How to use the feathers, spoons and other bonseki tools.'), ('Quiet work', 'Time spent quietly on fine, careful work.')],
   price=[('Adult (1 person)', 12000), ('Child (7–12, elementary school)', 6000)],
   notes=['Kimono rental: ¥5,000 (tax incl.). Depending on the availability of our kimono dresser, we may not be able to offer it. Please tell us when you book if you would like it.', 'Please book about 3 days ahead.', 'This is delicate work that needs concentration.', 'Your piece is taken apart after a commemorative photo.']),
 'chado': dict(flow=[('Reception', 'You check in at the front desk.'), ('To the tea room', 'You move to the tea room Seirensha.'), ('About the tea ceremony', 'An explanation of the history of the tea ceremony and how the session proceeds.'), ('A bowl of tea', 'You are served a bowl of tea prepared by the instructor.'), ('Preparing tea and etiquette', 'You learn how to prepare tea and the etiquette of the tea ceremony.')], n='Tea Ceremony', r='CHADO',
   lead=['Through the way of tea,', 'you meet Japanese aesthetics and spirit.'],
   body=['You learn the manners of Japanese tea and take part in a full tea ceremony under an instructor.', 'It takes place in the indoor tea room Seirensha, so you can join on rainy days too.'],
   learn=[('Basic temae', 'The basic preparation of tea and its movements.'), ('Guest manners', 'How to receive and drink the tea.'), ('Ichigo ichie', 'The mind of the host and of the guest.')],
   price=[('Adult (1 person)', 10000), ('Child (7–12, elementary school)', 5000)],
   notes=['Kimono rental: ¥5,000 (tax incl.). Depending on the availability of our kimono dresser, we may not be able to offer it. Please tell us when you book if you would like it.', 'Please book about 3 days ahead (same-day booking is sometimes possible).', 'Chairs are available if sitting on your knees is difficult.']),
 'kado': dict(flow=[('Reception', 'You check in at the front desk.'), ('To Seirensha', 'You move to Seirensha, where kado is held.'), ('About kado', 'The instructor explains kado, the way of flowers.'), ('Demonstration by the instructor', 'The instructor arranges flowers to show you how.'), ('Arranging flowers', 'You arrange flowers yourself.'), ('Viewing', 'Everyone views the finished arrangements together.')], n='Kado', r='FLOWER ARRANGING',
   lead=['Through ikebana,', 'you meet seasonal flowers and Japanese aesthetics.'],
   body=['In the kado experience you learn the basics of arranging flowers with seasonal materials. It is quiet time spent looking at the flowers and deciding how to place them.'],
   learn=[('Basic arranging', 'The basics, such as the direction and height of each stem.'), ('Seasonal flowers', 'Arranging with the flowers of the season.'), ('Quiet time', 'Time with the flowers to settle the mind.')],
   price=[('Adult (1 person)', 16500)],
   notes=['Kimono rental: ¥5,000 (tax incl.). Depending on the availability of our kimono dresser, we may not be able to offer it. Please tell us when you book if you would like it.', 'We recommend booking 10 days ahead (same-day booking is sometimes possible).', 'Seasonal flowers are used, so the content changes through the year.']),
 'taiko': dict(flow=[('Reception', 'You check in at the front desk.'), ('To the taiko hall', 'You move to the taiko hall.'), ('About taiko', 'An explanation of the taiko drum and its history.'), ('Basic strokes', 'You learn the basic way of striking, including the stance and how to use the sticks.'), ('Striking the great drum', 'You learn how to strike the great taiko drum.'), ('Sounding the great drum', 'At the end, you strike one of the largest taiko drums in the world.')], n='Taiko', r='JAPANESE DRUMS',
   lead=['Play Japanese drums yourself', 'and feel their sound and rhythm.'],
   body=['You play Japanese taiko drums and feel the sound through your body. First-timers can take part.'],
   learn=[('Basic strokes', 'The correct stance and how to use the sticks (bachi).'), ('Rhythm', 'Playing in time with a rhythm.'), ('Playing together', 'Matching your sound with others in a group.')],
   price=[('Adult (1 person)', 12000), ('Child (7–12, elementary school)', 6000)],
   notes=['Please book about 3 days ahead.', 'Taiko wear can be rented.', 'Please wear clothes that are easy to move in.']),
 'takigyo': dict(flow=[('Reception', 'You check in at the front desk.'), ('Changing', 'You change into takigyo wear in the changing room.'), ('Greeting and explanation', 'A greeting in the martial arts hall, followed by an explanation of takigyo.'), ('To the waterfall', 'You move to the waterfall.'), ('The instructor goes first', 'The instructor first shows how to enter the waterfall.'), ('Entering the waterfall', 'You enter the waterfall yourself and spend time settling your mind.')], n='Takigyo', r='WATERFALL PRACTICE',
   lead=['Stand under a waterfall', 'to settle your breath and focus.'],
   body=['You stand in the cold water of a waterfall and settle your breathing and focus. It takes place at a waterfall within the grounds, among trees and rocks.'],
   learn=[('Breath', 'Settling your breathing and calming the mind.'), ('Focus', 'Turning your attention to one point amid the cold and the sound of the water.'), ('Nature', 'Time with yourself, surrounded by the falls and trees.')],
   price=[('Adult (1 person)', 5000)],
   notes=['You wear a training robe, which may become see-through. Please wear clothes underneath that are easy to move in and can get wet.', 'A shower is available afterwards. Please bring a change of clothes.', 'Please do not take part if you feel unwell.', 'It may be cancelled depending on the weather.']),
}
SHORT = {
 'kyudo': 'Through kyudo, Japanese archery, you practise focus and a settled mind.',
 'iaido': 'Through iaido, you learn the mindset and etiquette of the samurai.',
 'kendo': 'Through kendo, you train etiquette and inner strength.',
 'karate': 'Karate from Okinawa: how to use the body, the punch, and self-defence.',
 'bonseki': 'Draw mountains and water on a black tray with white sand and small stones.',
 'chado': 'Through the way of tea, meet Japanese aesthetics and spirit.',
 'kado': 'Through ikebana, meet seasonal flowers and Japanese aesthetics.',
 'taiko': 'Play Japanese drums yourself and feel their sound and rhythm.',
 'takigyo': 'Stand under a waterfall to settle your breath and focus.',
}

AMEN = ['Shampoo', 'Conditioner', 'Body soap', 'Toothbrush', 'Razor', 'Toner, lotion and make-up remover (OSAJI)']
AMEN_REQ = ['Hairbrush', 'Hair iron', 'Disposable slippers', 'Pyjamas']
EQ_MAP = {'エアコン': 'Air conditioning', '冷蔵庫': 'Refrigerator', '洗濯機': 'Washing machine', '珈琲マシーン（ジニアス）': 'Coffee machine (Genius)',
          'ウォシュレット': 'Bidet toilet', 'ドライヤー': 'Hair dryer', 'テレビ': 'TV', '無料Wi-Fi': 'Free Wi-Fi', 'ウォーターサーバー': 'Water dispenser',
          'ケトル': 'Kettle', '傘': 'Umbrellas', '室内履き': 'Indoor slippers'}
ROOMS_T = {
 'geihinkan': dict(n='Geihinkan', max='8 guests',
   lead=['A private residence with two wings.', 'One wing has an open-air bath.'],
   body=['The right wing has a living room and bathroom; the left wing has a living room, a Japanese-style bedroom and a bathroom. It suits families and groups.', 'The left wing has an open-air bath.'],
   info=[('Layout', '(Right) living room + bathroom / (Left) living room + Japanese-style bedroom + bathroom'), ('Size', '(Right) 43.2 m² / (Left) 30 m² + Japanese-style room of 8 tatami mats'), ('Bedrooms', '2'), ('Beds', 'King-size × 3 (plus 2 futon sets)'), ('Baths', '(Right) indoor hinoki bath / (Left) unit bath + open-air bath'), ('Toilets', '2')], madori='madori.webp',
   basis='per person when 8 guests share the villa.'),
 'korokan': dict(n='Kōrokan', max='8 guests',
   lead=['A quiet villa', 'with a large hinoki bath.'],
   body=['A living room that doubles as a bedroom sits in the centre, with a bedroom on each side, so it suits larger groups.', 'The right side has a large hinoki bath.'],
   info=[('Layout', '(Centre) living room with beds + (Right) Japanese-style room + bathroom / (Left) wooden-floor bedroom + bathroom'), ('Size', 'Living room 45 m² + two Japanese-Western rooms of 16 and 12 tatami mats'), ('Bedrooms', '3'), ('Beds', 'King-size × 4'), ('Baths', '(Right) large hinoki bath / (Left) unit bath'), ('Toilets', '2')], madori='madori.webp',
   basis='per person when 8 guests share the villa.'),
 'seiseisya': dict(n='Seiseisya', max='4 guests',
   lead=['A quiet space of natural materials,', 'with a round window and a hinoki bath.'],
   body=['A calm space built with natural materials. The round window of the tatami room looks out on the green of the garden.', 'The bath is made of hinoki cypress.'],
   info=[('Layout', 'Living room (zashiki) + bedroom + bathroom'), ('Size', 'Zashiki (Japanese-style room) 12 tatami mats + bedroom 10 tatami mats + counter space about 3 tatami mats'), ('Bedrooms', '1'), ('Beds', 'King-size × 1 (2 futon sets on request)'), ('Baths', 'Hinoki bath'), ('Toilets', '1')], madori='madori.webp',
   basis='per person when 4 guests share the villa.'),
 'bunshinkan': dict(n='Bunshinkan', max='4 guests',
   lead=['A quiet villa with a Japanese room and a living room,', 'suited to reading and meditation.'],
   body=['A villa with a Japanese-style room and a living room. The living room is enclosed by glass doors that open onto the engawa veranda.'],
   info=[('Layout', 'Japanese-style room + living room with bed + bathroom'), ('Size', 'Living room and bedroom 40 m² + Japanese-style room 7.5 tatami mats (plus a 50 m² terrace)'), ('Bedrooms', '1'), ('Beds', 'King-size × 1 (2 futon sets in the Japanese-style room on request)'), ('Baths', 'Unit bath'), ('Toilets', '1')], madori='madori.webp',
   basis='per person when 4 guests share the villa.'),
 'edokan': dict(n='Edokan', max='4 guests',
   lead=['A kitchen recreating an Edo-period kitchen, an irori hearth,', 'and a goemon-buro bath you can really use.'],
   body=['This villa has a kitchen recreating an Edo-period kitchen, an irori hearth, and a goemon-buro (iron-cauldron bath) that guests can use.', 'The living quarters have been renovated, with a tatami living room and a Western-style bedroom with beds.'],
   info=[('Layout', 'Living room + 2 bedrooms + bathroom + goemon-buro + Edo-style kitchen'), ('Size', 'Japanese-style room 8 tatami mats + irori room 20 m² + 2 bedrooms'), ('Bedrooms', '2'), ('Beds', 'Double × 2 (2 futon sets on request)'), ('Baths', 'Indoor hinoki bath + goemon-buro'), ('Toilets', '1')], madori='madori.webp',
   basis='per person when 2 guests share the villa.'),
 'hinokinoma': dict(n='Hinokinoma', max='2 guests',
   lead=['Surrounded by the scent and grain of natural hinoki,', 'with an indoor hinoki bath and an engawa veranda.'],
   body=['A villa built with natural hinoki cypress. It has an indoor hinoki bath and an engawa veranda.'],
   info=[('Layout', 'Japanese-style room + engawa + bathroom'), ('Size', 'Room of 16 tatami mats'), ('Bedrooms', '1 (Japanese-style room)'), ('Beds', 'King-size × 1'), ('Baths', 'Indoor hinoki bath'), ('Toilets', '1')], madori='madori.webp',
   basis='per person when 2 guests share the villa.'),
}
ROOM_ALT = {
 'geihinkan': ['Open-air bath', 'Geihinkan exterior', 'Interior', 'Bedroom'],
 'korokan': ['Large hinoki bath', 'Kōrokan gate', 'Japanese-style bedroom', 'Dining'],
 'seiseisya': ['Tatami room with a round window', 'Garden and Seiseisya', 'Hinoki bath', 'Bedroom'],
 'bunshinkan': ['Living room with glass doors', 'Bunshinkan exterior', 'Engawa', 'Living room'],
 'edokan': ['Edo-period kitchen', 'Irori hearth', 'Goemon-buro', 'Bedroom'],
 'hinokinoma': ['Hinoki bedroom', 'Hinokinoma exterior', 'Indoor hinoki bath', 'Japanese-style room'],
}
PLAN_SHORT = ['Room only', 'Breakfast', 'Dinner', 'Breakfast & dinner']
PLAN_NAMES = ['Room only', 'With breakfast', 'With dinner', 'With breakfast and dinner']
PLAN_DESC = {'素泊まり': 'The room only.',
             '朝食付き': 'Includes breakfast: a Japanese breakfast made with Aso ingredients.',
             '夕食付き': 'Includes dinner: a kaiseki meal made with local ingredients.',
             '2食付（朝・夕）': 'Includes breakfast and dinner. Dinner is a kaiseki meal made with local ingredients. You can change dinner to the sushi and kappo course (+¥16,500 per person, tax and service included).'}

S = dict(
 htmllang='en', site_title='Meihodo', a_film='Footage of Meihodo and Aso', a_logo='Meihodo', a_about='About Meihodo',
 rinen_h='<span class="l">鳴鳳堂</span>',
 rinen_yomi='',
 rinen_tag='Japanese culture, shared with the world',
 rinen_body='<p class="dan"><span class="l">When the phoenix sings, peace comes to the world.</span><span class="l">Meihodo was named with that wish.</span></p>\n    <p class="dan"><span class="l">Over forty years.</span><span class="l">On this land, held in the vast landscape of Aso,</span><span class="l">we have built one building, and then another.</span></p>\n    <p class="dan"><span class="l">Martial arts such as kyudo and iaido.</span><span class="l">Cultural arts such as the tea ceremony and bonseki.</span><span class="l">And architecture and gardens</span><span class="l">shaped by Japanese aesthetics.</span></p>\n    <p class="dan"><span class="l">With Japanese culture at its centre,</span><span class="l">we aim to be a place where people</span><span class="l">from around the world gather</span><span class="l">and learn from one another.</span></p>',
 a_michi='A student learning to hold the bow in the kyudo hall',
 michi_txt='<p>Kyudo, iaido, kendo, the tea ceremony, kado, taiko and more.</p>\n      <p>You can book an experience without staying overnight.</p>',
 michi_go='See the experiences', a_yado='A woman making tea by the round window of Seiseisya',
 yado_txt='<p>Geihinkan, Kōrokan, Seiseisya, Bunshinkan, Edokan and Hinokinoma.</p>\n      <p>Choose from private villas in Japanese architecture.</p>',
 yado_go='See the villas', a_shoku='A chef cutting tuna',
 shoku_txt='<p>Ryōtei Meihodo serves kappo cuisine made with ingredients of the four seasons.</p>',
 shoku_go='See the restaurant',
 acc_h='Access', acc_addr_l='Address', acc_addr='1943-28 Nagakusa, Aso City,<br>Kumamoto 869-2231, Japan', acc_st_l='Nearest stations',
 acc_st='JR Ichinokawa Station / JR Aso Station<br><small>Free pick-up from the station if you contact us in advance.</small>',
 acc_air_l='From the airport', acc_air='About 40 minutes by car from Kumamoto Airport', acc_ct_l='Contact', acc_map='Open in Google Maps', acc_more='Access guide', acc_alt='Aerial view of the Meihodo grounds',
 michi_title='Experiences | Meihodo', back_top='Top', back_top2='Back to top',
 mh_lead='<p class="f">From the martial arts to the tea ceremony, bonseki, kado and taiko.</p>\n  <p class="f">Meet the spirit and movements of Japanese culture in person.</p>\n  <p class="f">You can book an experience without staying overnight.</p>',
 a_sam='A samurai experience participant holding a sword', sam_n='Samurai Experience', sam_txt='Iaido, the tea ceremony, kyudo and the great taiko drum, taken together in about three hours.',
 more='Learn more', one_by_one='Or choose one at a time', a_kinds='Types of experience', budo='Martial arts', bunka='Culture & arts',
 mh_end='Choose your date and time and book online.</p>\n  <p style="font-size:.88em;opacity:.82">Depending on our instructors\' schedules and other bookings, we may suggest another date or time, or may not be able to accept a request.', bk_exp='Book an experience', rainy='Things to do on a rainy day',
 yado_title='Stay | Meihodo',
 yh_lead='<p class="f">Stay on the grounds of a place where you can practise Japanese martial arts and culture.</p>\n  <p class="f">Private villas surrounded by the nature of Aso.</p>\n  <p class="f">Choose from villas in Japanese architecture.</p>',
 a_rooms='Villas', yh_end='<p>Check-in 15:00　Check-out 11:00</p>\n  <p>The baths use heated water from Aso (not a hot spring).</p>',
 bk_stay='Book a stay', max_pre='Up to ', room_more='${esc(o.n)}: details and booking', l_kashi='Use', v_kashi='Private villa', l_max='Up to',
 a_guide='Guide', news='News', faq='FAQ', foot_addr='Meihodo　1943-28 Nagakusa, Aso City, Kumamoto 869-2231, Japan', proto='© 2018–2026 Meihodo Co., Ltd.',
 a_book='Booking', bk_btn='Book',
)
L = dict(
 site='Meihodo', back_list_exp='All experiences', back_list_room='All villas', back_top='Top', back_news='All news',
 hero_fact='{dur}　1–8 people', dur_def='60 min', learn='What you learn', flow='The day', price='Price', tax='tax incl.',
 f_dur='Duration', f_ppl='Group size', ppl='1–8 people', book_p='Choose your date and time and book directly.',
 book_btn='Book {n}', book_aso='Bookings are handled on the experience booking site asoview!.', others_exp='Other experiences', a_exp_photo='{n}',
 r_hero='Private villa　up to {max}', bath_note='The baths use heated water from Aso (not a hot spring).', photos='Photos', room='The villa',
 eq='Facilities', amen='Amenities', amen_req='On request', l_kashi='Use', v_kashi='Private villa', l_max='Up to', l_time='Times',
 v_time='Check-in 15:00　Check-out 11:00', a_plans='Rate plans', per='per person', basis='Prices are {basis}', taxsvc='Tax and service charge are included.',
 child_note='Children, per child per night: elementary school age ¥8,800; preschool children who need a futon ¥3,300; preschool children who need no futon or meals, free. Children\'s meals cost the same as adults\'.', madori_h='Floor plan', madori_note='The furniture layout and other details in the floor plan may differ from the actual room. One tatami mat is about 1.62 m².', season='Prices may vary by season.', book_room_p='Check availability and book directly.',
 book_hd='Bookings are handled by Meihodo’s booking page on the Jalan booking system.', others_room='Other villas', a_photo='Photo', a_close='Close',
 a_prev='Previous photo', a_next='Next photo', a_room_photo='{n} photo {i}', news_h='News', faq_h='FAQ', a_faq_toc='Question topics', back_news2='Back to all news',
)
SHOKU = dict(
 title='Dining | Ryōtei Meihodo', alt_hero='A chef cutting tuna', h1='Ryōtei Meihodo', sub='Kappo cuisine and sushi',
 lead='<p>Kappo cuisine and sushi made with ingredients of the four seasons.</p><p>Our head chef has devoted his career to Japanese cuisine. Wishing every guest to enjoy the meal, he prepares each dish with care, for a taste you will remember.</p><p>Guests who are not staying with us are also welcome to book.</p>',
 dinner='Dinner', breakfast='Breakfast', about='Good to know', taxin='tax incl.', taxex='excl. tax',
 c1=('Sushi & Kappo Omakase Course', 'The head chef slicing beef at the counter', 'A sushi chef presses each piece in front of you. A course of seasonal seafood sushi and seasonal kappo dishes.', '2–3 seasonal small dishes / sashimi of seasonal fish / grilled dish / fried dish / steamed dish / sushi / dessert'),
 c2=('Kappo Omakase Course', 'Kappo dishes with tempura and small plates', '', '2–3 seasonal small dishes / seasonal sashimi / grilled dish / fried dish / steamed dish / dessert'),
 c3=('Japanese Breakfast', 'A Japanese breakfast tray', 'Advance booking required.', ''),
 notes=['All courses are by reservation only. Guests who are not staying with us can also book. Depending on availability, we may not be able to accept your preferred time.', 'For groups, please contact us in advance.', 'Contents and prices may change depending on the ingredients available.', 'Please tell us about allergies or foods you cannot eat when you book. Changes on the day may not be possible.', 'Dinner for staying guests can be changed to the sushi and kappo course (+¥16,500 per person, tax and service included).'],
 book_p='Meals are included in certain stay plans.', book_btn='See the villas', contact='Contact　TEL +81-967-24-5090',
)

NEWS = [
 dict(k='fukkowari', d='2026.10.19', dl='19 October 2026 (Mon)', c='Notice', t='About the Kyushu Fukko-wari discount',
      sm='Meihodo’s official website is not currently accepting stay bookings that use the Kyushu Fukko-wari discount. Regular stay bookings are still open.',
      body='''<p>Thank you for your continued interest in Meihodo.</p>
<p>Meihodo’s official website is not currently accepting stay bookings that use the Kyushu Fukko-wari discount.</p>
<p>We apologise to guests who were planning to use it and thank you for your understanding.</p>
<p>Regular stay bookings are still open.</p>'''),
 dict(k='aso-level2', d='2026.09.01', dl='1 September 2026 (Tue)', c='Other', t='Mt Aso (Nakadake) volcanic alert level lowered from 3 to 2',
      sm='At 16:00 on 1 September 2026 the Fukuoka Regional Headquarters of the Japan Meteorological Agency lowered the alert level for Mt Aso’s Nakadake from 3 (do not approach the volcano) to 2 (do not approach the crater). Access to the Asosanjo plaza reopened at 9:00 on 2 September.',
      body='''<p>At 16:00 on 1 September 2026, the Fukuoka Regional Headquarters of the Japan Meteorological Agency lowered the volcanic alert level for Mt Aso’s Nakadake from 3 (do not approach the volcano) to 2 (do not approach the crater).</p>
<p>Following this, access to the Asosanjo plaza reopened at 9:00 on 2 September.</p>
<h3>Summary</h3>
<dl class="kv"><div><dt>Announced</dt><dd>1 September 2026 (Tue), 16:00</dd></div><div><dt>Issued by</dt><dd>Fukuoka Regional Headquarters, Japan Meteorological Agency</dd></div><div><dt>Alert level</dt><dd>Lowered from 3 (do not approach the volcano) to 2 (do not approach the crater)</dd></div><div><dt>Access to Asosanjo plaza</dt><dd>Reopened 2 September 2026 (Wed), 9:00</dd></div></dl>
<h3>If you plan to visit Mt Aso</h3>
<p>The alert level has been lowered, but restrictions remain around the crater. Please check the latest volcano and traffic information before you go.</p>
<p>The restricted area and access may change with volcanic activity. On site, please follow the signs and the instructions of staff.</p>
<h3>Where to check</h3>
<p>For the latest restrictions and access, see the <a href="https://www.city.aso.kumamoto.jp/">Aso City official website</a> (Japanese).</p>'''),
 dict(k='aso-fukkou', d='2026.09.01', dl='Bookings opened 1 September 2026 (Tue)', c='Stay', t='Aso Fukko-wari: Kumamoto support campaign',
      sm='Meihodo is a participating property in the Aso Fukko-wari (Kumamoto support campaign) run by Aso City. Eligible stays receive a discount of up to ¥5,000 and a ¥2,000 local coupon.',
      body='''<p>Meihodo is a participating property in Aso City’s campaign “Stay in Aso and support it! Kumamoto support campaign (Aso Fukko-wari)”.</p>
<p>For stays in the campaign period, you can receive a discount of up to ¥5,000 per person per night and a ¥2,000 local coupon. The coupon can be used at participating restaurants, souvenir shops and activity providers in Aso City.</p>
<p>To use it, please contact Meihodo directly by email or phone and say you would like to book a stay with the Aso Fukko-wari.</p>
<h3>Campaign period</h3>
<dl class="kv"><div><dt>Bookings open</dt><dd>From 1 September 2026 (Tue)</dd></div><div><dt>Eligible stays</dt><dd>Check-ins from 7 September (Mon) to 30 September 2026 (Wed). Multi-night stays are eligible.</dd></div></dl>
<p>The campaign may close before the end of the period if its budget runs out.</p>
<h3>Discount</h3>
<dl class="kv"><div><dt>¥10,000 or more per person per night (excl. tax)</dt><dd>¥5,000 off</dd></div><div><dt>¥5,000 to under ¥10,000 (excl. tax)</dt><dd>¥2,000 off</dd></div></dl>
<p>The same rules apply to adults and children. Stays under ¥5,000 per person per night (excl. tax) are not eligible.</p>
<h3>¥2,000 local coupon</h3>
<p>Each eligible guest receives a ¥2,000 local coupon. Please check the campaign rules for participating shops and conditions. It may not be combinable with other vouchers or discounts.</p>
<h3>How to book</h3>
<p>Aso Fukko-wari bookings are accepted only directly by email or phone. Our staff will check eligibility and availability.</p>
<dl class="kv"><div><dt>Email</dt><dd>meihodoliving@gmail.com</dd></div><div><dt>Phone</dt><dd>+81-967-24-5090</dd></div></dl>
<p>The discount is not applied automatically to bookings made through the regular booking system on our website. Bookings via Booking.com, Airbnb, Rakuten Travel, Jalan or other OTAs and travel agents are not eligible.</p>
<p>If you have already booked and would like to use it, please contact us by email or phone first so we can check eligibility.</p>'''),
]

FAQ = [
 ('About Meihodo', [
  ('What kind of place is Meihodo?', 'A cultural centre in Aso City, Kumamoto, devoted to passing on Japanese culture and letting people experience it. On 56,000 m² of grounds with 41 buildings we offer the samurai experience; martial arts such as kyudo, kendo, karate and iaido; cultural experiences such as the tea ceremony, kado, bonseki and taiko; and takigyo. There are also private villas and a restaurant, so you can stay surrounded by Japanese culture.'),
  ('Can I take part in an experience without staying?', 'Yes. You can book an experience without staying overnight. All experiences require advance booking, so please contact us early once your dates are set.')]),
 ('Staying', [
  ('What are the check-in and check-out times?', 'Check-in is from 15:00 and check-out is by 11:00.'),
  ('Is there parking?', 'Yes, there is plenty of free parking.'),
  ('Is there Wi-Fi?', 'Free Wi-Fi is available throughout.'),
  ('Can children stay?', 'Children of any age, from 0, are welcome. We can fit bed guards or provide futons on request.'),
  ('How much does it cost for children?', 'Per child per night (tax included): elementary school age ¥8,800; preschool children who need a futon ¥3,300; preschool children who need no futon or meals, free. From junior high school age, the adult rate applies. Children\'s meals cost the same as adults\': breakfast ¥2,750, kaiseki dinner ¥16,500, sushi and kappo course dinner ¥33,000 (tax included).'),
  ('How many bedrooms, beds, baths and toilets does each villa have?', 'The Villas page has a table comparing all six villas. Each villa\'s page shows its floor plan and the number of bedrooms, beds, baths and toilets.'),
  ('Can I bring pets?', 'We are sorry, but pets are not allowed.'),
  ('Can I smoke?', 'Smoking is not allowed inside the villas. You may smoke outdoors.'),
  ('Do your staff speak English or Chinese?', 'We have staff who speak English and Chinese.'),
  ('Is there a hot spring?', 'The baths use heated water from Aso (not a hot spring).'),
  ('Are the baths private?', 'Each villa has its own bath.'),
  ('Is there a washing machine?', 'Washing machines are available in Geihinkan and Kōrokan only.'),
  ('Can I stay for a long period?', 'Yes. Please email us with your preferred dates.')]),
 ('Experiences', [
  ('How do I book an experience?', 'Book online with the button on each experience page or the “Book an experience” button. You can also contact us by phone (+81-967-24-5090) or email (meihodoliving@gmail.com).'),
  ('Can I book on the day?', 'Same-day bookings are possible depending on availability.'),
  ('Is guidance available in English?', 'Yes, guidance and instruction are available in English.'),
  ('Can beginners take part?', 'Most of our guests are trying the experience for the first time.'),
  ('Can children take part?', 'Age limits apply to certain experiences, and for safety, height and other conditions apply to others. Please ask us in advance.'),
  ('What should I wear?', 'For the martial arts and takigyo we provide training wear, so please come in clothes that are easy to change out of. For cultural experiences we recommend clothes that are comfortable to sit in.'),
  ('Can I take part on a rainy day?', 'Yes, all experiences can go ahead in the rain.'),
  ('How long do experiences take?', 'The samurai experience takes about 3 hours; other experiences about 1 hour. Times can vary, so please tell us in advance if you have time limits.'),
  ('Can I do several experiences on the same day?', 'Depending on availability, yes.'),
  ('Does the kyudo experience use real bows?', 'You use fibreglass bows, the kind commonly used in kyudo.'),
  ('Do I need to sit on my knees for the tea ceremony?', 'If that is difficult, we can provide a floor chair.'),
  ('Can I take photos and videos?', 'Yes. For simple photos, our staff can also take a group photo on your phone after the experience.')]),
 ('Meals', [
  ('Are there plans with meals?', 'You can choose room only, with breakfast, with dinner, or with breakfast and dinner.'),
  ('Can you cater for vegetarians?', 'Yes. However, we use fish stock, so a fully vegan meal may be difficult.'),
  ('What are the meal times, and where are meals served?', 'Breakfast is from 7:30 to 9:00 and dinner from 18:30 to 20:00. Meals are generally served at the ryotei (our restaurant). Please book meal plans at least 3 days before your stay.'),
  ('Can you cater for allergies?', 'We do our best. Please let us know at least 3 days before your stay.'),
  ('Are there restaurants nearby?', 'Yes, there are restaurants in the area. We can book one for you on request.'),
  ('Can I bring my own food and drink?', 'Yes, you may bring your own food and drink.')]),
 ('Access', [
  ('What is the nearest station?', 'JR Ichinokawa Station or JR Aso Station.'),
  ('Is there a pick-up from the station?', 'If you contact us in advance, we offer free pick-up from JR Ichinokawa Station or JR Aso Station.'),
  ('Can you arrange a taxi?', 'Yes. Please ask at the front desk.')]),
 ('Filming and photography', [
  ('Can I do a cosplay shoot?', 'Yes. Please contact us by email or phone about the details and dates.'),
  ('Can I do commercial, YouTube or drone filming?', 'Yes. Fees depend on the content, so please contact us.'),
  ('Can I bring filming equipment?', 'Yes, as long as it does not disturb other guests.'),
  ('Can I book the whole site?', 'Yes, by paying for all villas plus the filming fee.'),
  ('Is there a changing room?', 'Yes. The room we provide depends on group size and bookings.')]),
 ('Booking and cancellation', [
  ('What is the cancellation policy?', '7–4 days before: 30% of the stay price<br>3–1 days before: 50%<br>On the day: 100%<br>No-show: 100%'),
  ('How can I pay?', 'Cash, bank transfer, credit card and electronic payment are accepted.'),
  ('Can I get a receipt?', 'Yes. Please ask.'),
  ('Can I make a group booking?', 'Yes, we accept group bookings. Please contact us in advance.'),
  ('We are a travel agency. Can we arrange stays?', 'Yes. We will send you our materials for travel agencies (floor plans, rates and terms). Please contact us by email at meihodoliving@gmail.com.')]),
]

ACCESS = dict(
 title='Access', h1='Access', sub='Nagakusa, Aso City, Kumamoto', alt='Aerial view of the Meihodo grounds',
 lead='<p>Meihodo is in Nagakusa, near Ichinokawa, in Aso City, Kumamoto.</p><p>You can come by car, train or plane.</p>',
 h_addr='Location', addr_l='Address', addr='1943-28 Nagakusa, Aso City, Kumamoto 869-2231, Japan', tel_l='Phone', mail_l='Email',
 h_map='Map', map_btn='Open in Google Maps', a_map='Map of Meihodo',
 h_car='By car', car=[('Fukuoka to Kumamoto IC', 'about 1 hr 30 min'), ('Kumamoto IC to Meihodo', 'about 1 hr'), ('Kumamoto City to Meihodo', 'about 1 hr')],
 car_n=['Free parking is available.'],
 h_train='By train', train=[('Kumamoto Station to Ichinokawa Station', 'about 1 hr 30 min'), ('Oita Station to Aso Station', 'about 2 hr 30 min'), ('Ichinokawa Station to Meihodo', 'about 30 min on foot')],
 train_n=['If you contact us in advance, we will pick you up free of charge at Ichinokawa Station or Aso Station.'],
 h_air='By air', air=[('Tokyo (Haneda) to Aso Kumamoto Airport', 'about 1 hr 30 min'), ('Osaka (Itami) to Aso Kumamoto Airport', 'about 1 hr 10 min'), ('Aso Kumamoto Airport to Meihodo (car or rental car)', 'about 40 min'), ('Airport Liner to JR Higo-Ōzu Station, then train to Ichinokawa Station', 'about 15 min + about 40 min')],
 air_n=[],
 book_p='For station pick-up or a taxi, please contact us by phone or email.',
 foot='Access',
)

ABOUT = dict(
 title='About Meihodo', h1='About Meihodo', sub='56,000 m² of grounds, 41 buildings', alt='A wooden bridge leading up to the Meihodo buildings', top_alt='The Meihodo grounds seen from the air',
 lead='<p>A quiet place, held by the mountains of Aso.</p><p>A martial arts hall, a kyudo range, a tea house, a waterfall and a great taiko drum. And villas to stay in, and a restaurant.</p><p>All of it stands within a single estate.</p><p>About 56,000 m² of grounds and 41 Japanese buildings.</p><p>Tea in the tea house in the morning. Arrows at the kyudo range at midday. Seasonal dishes at the restaurant in the evening.</p><p>Martial arts, tea, taiko and takigyo: many forms of Japanese culture, all in this one place.</p><p>You can come for an experience or a meal on its own, or combine them with a stay.</p><p>We hope people meet the spirit of Japanese culture here, and that exchange grows across borders and peoples.</p>',
 facts=[('Grounds', '56,000 m²'), ('Buildings', '41'), ('Location', 'Aso City, Kumamoto')],
 h_fac='On the grounds',
 # 2026-12-13 成り立ち(施設長から伺った事実。「創設者」と書く・年数は「およそ」)
 story_h='How Meihodo began',
 story=[['About forty years ago.', 'Were there not too few places in this country to study Japanese culture, to train in it, and to learn from one another?', 'With that thought, the founder began to build a place of learning here in Aso.', 'One day, a place where people from all over the world gather and learn from one another.', "That was the founder's wish."], ['The model was the domain schools that sustained the Edo period.', 'The Nisshinkan of Aizu. The Jishukan of Kumamoto.', 'With those schools that raised people in mind, the buildings went up one by one, based on the life of middle-ranking samurai of the Edo period.'], ['At first, it was a private academy where young people studied.', 'After the earthquake, the school took the name Meihodo.', 'Its lodgings were made ready, and today it welcomes guests from around the world.'], ['Born as a place of learning, it remains one today.']],
 items=[
  ('budojo', 'BUDOJO', 'Martial Arts Hall', 'A hall used for training in karate, kendo and other martial arts. Armour, weapons and materials on the martial arts are displayed here.'),
  ('kyudojo', 'KYUDOJO', 'Kyudo Range', 'The range for kyudo experiences and practice. You draw the bow in quiet and release the arrow towards the target.'),
  ('odaiko', 'ODAIKO', 'Great Taiko Drum', 'The great taiko drum, set in the drum hall. The open space in front becomes the stage when performances are held.'),
  ('seirensya', 'SEIRENSHA', 'Tea House (Seirensha)', 'The tea room where tea ceremony experiences are held. A garden opens out in front of the building.'),
  ('daikodo', 'JUJUTSUDO', 'Jujutsu Hall', 'A building once used as the dojo. Today bonseki and other experiences are held here.'),
  ('taki', 'OTAKIBA', 'Waterfall', 'A waterfall site that uses the terrain made by the Aso volcano. Takigyo experiences are held here.'),
  ('koro', 'KORO', 'Drum Tower', 'A tower on high ground looking over the grounds. A drum is kept here.'),
 ],
 h_next='At Meihodo', n_michi='Experiences', n_yado='Villas', n_shoku='Restaurant', n_access='Access',
 # 2026-12-18 施設長の決定: 見出しは「鳴鳳堂」をやめ「現代の桃源郷を目指して。」(名前がロゴ・見出し・ボタンで重なるため)。農業は来年からなので書かない
 top_h='<span>Towards a modern-day </span><span>utopia</span>', top_note='',
 top_txt='<p><span class="nw">One estate, </span><span class="nw">in the mountains of Aso.</span></p>\n      <p><span class="nw">Martial arts and culture are practised here, </span><span class="nw">with villas and a restaurant.</span></p>\n      <p><span class="nw">Japanese culture, </span><span class="nw">in dress, food and home.</span></p>',
 go='About Meihodo',
)

CMP_H = 'Compare the six villas'
CMP_COLS = ['Villa', 'Up to', 'Bedrooms', 'Beds', 'Baths', 'Toilets']

# 2026-12-13 施設長: 宿泊のお客様は朝7時の滝行が無料(前日までに連絡)、ほかの時間は要相談
TAKI_FREE = dict(list='Free for staying guests on Friday mornings', note=['Guests staying at Meihodo can join the 6:30 a.m. takigyo held every Friday free of charge (please let us know by the day before).', 'If you would like another day or time, please ask us.'])

# 2026-12-14 施設長の指示: 上の文章と成り立ちを一つにまとめる
ABOUT['one'] = [['A quiet place, held by the mountains of Aso.', 'A martial arts hall, a kyudo range, a tea house, a waterfall and a great taiko drum. And villas to stay in, and a restaurant.', 'All of it stands within a single estate.'], ['About forty years ago.', 'A place to study Japanese culture and to learn from one another.', 'With that thought, the founder began to build a place of learning here.', 'The model was the domain schools that sustained the Edo period: the Nisshinkan of Aizu and the Jishukan of Kumamoto.', 'Based on the life of middle-ranking samurai of the Edo period, the buildings went up one by one. Today, 41 Japanese buildings stand here.', 'At first, it was a private academy where young people studied.', 'After the earthquake, it took the name Meihodo and made its lodgings ready.'], ['Tea in the tea house in the morning. Arrows at the kyudo range at midday. Seasonal dishes at the restaurant in the evening.', 'Many forms of Japanese culture, all in this one place.', 'You can come for an experience or a meal on its own, or combine them with a stay.'], ['A place where people from all over the world gather and learn from one another.', "The founder's wish lives on here today."]]
