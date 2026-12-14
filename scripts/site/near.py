# -*- coding: utf-8 -*-
"""周辺情報(around) ページのデータと描画。
出どころ: お客様ページ(ゲストサービス)の「周辺のお店・観光案内」「阿蘇のアクティビティ」(2026-12-08 施設長の指示で公式HPにも載せる)。
営業時間・料金は変わるので載せない(地図と公式サイトへのリンクにする)。誇張した言い方はHPの決まりに合わせて直してある。
行の形: 分類|小分類|名前ja|名前en|場所ja|場所en|説明ja|説明en|車の分|緯度|経度|公式サイト(https://を除く)
"""
import html, math, re, urllib.parse

MEI = (32.9235488, 131.0129356)

# 2026-12-09: 観光10件と「少し足をのばして」5件の車の時間は、Claude が道のりから見積もった目安(5分単位)。ゲストサービス由来ではない。
# 2026-12-09: 西湯浦園地展望所を施設長の指示で追加。車の時間は Claude の見積もり、公式サイトは見つからないので空欄。
# 2026-12-09: 「レストラン 藤屋」は公式サイトに長期休業とあるため一覧から外した(再開したら戻す)。
# 2026-12-15: ASO MILK FACTORY を外し、乗馬・サイクリング・牧場と動物の10件を ROWS の末尾に追加(施設長の指示)。
ROWS = """
s||阿蘇神社|Aso Shrine|阿蘇市 一の宮町|Ichinomiya, Aso City|阿蘇の総社として知られる古社。門前町の散策も楽しめます。|An old shrine, the head shrine of Aso. The street in front of it is good for a walk.|20|32.9481|131.1157|asojinja.or.jp/
s||大観峰|Daikanbo|阿蘇市 北外輪山|Northern rim, Aso City|外輪山の展望所。阿蘇五岳とカルデラを一望できます。|A lookout on the outer rim, with a view over the five peaks of Aso and the caldera.|25|32.9964|131.0673|www.asocity-kanko.jp/spot/daikanbou/
s||西湯浦園地展望所|Nishiyunoura Lookout|阿蘇市 西湯浦(北外輪山)|Nishiyunoura, Aso City (northern rim)|ミルクロード沿いの外輪山の展望所。北山展望所とも呼ばれ、阿蘇五岳とカルデラを見渡せます。|A lookout on the outer rim along the Milk Road, also called the Kitayama lookout, with a view of the five peaks of Aso and the caldera.|20|32.9964|131.0160|
s||草千里ヶ浜|Kusasenri|阿蘇市|Aso City|草原と池が広がる景勝地です。|A wide grassland with ponds.|25|32.8818|131.0533|www.asocity-kanko.jp/spot/kusasenri/
s||阿蘇山 中岳火口|Mt. Aso Nakadake crater|阿蘇市|Aso City|火山活動により見学が規制される日があります。出発前に最新の情報をご確認ください。|On certain days, access is restricted because of volcanic activity. Please check the latest information before you go.|35|32.8847|131.0850|www.aso-volcano.jp/
s||米塚|Komezuka|阿蘇市|Aso City|お椀をふせたような形の小さな火山。車窓から見られます。|A small volcano shaped like an upturned bowl. You can see it from the car.|15|32.9055|131.0445|www.asocity-kanko.jp/spot/komeduka/
s||白川水源|Shirakawa Suigen (spring)|南阿蘇村|Minamiaso Village|湧き水の水源。水を汲むことができます。|A spring where the water wells up. You can fill a bottle.|40|32.8254|131.0953|www.vill.minamiaso.lg.jp/kiji0031111/index.html
s||上色見熊野座神社|Kamishikimi Kumanoimasu Shrine|高森町|Takamori Town|杉木立の中に、石灯籠の参道が続く神社です。|A shrine with a path of stone lanterns through cedar trees.|45|32.8538|131.1585|
s||押戸石の丘|Oshitoishi Hill|南小国町|Minamioguni Town|草原の丘に大きな石が並ぶ場所。カルデラとくじゅう連山を見渡せます。|Large stones on a grassy hill, with a view of the caldera and the Kuju mountains.|45|33.0308|131.0506|oshitoishi.net/
s||菊池渓谷|Kikuchi Gorge|菊池市|Kikuchi City|渓流沿いに遊歩道が続く渓谷です。|A gorge with a walking path along the stream.|40|33.0029|130.9451|
s||鍋ヶ滝公園|Nabegataki Falls|小国町|Oguni Town|滝の裏側を歩ける滝。入園は事前予約制です。|A waterfall you can walk behind. Entry is by advance reservation.|55|33.1376|131.0354|ogunitown.info/nabegataki/
a|h|阿蘇うま牧場|Aso Uma Bokujo (horse ranch)|阿蘇市 永草|Nagakusa, Aso City|鳴鳳堂からいちばん近い乗馬の牧場です。|The horse-riding ranch closest to Meihodo.|4|32.9302|131.0234|aso-uma.com/
a|h|阿蘇ハイランド乗馬クラブ|Aso Highland Riding Club|阿蘇市 乙姫|Otohime, Aso City|ガイドが馬を引くコースや、カルデラを眺めるコースがあります。夜に進むスターライトコースもあります。|Guide-led pony rides and a course with views of the caldera. There is also a night-time Starlight course.|8|32.9286|131.0419|www.frontierhorses.com/asohighlandridingclub
a|h|夢★大地 グリーンバレー|Green Valley|阿蘇市 湯浦(北外輪山)|Yunoura, Aso City (northern rim)|大観峰に近い外輪山の上の乗馬クラブです。草原の中を馬で進む外乗りができます。|A riding club on the outer rim near Daikanbo. Ride out across the grasslands.|28|33.0143|131.0601|www.gv-aso.com/
a|h|エル・パティオ牧場|El Patio Ranch|阿蘇市 一の宮町(やまなみハイウェイ沿い)|Ichinomiya, Aso City (Yamanami Highway)|阿蘇五岳とくじゅう連山を望む草原で、引き馬からホーストレッキングまであります。|Pony rides to horse trekking, on grasslands facing the Aso and Kuju mountains.|30|32.9915|131.1460|www.frontierhorses.com/elpatioranch
a|k|阿蘇ネイチャーランド|Aso Nature Land|阿蘇市 内牧|Uchinomaki, Aso City|熱気球(早朝)とパラグライダーの体験ができます。|Hot-air balloon rides (early morning) and paragliding experiences.|14|32.9698|131.0486|asonatureland.com/
a|c|あそBe隊 E-MTBツアー|Aso Be-tai E-MTB tour|集合: 道の駅阿蘇(阿蘇市 黒川)|Meet at Michi-no-Eki Aso (Kurokawa)|阿蘇の自然を知るガイドと、電動アシスト付きの自転車で草原などを走るツアーです。冬は休みの期間があります。|Guided rides on electric-assist bikes through the grasslands. Closed for part of the winter.|12|32.9370|131.0808|asobe-tai.com/
a|i|阿蘇健康農園|Aso Kenko Farm|南阿蘇村 河陽|Kawayo, Minamiaso|南阿蘇のいちご狩りの農園です。|A strawberry-picking farm in Minamiaso.|13|32.8929|131.0044|aso.farm/
a|i|阿蘇いちご畑 木之内農園|Aso Strawberry Field (Kinouchi Farm)|南阿蘇村 立野|Tateno, Minamiaso|南阿蘇のいちご狩りの農園です。|A strawberry-picking farm in Minamiaso.|15|32.8785|130.9808|www.kinouchifarm.com/
a|i|カップルズフルーツカントリー|Couples Fruit Country|阿蘇市 西町|Nishimachi, Aso City|季節の果物狩りができる農園です。公式サイトでは、ぶどう狩りとりんご狩りを案内しています。|A farm for seasonal fruit picking. Its website lists grape and apple picking.|16|32.9281|131.0990|copules.wixsite.com/my-site
a|i|高藤農園|Takafuji Farm|阿蘇市 一の宮町宮地|Miyaji, Ichinomiya, Aso City|阿蘇市のいちご狩りの農園です。|A strawberry-picking farm in Aso City.|18|32.9318|131.1119|www.takafujinouen.com/
a|i|心いちご園|Kokoro Strawberry Farm|南阿蘇村 中松|Nakamatsu, Minamiaso|土耕栽培のいちごを摘み取れる農園です。|Pick strawberries grown in the soil.|23|32.8365|131.0592|www.instagram.com/ko.ko.ro.15.en/
a|i|南阿蘇ふれあい農園|Minamiaso Fureai Farm|南阿蘇村 一関|Ichinoseki, Minamiaso|時間無制限の食べ放題があるいちご狩りの農園です。予約不要(先着順)です。|Strawberry picking with an all-you-can-eat course. No booking needed (first come, first served).|24|32.8364|131.0693|fureainoen.net/
a|i|南阿蘇 岩下さんちのいちご園|Iwashita Strawberry Farm|南阿蘇村 両併|Ryohei, Minamiaso|南阿蘇のいちご狩りの農園です。|A strawberry-picking farm in Minamiaso.|30|32.8170|131.1016|
a|i|やっと見つけたとっておきのいちご畑|Yatto Mitsuketa Totteoki no Ichigo-batake|南阿蘇村 両併|Ryohei, Minamiaso|南阿蘇のいちご狩りの農園です。|A strawberry-picking farm in Minamiaso.|31|32.8171|131.0899|
a|f|阿蘇カドリー・ドミニオン|Aso Cuddly Dominion|阿蘇市 黒川|Kurokawa, Aso City|クマや犬・猫、カピバラなどの動物とふれあえる施設です。|Meet bears, dogs, cats, capybaras and more.|9|32.9326|131.0669|www.cuddly.co.jp/
e|n|馬方そば屋|Umakata Sobaya|阿蘇市 永草(鳴鳳堂のすぐ近く)|Nagakusa, very close to Meihodo|石臼挽きの十割そば。山芋とろろそばや高菜を使ったそばのほか、そばとご飯物のセットもあります。|Stone-ground 100% buckwheat soba, including yam and takana soba, and set meals with rice.|4|32.9304|131.0208|
e|u|文吾うどん|Bungo Udon|阿蘇市 西町|Nishimachi, Aso City|甘めの出汁ともちもちの麺。大きな海老天がのる一杯があります。|Sweet broth and chewy noodles, with a bowl topped by a large shrimp tempura.|15|32.9371|131.0968|www.instagram.com/bungo_udon/
e|u|しんちゃんうどん|Shinchan Udon|阿蘇市 一の宮町|Ichinomiya, Aso City|古民家の雰囲気が残るうどん店。うどん定食や豆乳キムチうどんがあります。|An udon shop in an old house, with udon set meals and soy-milk kimchi udon.|20|32.9659|131.1148|
e|n|産庵(うぶあん)|Ubuan|阿蘇市 一の宮町坂梨|Sakanashi, Ichinomiya|古民家のそば店。くるみ出汁との食べ比べができ、自家製漬物も味わえます。|Soba in an old farmhouse. Compare regular and walnut dipping broth, with homemade pickles.|22|32.9393|131.1471|
e|n|久木野庵|Kugino-an|南阿蘇村|Minamiaso Village|地元・久木野の在来種のそば粉で打つ手打ちそばの店です。|Handmade soba from the native buckwheat of Kugino.|25|32.8236|131.0289|www.kuginoan.com/
e|y|あそ路|Asoji|阿蘇市 的石(JR市ノ川駅前)|By JR Ichinokawa Station|たかなめしで知られる、阿蘇の郷土料理の食堂です。|A diner for Aso local cuisine, known for takana-meshi (rice with pickled mustard greens).|4|32.9281|131.0081|asoji.com/
e|w|創作料理 いちの川|Ichinokawa|阿蘇市 永草(鳴鳳堂のすぐ近く)|Nagakusa, next to Meihodo|季節の懐石料理の店です。|A restaurant serving seasonal kaiseki.|5|32.9275|131.0125|www.aso-ichinokawa.com/
e|w|日本料理 さか本|Japanese Cuisine Sakamoto|阿蘇市 永草(鳴鳳堂のすぐ近く)|Nagakusa, very close to Meihodo|郷土料理や馬肉料理の膳がある日本料理店です。|A Japanese restaurant with set meals of local dishes and horse-meat cuisine.|5|32.9347|131.0329|nihonryorisakamoto.com/ja/
e|y|阿蘇料理 ひめ路|Himeji (Aso cuisine)|阿蘇市 乙姫|Otohime, Aso City|高菜飯やだご汁など、阿蘇の郷土料理の店です。|Aso local cuisine such as takana-meshi and dago-jiru soup.|6|32.9345|131.0415|aso-himeji.jimdofree.com/
e|w|梅くら|Umekura|阿蘇市|Aso City|和食のお店です。|A Japanese restaurant.|14|32.9426|131.0799|
e|y|めしのやまいち|Meshino Yamaichi|阿蘇市 内牧温泉|Uchinomaki Onsen|漬物店直営の食堂。あか牛ステーキ丼や高菜めし、だご汁などの郷土料理が味わえます。|Run by a pickle shop: aka-ushi steak bowl, takana rice, dago-jiru and other local dishes.|15|32.9751|131.0395|
e|y|いまきん食堂|Imakin Shokudo|阿蘇市 内牧温泉|Uchinomaki Onsen|「あか牛丼」で知られる食堂です。行列ができることもあります。|A diner known for its aka-ushi beef bowl. There may be a queue.|16|32.9750|131.0393|
e|w|和み食堂|Nagomi Shokudo|阿蘇市 一の宮町宮地|Miyaji, Ichinomiya|定食や熊本の料理を味わえる食堂です。|A diner serving set meals and Kumamoto dishes.|16|32.9381|131.1112|nagomisyokudou.foodre.jp/
e|w|古民家レストラン 阿蘇はなびし|Aso Hanabishi|阿蘇市 一の宮(阿蘇神社近く)|Ichinomiya, near Aso Shrine|古民家で味わう和食。あか牛を重箱でいただけます。|Japanese cuisine in an old house, including aka-ushi beef served in a lacquered box.|21|32.9493|131.1169|
e|y|高森田楽の里|Takamori Dengaku-no-Sato|高森町|Takamori Town|囲炉裏で焼く田楽と、地鶏の炭火焼きのお店です。|Dengaku grilled at an irori hearth, and charcoal-grilled local chicken.|35|32.8363|131.1361|www.dengakunosato.com/
e|y|高森田楽保存会|Takamori Dengaku Hozonkai|高森町|Takamori Town|田楽などの郷土料理の店です。|A restaurant for local cuisine such as dengaku.|39|32.8564|131.1579|dengaku-hozonkai.com/
e|g|大衆焼肉 月|Taishu Yakiniku Tsuki|阿蘇市 内牧温泉|Uchinomaki Onsen|内牧温泉街の焼肉店。あか牛の焼肉や馬刺しが味わえます。|A yakiniku restaurant in Uchinomaki Onsen serving aka-ushi beef and horse sashimi.|16|32.9747|131.0395|
e|g|よかよか亭 あか牛館 宮地店|Yokayokatei Akaushikan Miyaji|阿蘇市 一の宮(JR宮地駅前)|By JR Miyaji Station|肉屋直営。あか牛丼や焼肉、郷土料理があります。|Run by a butcher. Aka-ushi beef bowls, yakiniku and local dishes.|17|32.9379|131.1162|www.yokayoka-miyazi.com/
e|g|よかよか亭 坂梨本店|Yokayokatei Sakanashi|阿蘇市 一の宮町坂梨|Sakanashi, Ichinomiya|肉屋直営のあか牛料理のお店です。|Aka-ushi beef dishes from a butcher-run restaurant.|22|32.9413|131.1450|www.yokayoka-sakanashi.com/
e|g|あか牛の館|Akaushi-no-Yakata|南阿蘇村(道の駅 敷地内)|Minamiaso roadside station|あか牛専門の焼肉レストラン。店頭で精肉も販売しています。|A yakiniku restaurant specialising in aka-ushi beef; it also sells fresh meat.|26|32.8183|131.0405|www.aso-kugino.jp/akaushi.html
e|r|乙姫ラーメン|Otohime Ramen|阿蘇市 乙姫(国道57号沿い)|Otohime, Route 57|国道沿いのラーメン店。あっさりした豚骨スープに細麺です。|A roadside ramen shop with a light tonkotsu broth and thin noodles.|6|32.9346|131.0421|
e|r|らーめん ぎゃん。|Ramen Gyan|阿蘇駅前(坊中温泉 夢の湯 敷地内)|By JR Aso Station|豚骨らーめんや魚豚つけめんなどがあるラーメン店。太麺・細麺を選べます。|A ramen shop. Tonkotsu ramen and fish-pork tsukemen, with thick or thin noodles.|12|32.9362|131.0792|www.instagram.com/ramen_gyan.gyan.gyaaan/
e|r|大阿蘇ラーメン 火の国|Oaso Ramen Hinokuni|阿蘇市 黒川|Kurokawa, Aso City|豚骨スープにニンニク油、中太麺の熊本ラーメンの店です。|Kumamoto-style ramen: tonkotsu broth with garlic oil and medium-thick noodles.|12|32.9339|131.0787|www.instagram.com/ooaso.ra_men.hinokuni/
e|r|チュンチュンラーメン|Chun Chun Ramen|阿蘇市 内牧温泉|Uchinomaki Onsen|熊本ラーメンの店。豚骨スープに細麺、高菜めしとのセットもあります。|Kumamoto ramen: tonkotsu broth, thin noodles, and a set with takana rice.|15|32.9689|131.0460|
e|r|尺間ラーメン|Shakuma Ramen|阿蘇市 西町|Nishimachi, Aso City|濃厚な醤油豚骨のラーメンで知られる店です。|Known for its rich shoyu-tonkotsu ramen.|15|32.9379|131.1014|www.instagram.com/shakuma.ramen.aso/
o||コスギリゾート 湯ら癒ら|Kosugi Resort Yurayura|阿蘇市 乙姫|Otohime, Aso City|貸切の家族風呂のある温泉施設です。|A hot spring with private family baths.|7|32.9334|131.0414|www.kosugiresort.com/spa/
o||火の山温泉 どんどこ湯|Hinoyama Onsen Dondoko-yu|南阿蘇村 下野|Shimono, Minamiaso Village|阿蘇の山々を望む日帰り温泉です。|A day-use hot spring with views of the Aso mountains.|10|32.9045|130.9901|
o||阿蘇坊中温泉 夢の湯|Aso Bochu Onsen Yume-no-Yu|阿蘇市 黒川(JR阿蘇駅前)|Kurokawa, by JR Aso Station|JR阿蘇駅前にある日帰り温泉です。|A day-use hot spring by JR Aso Station.|12|32.9365|131.0789|aso-yumenoyu.com/
o||阿蘇内牧温泉 湯巡追荘|Aso Uchinomaki Onsen Yumeoiso|阿蘇市 内牧|Uchinomaki, Aso City|内牧温泉の温泉宿です。日帰り入浴ができるかは、お出かけ前にご確認ください。|An inn in Uchinomaki Onsen. Please check day-bathing availability before you go.|15|32.9735|131.0371|yumeoisou.com/
o||内牧温泉|Uchinomaki Onsen|阿蘇市 内牧|Uchinomaki, Aso City|阿蘇の温泉街。日帰り入浴ができる宿や共同浴場があります。|A hot spring town in Aso, with inns and public baths open to day visitors.|18|32.9753|131.0516|aso-onsen.net/
p|m|スーパーセンター トライアル 阿蘇店|Super Center TRIAL Aso|阿蘇市 黒川|Kurokawa, Aso City|食料品から日用品・衣料品まで揃う大型スーパーです。|A large supermarket with groceries, daily necessities and clothing.|13|32.9401|131.0812|www.trial-net.co.jp/shops/828/
p|m|えびすぱーな 阿蘇店|Ebisupana Aso|阿蘇市 蔵原|Kurahara, Aso City|地元の食材やお惣菜が揃うスーパーマーケットです。ホームワイドと同じ敷地にあります。|A supermarket with local produce and ready-made dishes, on the same site as Home Wide.|13|32.9371|131.0876|
p|m|ホームワイド 阿蘇店|Home Wide Aso|阿蘇市 蔵原|Kurahara, Aso City|日用品・雑貨・アウトドア用品などを扱うホームセンターです。|A home center for daily goods, household items and outdoor supplies.|13|32.9372|131.0869|tenpo.aeon-kyushu.info/homewide/detail/hw-aso/
p|m|スーパーマーケット みやはら 内牧店|Supermarket Miyahara Uchinomaki|阿蘇市 内牧|Uchinomaki, Aso City|内牧温泉街にある地元のスーパーマーケットです。|A local supermarket in the Uchinomaki hot spring area.|14|32.9692|131.0416|s-miyahara.com/
p|m|ダイレックス 阿蘇店|Direx Aso|阿蘇市 内牧|Uchinomaki, Aso City|食品・日用品・医薬品を扱うディスカウントストアです。|A discount store for food, daily goods and medicines.|15|32.9695|131.0503|www.ds-direx.co.jp/list/detail/7108
p|v|阿蘇ファームランド|Aso Farm Land|南阿蘇村|Minamiaso Village|阿蘇のお菓子や特産品など、お土産を幅広く扱う大型施設です。|A large complex with Aso sweets, local products and souvenirs.|13|32.8983|131.0068|asofarmland.co.jp/
p|v|道の駅 阿蘇|Michi-no-Eki Aso (roadside station)|阿蘇市 黒川(JR阿蘇駅前)|Kurokawa, by JR Aso Station|阿蘇の農産物・加工品・地酒など、お土産が揃います。|Local farm produce, processed foods and sake for souvenirs.|14|32.9370|131.0809|www.aso-denku.jp/
p|d|ドラッグストアコスモス 内牧店|Drugstore Cosmos Uchinomaki|阿蘇市 内牧|Uchinomaki, Aso City|医薬品・日用品・食品を扱うドラッグストアです。|A drugstore for medicines, daily goods and food.|16|32.9711|131.0478|www.cosmospc.co.jp/shop/kyushu/kumamoto/55604.html
p|d|ドラッグストアコスモス 阿蘇一の宮店|Drugstore Cosmos Aso Ichinomiya|阿蘇市 一の宮町宮地|Miyaji, Ichinomiya|医薬品・日用品・食品を扱うドラッグストアです。|A drugstore for medicines, daily goods and food.|16|32.9384|131.1088|www.cosmospc.co.jp/shop/kyushu/kumamoto/18524.html
p|d|ドラッグストアモリ 阿蘇一の宮店|Drugstore Mori Aso Ichinomiya|阿蘇市 一の宮町宮地|Miyaji, Ichinomiya|医薬品・日用品・食品を扱うドラッグストアです。|A drugstore for medicines, daily goods and food.|16|32.9387|131.1082|www.doramori.co.jp/store/8014.html
f||黒川温泉|Kurokawa Onsen|南小国町|Minamioguni Town|露天風呂めぐりで知られる温泉地です。|A hot spring village known for going from one open-air bath to another.|50|33.0780|131.1416|www.kurokawaonsen.or.jp/
f||熊本城|Kumamoto Castle|熊本市|Kumamoto City|熊本市の中心にある城。天守閣の中を見学できます。|The castle in the centre of Kumamoto City. You can go inside the main keep.|75|32.8062|130.7058|castle.kumamoto-guide.jp/
f||高千穂峡|Takachiho Gorge|宮崎県 高千穂町|Takachiho, Miyazaki|柱のような岩の崖が続く峡谷。貸しボートがあります。|A gorge lined with cliffs of columnar rock. Rowing boats are for hire.|80|32.7013|131.3007|takachiho-kanko.info/
f||湯布院|Yufuin|大分県 由布市|Yufu, Oita|由布岳のふもとの温泉地です。|A hot spring town at the foot of Mt. Yufu.|100|33.2667|131.3690|yufuin.gr.jp/
f||別府|Beppu|大分県 別府市|Beppu, Oita|温泉地。「地獄めぐり」で知られます。|A hot spring city, known for the "Hells" tour of hot springs.|120|33.3168|131.4687|www.beppu-jigoku.com/
e|t|ごはん屋OKAGE|Gohan-ya OKAGE|阿蘇市 永草(鳴鳳堂の近く)|Nagakusa, Aso City (near Meihodo)|チキン南蛮などの定食のお店です。|A set-meal restaurant; chicken nanban is one of the regular dishes.|5|32.9350|131.0320|
e|t|あおい食堂|Aoi Shokudo|阿蘇市 永草(鳴鳳堂の近く)|Nagakusa, Aso City (near Meihodo)|定食やハンバーガーなどが食べられる食堂です。|A diner serving set meals and burgers.|5|32.9349|131.0314|
e|t|Shokuzen家(植前家)|Shokuzen-ya|阿蘇市 赤水(鳴鳳堂の近く)|Akamizu, Aso City (near Meihodo)|定食や丼ものが食べられる食堂です。|A small diner serving set meals and rice bowls.|6|32.9154|130.9937|
e|t|おべんとうのヒライ 阿蘇坊中店|Obento no Hirai (Aso Bochu)|阿蘇市 黒川(JR阿蘇駅の近く)|Kurokawa, Aso City (near JR Aso Station)|お弁当とお惣菜のお店。店内でうどん・ラーメン・丼ものなどの食事もできます。|A bento and deli shop where you can also eat in: udon, ramen and rice bowls.|12|32.9335|131.0706|
a|h|阿蘇草千里乗馬クラブ|Aso Kusasenri Riding Club|阿蘇市 赤水(草千里ヶ浜)|Akamizu, Aso City (Kusasenri)|草千里ヶ浜の草原を、スタッフが引く馬に乗って回ります。5分から25分までのコースがあります。冬は休みの期間があります。|Staff-led horse rides across the Kusasenri grassland, with courses from 5 to 25 minutes. Closed for part of the winter.|25|32.8849|131.0525|aso-visitorcenter.com/
a|h|阿蘇 乗馬クラブ ブルーグラス|Aso Riding Club Bluegrass|高森町 高森|Takamori, Takamori Town|草原などを馬で進む外乗りのコースがある乗馬クラブです。食事処と宿も併設しています。|A riding club with trail rides out across the grasslands. It also has a restaurant and lodging.|35|32.8273|131.1285|aso-bluegrass.com/
a|c|MOYAI Tourist hub/Rental BICYCLE|MOYAI Tourist hub/Rental BICYCLE|阿蘇市 黒川(JR阿蘇駅前)|Kurokawa, by JR Aso Station|JR阿蘇駅前で、自転車を借りられる観光の拠点です。|A tourist hub by JR Aso Station where you can rent bicycles.|15|32.9371|131.0799|moyai-moyai.com/
a|c|阿蘇サイクル・クライミングベース CLAMP|Aso Cycle & Climbing Base CLAMP|阿蘇市 内牧温泉|Uchinomaki Onsen|内牧温泉にある、レンタサイクルと屋内のボルダリングの施設です。阿蘇山上から下るサイクリングもあります。|Bicycle rental and an indoor bouldering wall in Uchinomaki Onsen. There is also a downhill ride from the top of Mt. Aso.|20|32.9774|131.0464|aso.ne.jp/clamp/
a|c|アクティビティセンター南阿蘇|Activity Center Minamiaso|南阿蘇村 久石(道の駅 あそ望の郷くぎの内)|Kuseki, Minamiaso (Aso-bo-no-Sato Kugino roadside station)|道の駅 あそ望の郷くぎのの中にある、自転車を借りられる施設です。|A bicycle rental inside the Aso-bo-no-Sato Kugino roadside station.|30|32.8183|131.0410|minamiaso.info/
a|f|阿蘇ファームランド ふれあい動物王国|Aso Farm Land Fureai Animal Kingdom|南阿蘇村 河陽|Kawayo, Minamiaso|阿蘇ファームランドの中にある動物園です。約35種類の動物に、エサやりなどでふれあえます。大人の付き添いが必要です(子どもだけでは入れません)。|A petting zoo inside Aso Farm Land, with about 35 kinds of animals to meet and feed. Children must come with an adult.|15|32.8980|131.0069|asofarmland.co.jp/
a|f|モーモーファーム竹原牧場|Moomoo Farm Takehara Ranch|阿蘇市 西町|Nishimachi, Aso City|動物とふれあえる牧場です。乳しぼりや乗馬、ソーセージやバターづくりの体験があります。|A farm where you can meet the animals, with milking, horse riding, and sausage- and butter-making.|15|32.9297|131.0985|www.aso.ne.jp/~momo/
a|f|南阿蘇ふれあい動物園 フェアリーテール|Minamiaso Fureai Zoo Fairy Tale|高森町 色見|Shikimi, Takamori Town|牛舎の跡を使った小さな動物園です。カピバラやヤギ、ヒツジなどにふれたり、エサをあげたりできます。|A small zoo in a former cattle barn. Touch and feed capybaras, goats, sheep and more.|35|32.8394|131.1127|fairytale-zoo.com/
a|f|熊本市動植物園|Kumamoto City Zoological and Botanical Gardens|熊本市 東区|Higashi-ku, Kumamoto City|動物園と植物園がひとつになった熊本市の施設です。|Kumamoto City's zoo and botanical garden in one place.|60|32.7746|130.7477|www.ezooko.jp/
a|f|くじゅう自然動物園|Kuju Nature Zoo|大分県 九重町(やまなみハイウェイ沿い)|Kokonoe, Oita (Yamanami Highway)|放し飼いのヤギやヒツジ、シカ、ラマなどに、ふれたりエサをあげたりできる動物園です。|A zoo where goats, sheep, deer, llamas and others roam free; you can touch and feed them.|65|33.1418|131.2394|oita-zoo.com/
"""

# 2026-12-12 施設長の指示: 食事のジャンルはゲストサービスと同じ分け方にし、郷土料理→和食→あか牛・焼肉→ラーメン→定食・食堂→うどん→そば の順に並べる。
# 定食・食堂の4件(ROWS の末尾)はゲストサービスに載っている店。翻訳の並び(near_tr)がずれないよう、行は末尾に足してある。
SUBORD = {'e': ['y', 'w', 'g', 'r', 't', 'u', 'n']}
# 分類の見出しと小分類
CATS = [('s', 'SIGHTSEEING'), ('a', 'ACTIVITIES'), ('e', 'DINING'), ('o', 'HOT SPRINGS'), ('p', 'SHOPS'), ('f', 'FURTHER AFIELD')]
T = {
 'ja': dict(h='周辺情報', small='AROUND MEIHODO', foot='周辺情報',
            lead='鳴鳳堂の周りの観光、アクティビティ、食事、温泉、お店をご案内します。', asof='2026年12月時点の情報です。', fix='掲載内容の修正や取り下げのご希望は、鳴鳳堂までご連絡ください。', note='「約○km」と「車で約○分」は、鳴鳳堂からの車の道のりの目安です。営業日・営業時間・料金は、お出かけ前に各施設へご確認ください。',
            cat=dict(s='観光', a='アクティビティ', e='食事', o='周辺の日帰り温泉', p='お店', f='少し足をのばして'),
            chip=dict(s='観光', a='アクティビティ', e='食事', o='温泉', p='お店', f='少し遠くへ'),
            sub=dict(h='乗馬', k='空の体験(熱気球・パラグライダー)', c='サイクリング', i='いちご狩り・果物狩り(いちごは冬〜春)', f='牧場・動物', y='郷土料理・田楽', w='和食', g='あか牛・焼肉', r='ラーメン', t='定食・食堂', u='うどん', n='そば', m='スーパー・日用品', v='お土産', d='ドラッグストア'),
            onsen='鳴鳳堂のお風呂は、阿蘇の水を沸かしたお湯です（温泉ではありません）。温泉は周辺の施設をご利用ください。',
            dist='約{k}km', min='車で約{m}分', map='地図を開く', site='公式サイト', mapbtn='位置を図で見る', mapn='ロゴマークの場所が鳴鳳堂です。番号は下の一覧と同じです。上が北です。', km='km', desc='阿蘇市周辺の観光、アクティビティ、食事、日帰り温泉、お店を、鳴鳳堂からの車の時間とあわせてご案内します。'),
 'en': dict(h='Around Meihodo', small='AROUND MEIHODO', foot='Around Meihodo',
            lead='Sightseeing, activities, places to eat, hot springs and shops around Meihodo.', asof='Information as of December 2026.', fix='To request a correction or removal of a listing, please contact Meihodo.', note='Distances and driving times are approximate, by road from Meihodo. Please check opening days, hours and prices with each place before you go.',
            cat=dict(s='Sightseeing', a='Activities', e='Dining', o='Day-use hot springs nearby', p='Shops', f='Further afield'),
            chip=dict(s='Sightseeing', a='Activities', e='Dining', o='Hot springs', p='Shops', f='Further afield'),
            sub=dict(h='Horse riding', k='In the sky (hot-air balloon, paragliding)', c='Cycling', i='Strawberry & fruit picking (strawberries: winter to spring)', f='Farms & animals', y='Local cuisine & dengaku', w='Japanese cuisine', g='Aka-ushi beef & yakiniku', r='Ramen', t='Set meals & diners', u='Udon', n='Soba', m='Supermarkets & daily goods', v='Souvenirs', d='Drugstores'),
            onsen='The baths at Meihodo use heated Aso water (they are not hot springs). For a hot spring, please visit one of the places nearby.',
            dist='About {k} km', min='About {m} min by car', map='Open map', site='Official website', mapbtn='See positions on a diagram', mapn='The logo marks Meihodo. Numbers match the list below. North is up.', km='km', desc='Sightseeing, activities, dining, day-use hot springs and shops around Aso City, with driving times from Meihodo.'),
}
import near_tr as TR
from opencc import OpenCC
_S2T = OpenCC('s2tw')


def _tw(x):
    if isinstance(x, dict):
        return {k: _tw(v) for k, v in x.items()}
    return _S2T.convert(x) if isinstance(x, str) and x not in ('AROUND MEIHODO', 'km') else x


T['zh-cn'] = TR.T_ZH
T['zh-tw'] = _tw(TR.T_ZH)
T['zh-tw']['h'] = T['zh-tw']['foot'] = '周邊資訊'
T['ko'] = TR.T_KO

CSS = """<style>
.nr-lead{text-align:center;font-size:14px;line-height:2.1;color:#cfc6b4;margin:0 auto 8px;max-width:34em}
.nr-end{margin-top:56px}.nr-note{text-align:center;font-size:12px;line-height:2;color:#a99f8c;margin:0 auto;max-width:36em}
.nr-chips{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid rgba(194,161,101,.3);border-left:1px solid rgba(194,161,101,.3);margin:34px 0 0}
.nr-chips a{display:flex;align-items:center;justify-content:center;min-height:54px;padding:6px 4px;border-right:1px solid rgba(194,161,101,.3);border-bottom:1px solid rgba(194,161,101,.3);color:#ece4d3;text-decoration:none;font-size:13px;letter-spacing:.12em;text-align:center;line-height:1.5;transition:background .5s}
.nr-chips a:hover{background:rgba(194,161,101,.08)}
.nr-sec{padding-top:72px;text-align:center;scroll-margin-top:10px}
.nr-sec>small{display:block;font:500 11px/1 "Cormorant Garamond",serif;letter-spacing:.55em;color:#c2a165}
.nr-sec>h2{margin:14px 0 22px;font-weight:300;font-size:clamp(22px,2.6vw,28px);letter-spacing:.34em;padding-left:.34em}
.nr-on{font-size:13px;line-height:2;color:#cfc6b4;text-align:left;margin:0 0 18px;padding:14px 16px;border:1px solid rgba(194,161,101,.25)}
.nr-map{margin:0 0 6px;text-align:center}
.nr-map summary{display:inline-flex;align-items:center;gap:10px;min-height:44px;padding:0 22px;border:1px solid rgba(194,161,101,.45);font-size:12.5px;letter-spacing:.2em;color:#ece4d3;cursor:pointer;list-style:none}
.nr-map summary::-webkit-details-marker{display:none}
.nr-map summary::after{content:"";width:8px;height:8px;border-right:1px solid #c2a165;border-bottom:1px solid #c2a165;transform:rotate(45deg) translateY(-3px);transition:transform .4s}
.nr-map[open] summary::after{transform:rotate(-135deg) translateY(-3px)}
.nr-map svg{display:block;width:100%;max-width:640px;height:auto;margin:18px auto 0;background:#5d5a3c;border:1px solid rgba(194,161,101,.45)}
.nr-map .nr-cr{font-size:10.5px;line-height:1.7;margin-top:4px;color:#8f8672}
.nr-map .nm{font-size:13px;font-weight:700;fill:#0b0e17;stroke:#fff;stroke-width:3.6px;stroke-linejoin:round;paint-order:stroke;font-family:sans-serif}
.nr-map .mn{font-size:14.5px;font-weight:700;fill:#b3101e;stroke:#fff;stroke-width:4px;stroke-linejoin:round;paint-order:stroke;font-family:sans-serif}
.nr-map .ar{font-size:16.5px;font-weight:700;letter-spacing:4px;text-anchor:middle;fill:rgba(59,42,18,.82);stroke:rgba(255,255,255,.72);stroke-width:4px;stroke-linejoin:round;paint-order:stroke;font-family:sans-serif}
.nr-map .sc path{fill:none;stroke:#0b0e17;stroke-width:2}.nr-map .sc text{font-size:11.5px;font-weight:700;text-anchor:middle;fill:#0b0e17;stroke:#fff;stroke-width:3px;paint-order:stroke;font-family:sans-serif}
.nr-map p{font-size:11.5px;color:#a99f8c;margin:10px 0 0;line-height:1.9}
.nr-map .rg{fill:none;stroke:rgba(194,161,101,.28);stroke-width:1;stroke-dasharray:3 5}
.nr-map .rl{fill:#8f8672;font-size:11px;font-family:"Cormorant Garamond",serif;letter-spacing:.1em}
.nr-map .pt circle{fill:#0b0e17;stroke:#fff;stroke-width:1.8}
.nr-map .pt text{fill:#fff;font-size:13px;font-weight:700;text-anchor:middle;font-family:sans-serif}
.nr-map .pt:hover circle{fill:#c2a165}.nr-map .pt:hover text{fill:#0b0e17}
.nr-map .me>circle{fill:#fff;stroke:#c8102e;stroke-width:2.4}
.nr-sec h3{margin:36px 0 0;text-align:left;font-weight:400;font-size:14px;letter-spacing:.26em;color:#c2a165;padding-bottom:10px;border-bottom:1px solid rgba(194,161,101,.4)}
.nr-l{list-style:none;margin:0;padding:0;text-align:left}
.nr-l li{padding:18px 2px;border-bottom:1px solid rgba(194,161,101,.16);scroll-margin-top:16px}
.nr-l li:target{background:rgba(194,161,101,.07)}
.nr-hd{display:flex;justify-content:space-between;align-items:baseline;gap:12px}
.nr-hd b{font-weight:500;font-size:16.5px;letter-spacing:.06em;line-height:1.6}
.nr-hd b i{display:inline-block;min-width:1.5em;margin-right:8px;font:500 14px/1 "Cormorant Garamond",serif;color:#c2a165;font-style:normal}
.nr-mn{flex:none;text-align:right;line-height:1.6;font-size:11.5px;color:#c2a165;letter-spacing:.06em;white-space:nowrap}
.nr-cl{display:inline-block;margin:8px 0 0;padding:3px 10px;border:1px solid rgba(201,169,110,.55);color:#e6cf9c;font-size:11.5px;letter-spacing:.08em}.nr-ar{display:block;font-size:12px;color:#a99f8c;margin-top:2px}
.nr-jn{display:block;font-size:12px;color:#a99f8c;margin-top:2px}
.nr-l p{margin:8px 0 0;font-size:13.5px;color:#d9d0be;line-height:1.95}
.nr-ln{display:flex;flex-wrap:wrap;gap:6px 26px;margin-top:10px}
.nr-ln a{display:inline-flex;align-items:center;gap:10px;min-height:32px;font-size:12px;letter-spacing:.18em;color:#c2a165;text-decoration:none}
.nr-ln a i{display:block;width:22px;height:1px;background:#c2a165;transition:width .5s}.nr-ln a:hover i{width:38px}
@media (min-width:700px){.nr-chips{grid-template-columns:repeat(6,1fr)}}
.nr-map svg{background:#0b0e17;border:1px solid rgba(194,161,101,.55)}
.nr-map .nm{fill:#f4ecda;stroke:#0b0e17;stroke-width:3.6px;font-family:"Noto Serif JP",serif;font-weight:500;font-size:14px}
.nr-map .mn{fill:#e9cf96;stroke:#0b0e17;font-family:"Noto Serif JP",serif}
.nr-map .ar{fill:rgba(236,228,211,.6);stroke:rgba(11,14,23,.6);stroke-width:3px;font-family:"Noto Serif JP",serif;font-weight:400;letter-spacing:8px}
.nr-map .pt circle{fill:#c2a165;stroke:#0b0e17;stroke-width:1.6}.nr-map .pt text{fill:#0b0e17}
.nr-map .pt:hover circle{fill:#fff}
.nr-map .me>circle{fill:#fff;stroke:#c2a165;stroke-width:2.4}
.nr-map .sc path{stroke:#ece4d3}.nr-map .sc text{fill:#ece4d3;stroke:#0b0e17}
.nr-map svg.yk{display:none}
@media (min-width:1025px){.nr-map svg.hy{display:none}.nr-map svg.yk{display:block;max-width:none;width:min(94vw,1560px);position:relative;left:50%;transform:translateX(-50%)}.nr-map svg.sq{max-width:820px}}
.nr-gw{position:relative;overflow:hidden;border:1px solid rgba(194,161,101,.4);background:#1a1f2b}
.nr-gs{position:absolute;left:0;top:0;width:560px;height:400px;transform:scale(.75);transform-origin:0 0}
.nr-gs iframe{display:block;width:100%;height:100%;border:0;pointer-events:none}
.nr-go{position:absolute;left:5px;top:5px;width:304px;height:94px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:center;gap:8px;padding:0 20px;background:#0b0e17;border:1px solid rgba(194,161,101,.6);color:#ece4d3;font:400 21px/1.2 "Noto Serif JP",serif;letter-spacing:.06em;white-space:nowrap}
.nr-go b{font-weight:400;font-size:15px;letter-spacing:.2em;color:#c2a165}.nr-go i{font-style:normal;margin:0 .5em;color:#8f8672}
.nr-me{position:absolute;z-index:2;width:40px;height:40px;margin:-20px 0 0 -20px;border-radius:50%;background:#fff;border:2px solid #c2a165;box-shadow:0 1px 6px rgba(0,0,0,.45);box-sizing:border-box;object-fit:cover}
.nr-sub{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin:0 0 26px}
.nr-sub button{min-height:42px;padding:0 16px;border:1px solid rgba(194,161,101,.45);background:none;color:#ece4d3;font:400 13px/1.3 "Noto Serif JP",serif;letter-spacing:.1em;cursor:pointer;touch-action:manipulation}
.nr-sub button.on{background:#c2a165;border-color:#c2a165;color:#0b0e17}
.nr-chips a.on{background:rgba(194,161,101,.9);color:#0b0e17}
.nr-js .nr-sec{display:none}.nr-js .nr-sec.on{display:block;padding-top:48px}
.nr-g[hidden]{display:none}
.nr-gm{display:none}
.nr-l li{display:flex;flex-direction:column}.nr-l li .nr-rt{order:9;margin-top:10px}
.nr-rt summary{display:inline-flex;align-items:center;gap:10px;min-height:44px;padding:0 18px;border:1px solid rgba(194,161,101,.45);font-size:12.5px;letter-spacing:.18em;color:#c2a165;cursor:pointer;list-style:none}
.nr-rt summary::-webkit-details-marker{display:none}
.nr-rt summary::after{content:"";width:7px;height:7px;border-right:1px solid #c2a165;border-bottom:1px solid #c2a165;transform:rotate(45deg) translateY(-3px);transition:transform .3s}
.nr-rt[open] summary::after{transform:rotate(-135deg) translateY(-3px)}
.nr-gd{height:300px;margin-top:10px}
@media (min-width:1025px){.wrap.nr{max-width:1160px}.nr-l li{display:block;position:relative;padding:26px 452px 26px 4px;min-height:352px;box-sizing:border-box}
.nr-l li .nr-gm{display:block;position:absolute;right:4px;top:26px;width:420px;height:300px}.nr-chips{scroll-margin-top:86px}.nr-l li{scroll-margin-top:86px}.nr-l li .nr-rt{display:none}
.nr-hd b{font-size:22px}.nr-hd b i{font-size:18px}.nr-mn{font-size:14.5px}.nr-l p{font-size:16px;line-height:2}.nr-ar{font-size:14px}.nr-ln a{font-size:14px}.nr-sec h3{font-size:19px}}
</style>"""


# 2026-12-12 施設長の指示: 距離は直線ではなく、実際の道の距離を書く。
# Googleマップの車の道順(鳴鳳堂 → 各場所の位置)を 2026-12-12 朝に1件ずつ見て写したもの。(道のりkm, 車の分・5分単位)
# 米塚・木之内農園・えびすぱーな は図で選ばれた道の札が読めず、ほかの道の札と近くの店から見積もった値。
ROAD = {
    'ごはん屋OKAGE': (2.9, 5), 'あおい食堂': (2.8, 5), 'Shokuzen家(植前家)': (2.8, 5), 'おべんとうのヒライ 阿蘇坊中店': (6.5, 10),   # ゲストサービスに載せている道のりと時間
    '阿蘇神社': (12.9, 20),
    '大観峰': (18.4, 30),
    '西湯浦園地展望所': (22.2, 30),
    '草千里ヶ浜': (17.5, 25),
    '阿蘇山 中岳火口': (21.3, 30),
    '米塚': (16, 25),
    '白川水源': (22, 30),
    '上色見熊野座神社': (29.1, 35),
    '押戸石の丘': (25.3, 40),
    '菊池渓谷': (32.1, 40),
    '鍋ヶ滝公園': (35.1, 45),
    '阿蘇うま牧場': (1.7, 5),
    '阿蘇ハイランド乗馬クラブ': (4.3, 10),
    '夢★大地 グリーンバレー': (18.4, 30),
    'エル・パティオ牧場': (21.5, 30),
    '阿蘇ネイチャーランド': (9.9, 15),
    'あそBe隊 E-MTBツアー': (7.5, 10),
    '阿蘇健康農園': (8.1, 10),
    '阿蘇いちご畑 木之内農園': (10, 15),
    'カップルズフルーツカントリー': (9.8, 15),
    '高藤農園': (11.4, 15),
    '心いちご園': (17.9, 20),
    '南阿蘇ふれあい農園': (19.1, 25),
    '南阿蘇 岩下さんちのいちご園': (23.3, 30),
    'やっと見つけたとっておきのいちご畑': (22.1, 30),
    '阿蘇カドリー・ドミニオン': (6.2, 10),
    '馬方そば屋': (1.5, 5),
    '文吾うどん': (8.9, 15),
    'しんちゃんうどん': (14.3, 20),
    '産庵(うぶあん)': (13.8, 20),
    '久木野庵': (17.1, 25),
    'あそ路': (2.3, 5),
    '創作料理 いちの川': (1.9, 5),
    '日本料理 さか本': (2.8, 5),
    '阿蘇料理 ひめ路': (3.6, 5),
    '梅くら': (8, 15),
    'めしのやまいち': (9.2, 15),
    'いまきん食堂': (9.2, 15),
    '和み食堂': (10.3, 15),
    '古民家レストラン 阿蘇はなびし': (12.7, 20),
    '高森田楽の里': (26, 30),
    '高森田楽保存会': (29.2, 35),
    '大衆焼肉 月': (9.2, 15),
    'よかよか亭 あか牛館 宮地店': (10.8, 15),
    'よかよか亭 坂梨本店': (15.2, 20),
    'あか牛の館': (18.3, 25),
    '乙姫ラーメン': (3.7, 5),
    'らーめん ぎゃん。': (7.3, 10),
    '大阿蘇ラーメン 火の国': (9.1, 15),
    'チュンチュンラーメン': (9.1, 15),
    '尺間ラーメン': (9.4, 15),
    'コスギリゾート 湯ら癒ら': (3.7, 5),
    '火の山温泉 どんどこ湯': (6, 10),
    '阿蘇坊中温泉 夢の湯': (7.4, 10),
    '阿蘇内牧温泉 湯巡追荘': (9, 15),
    '内牧温泉': (10, 15),
    'スーパーセンター トライアル 阿蘇店': (8.1, 10),
    'えびすぱーな 阿蘇店': (8.1, 10),
    'ホームワイド 阿蘇店': (8, 10),
    'スーパーマーケット みやはら 内牧店': (8.7, 15),
    'ダイレックス 阿蘇店': (9.9, 15),
    '阿蘇ファームランド': (8.4, 15),
    '道の駅 阿蘇': (7.5, 10),
    'ドラッグストアコスモス 内牧店': (9.5, 15),
    'ドラッグストアコスモス 阿蘇一の宮店': (10.1, 15),
    'ドラッグストアモリ 阿蘇一の宮店': (10.6, 15),
    '黒川温泉': (37.8, 50),
    '熊本城': (37.6, 55),
    '高千穂峡': (59.8, 70),
    '湯布院': (71.3, 90),
    '別府': (94.6, 100),
    '阿蘇草千里乗馬クラブ': (17.6, 25),
    '阿蘇 乗馬クラブ ブルーグラス': (24.6, 35),
    'MOYAI Tourist hub/Rental BICYCLE': (7.4, 15),
    '阿蘇サイクル・クライミングベース CLAMP': (10.3, 20),
    'アクティビティセンター南阿蘇': (18.6, 30),
    '阿蘇ファームランド ふれあい動物王国': (8.4, 15),
    'モーモーファーム竹原牧場': (9.6, 15),
    '南阿蘇ふれあい動物園 フェアリーテール': (23.7, 35),
    '熊本市動植物園': (39.7, 60),
    'くじゅう自然動物園': (49.4, 65),
}
# 2026-12-12 施設長の指示: Googleマップの道順の図で、鳴鳳堂の位置(白い丸)に丸く小さくしたロゴを重ねる。
# 図は Google の枠(中は触れない・位置も読めない)なので、枠の大きさを 横560×縦400 に固定し、縮尺(z)を決め、
# 経由地を目的地と同じ場所に1つ入れて「ほかの道」が出ないようにしたうえで、白い丸の位置を1件ずつ目で見て合わせた。(縮尺, 左からpx, 上からpx)
# Google が選ぶ道が変わると白い丸の位置も少し動く。ずれたら、この表の数字を直す。
GPOS = {
    '阿蘇神社': (12, 130, 243),
    '大観峰': (11, 240, 263),
    '西湯浦園地展望所': (11, 310, 255),
    '草千里ヶ浜': (12, 181, 150),
    '阿蘇山 中岳火口': (12, 175, 141),
    '米塚': (13, 254, 109),
    '白川水源': (11, 244, 105),
    '上色見熊野座神社': (11, 196, 120),
    '押戸石の丘': (11, 241, 307),
    '菊池渓谷': (11, 329, 269),
    '鍋ヶ滝公園': (10, 260, 289),
    '阿蘇うま牧場': (15, 158, 292),
    '阿蘇ハイランド乗馬クラブ': (14, 111, 285),
    '夢★大地 グリーンバレー': (11, 246, 279),
    'エル・パティオ牧場': (11, 183, 259),
    '阿蘇ネイチャーランド': (12, 214, 284),
    'あそBe隊 E-MTBツアー': (12, 181, 223),
    '阿蘇健康農園': (12, 302, 153),
    '阿蘇いちご畑 木之内農園': (12, 327, 123),
    'カップルズフルーツカントリー': (12, 155, 220),
    '高藤農園': (12, 132, 218),
    '心いちご園': (11, 268, 121),
    '南阿蘇ふれあい農園': (11, 259, 120),
    '南阿蘇 岩下さんちのいちご園': (11, 239, 110),
    'やっと見つけたとっておきのいちご畑': (11, 248, 110),
    '阿蘇カドリー・ドミニオン': (13, 131, 237),
    '馬方そば屋': (14, 234, 248),
    '文吾うどん': (12, 158, 224),
    'しんちゃんうどん': (12, 132, 273),
    '産庵(うぶあん)': (11, 182, 214),
    '久木野庵': (11, 288, 111),
    'あそ路': (15, 254, 291),
    '創作料理 いちの川': (15, 209, 289),
    '日本料理 さか本': (14, 164, 277),
    '阿蘇料理 ひめ路': (14, 114, 276),
    '梅くら': (12, 182, 233),
    'めしのやまいち': (12, 241, 289),
    'いまきん食堂': (12, 242, 289),
    '和み食堂': (12, 137, 225),
    '古民家レストラン 阿蘇はなびし': (12, 129, 245),
    '高森田楽の里': (11, 216, 114),
    '高森田楽保存会': (11, 194, 120),
    '大衆焼肉 月': (12, 241, 289),
    'よかよか亭 あか牛館 宮地店': (12, 130, 225),
    'よかよか亭 坂梨本店': (11, 184, 215),
    'あか牛の館': (11, 282, 113),
    '乙姫ラーメン': (14, 110, 277),
    'らーめん ぎゃん。': (12, 183, 222),
    '大阿蘇ラーメン 火の国': (12, 184, 218),
    'チュンチュンラーメン': (12, 232, 279),
    '尺間ラーメン': (12, 151, 225),
    'コスギリゾート 湯ら癒ら': (14, 114, 280),
    '火の山温泉 どんどこ湯': (13, 327, 156),
    '阿蘇坊中温泉 夢の湯': (12, 184, 222),
    '阿蘇内牧温泉 湯巡追荘': (12, 245, 287),
    '内牧温泉': (12, 224, 290),
    'スーパーセンター トライアル 阿蘇店': (12, 181, 229),
    'えびすぱーな 阿蘇店': (12, 171, 224),
    'ホームワイド 阿蘇店': (12, 172, 224),
    'スーパーマーケット みやはら 内牧店': (12, 238, 279),
    'ダイレックス 阿蘇店': (12, 226, 280),
    '阿蘇ファームランド': (13, 326, 118),
    '道の駅 阿蘇': (12, 181, 223),
    'ドラッグストアコスモス 内牧店': (12, 229, 283),
    'ドラッグストアコスモス 阿蘇一の宮店': (12, 140, 226),
    'ドラッグストアモリ 阿蘇一の宮店': (12, 141, 226),
    '黒川温泉': (10, 223, 269),
    '熊本城': (10, 392, 149),
    '高千穂峡': (9, 228, 152),
    '湯布院': (9, 215, 275),
    '別府': (9, 197, 290),
    'ごはん屋OKAGE': (14, 169, 279),
    'あおい食堂': (14, 172, 279),
    'Shokuzen家(植前家)': (14, 354, 188),
    'おべんとうのヒライ 阿蘇坊中店': (13, 113, 244),
    '阿蘇草千里乗馬クラブ': (12, 181, 150),
    '阿蘇 乗馬クラブ ブルーグラス': (11, 217, 119),
    'MOYAI Tourist hub/Rental BICYCLE': (12, 181, 223),
    '阿蘇サイクル・クライミングベース CLAMP': (12, 231, 295),
    'アクティビティセンター南阿蘇': (11, 282, 113),
    '阿蘇ファームランド ふれあい動物王国': (13, 326, 118),
    'モーモーファーム竹原牧場': (12, 155, 220),
    '南阿蘇ふれあい動物園 フェアリーテール': (11, 228, 122),
    '熊本市動植物園': (10, 375, 137),
    'くじゅう自然動物園': (10, 197, 294),
}

GM_HL = {'ja': 'ja', 'en': 'en', 'zh-cn': 'zh-CN', 'zh-tw': 'zh-TW', 'ko': 'ko'}
ROUTE_T = {'ja': '道順を見る', 'en': 'Show the route', 'zh-cn': '查看路线', 'zh-tw': '查看路線', 'ko': '경로 보기'}
ROUTE_F = {'ja': '鳴鳳堂から', 'en': 'From Meihodo', 'zh-cn': '从鸣凤堂出发', 'zh-tw': '從鳴鳳堂出發', 'ko': '메이호도에서'}
ALL_T = {'ja': 'すべて', 'en': 'All', 'zh-cn': '全部', 'zh-tw': '全部', 'ko': '전체'}
ROUTE_A = {'ja': '鳴鳳堂からの車の道順(Googleマップ)', 'en': 'Driving route from Meihodo (Google Maps)', 'zh-cn': '从鸣凤堂出发的行车路线(Google地图)', 'zh-tw': '從鳴鳳堂出發的行車路線(Google地圖)', 'ko': '메이호도에서 가는 자동차 경로(Google 지도)'}


# 2026-12-12 施設長の指示: 閉業した店は載せない。臨時休業の店は「臨時休業」と記す(Googleマップの表示で確認)。
CLOSED = {'阿蘇うま牧場', 'しんちゃんうどん'}
CLOSED_T = {'ja': '臨時休業中(2026年12月時点)', 'en': 'Temporarily closed (as of December 2026)', 'zh-cn': '临时停业中(截至2026年12月)', 'zh-tw': '臨時停業中(截至2026年12月)', 'ko': '임시 휴업 중(2026년 12월 기준)'}

def items():
    out = []
    for ln in ROWS.strip().split('\n'):
        p = ln.split('|')
        assert len(p) == 12, ln
        out.append(dict(c=p[0], s=p[1], n={'ja': p[2], 'en': p[3]}, a={'ja': p[4], 'en': p[5]}, d={'ja': p[6], 'en': p[7]},
                        m=int(p[8]) if p[8] else None, ll=(float(p[9]), float(p[10])), u=p[11]))
    ds, as_ = [], []
    for o in out:
        if o['d']['ja'] not in ds:
            ds.append(o['d']['ja'])
        if o['a']['ja'] not in as_:
            as_.append(o['a']['ja'])
    assert len(ds) == len(TR.ZH_D) == len(TR.KO_D), (len(ds), len(TR.ZH_D), len(TR.KO_D))
    assert len(as_) == len(TR.ZH_A) == len(TR.KO_A), (len(as_), len(TR.ZH_A), len(TR.KO_A))
    for o in out:
        i, j = ds.index(o['d']['ja']), as_.index(o['a']['ja'])
        o['d'].update({'zh-cn': TR.ZH_D[i], 'zh-tw': _S2T.convert(TR.ZH_D[i]), 'ko': TR.KO_D[i]})
        o['a'].update({'zh-cn': TR.ZH_A[j], 'zh-tw': _S2T.convert(TR.ZH_A[j]), 'ko': TR.KO_A[j]})
    return out


def gview(ll):
    """Googleマップの枠(中は触れない)の中心と縮尺を決め、鳴鳳堂が枠の中心から何pxの所に来るかを返す。
    2026-12-12 施設長の指示: 鳴鳳堂の位置は、丸く小さくしたロゴで示す。枠の中の位置を知るために、地図の中心(ll)と縮尺(z)をこちらで決める。
    使える範囲は 横340×縦190px(左上の札と下のGoogleの表示を避ける)。その真ん中は枠の中心より35px下。"""
    for z in range(15, 6, -1):
        ax, ay = _merc(MEI[0], MEI[1], z); bx, by = _merc(ll[0], ll[1], z)
        ax, ay, bx, by = ax * 256, ay * 256, bx * 256, by * 256
        if abs(ax - bx) <= 340 and abs(ay - by) <= 190:
            break
    cx, cy = (ax + bx) / 2, (ay + by) / 2 - 35
    n = 256 * 2 ** z
    clon = cx / n * 360 - 180
    clat = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * cy / n))))
    return clat, clon, z, ax - cx, ay - cy


def km_xy(ll):
    dy = (ll[0] - MEI[0]) * 110.57
    dx = (ll[1] - MEI[1]) * 111.32 * math.cos(math.radians(MEI[0]))
    return dx, dy


# 2026-12-10 施設長の指示: 位置の図は、阿蘇の地形が分かる色付きの地図にする(見本を見せて決定)。
# 2026-12-12 施設長の指示: 色のはっきりした地形図は怖く見えるので、見本3案から「藍の濃淡」に決定(同じ地理院タイルの図を藍色の濃淡に塗り直したもの。-ai.webp)。
# 下地は国土地理院の地理院タイル(色別標高図+陰影起伏図)を重ねて画像にしたもの。出典を図の下に書く。
# 「少し足をのばして」だけ広い範囲の図。それ以外は阿蘇のカルデラが1枚に入る範囲。
BASES = {
    'aso': dict(img='/images/hp/aso-chikei-ai.webp', clat=32.925, clon=131.075, R=20.0, bar=10, areas=1),
    'wide': dict(img='/images/hp/aso-kouiki-chikei-ai.webp', clat=33.01, clon=131.09, R=42.0, bar=20),
    # 2026-12-12 施設長の指示: パソコンでは大きな地図を横いっぱいに見せる。横長(16:9)の図は、阿蘇の図と同じ縮尺で左右を広域の図から足したもの。
    'asoL': dict(img='/images/hp/aso-chikei-yoko-ai.webp', clat=32.925, clon=131.075, R=20.0, bar=10, W=1067, areas=1),
}
AREAS = [  # 緯度, 経度, 名前(ja, en, zh-cn, ko)
    (32.862, 131.100, '阿蘇五岳', 'Five peaks of Aso', '阿苏五岳', '아소 오악'),
    (33.025, 131.165, '北外輪山', 'Northern rim', '北外轮山', '북쪽 외륜산'),
    (32.968, 131.140, '阿蘇谷', 'Aso Valley', '阿苏谷', '아소다니'),
    (32.800, 131.030, '南郷谷', 'Nango Valley', '南乡谷', '난고다니'),
    (32.762, 131.120, '南外輪山', 'Southern rim', '南外轮山', '남쪽 외륜산'),
]
MAPX = {
    'ja': dict(me='鳴鳳堂', off='この先', ai=2, credit='地図：地理院タイル（色別標高図・陰影起伏図）を加工して作成。海域部は海上保安庁海洋情報部の資料を使用して作成。'),
    'en': dict(me='Meihodo', off='beyond', ai=3, credit='Map: made by processing GSI Tiles (colour elevation map and shaded relief map) of the Geospatial Information Authority of Japan. Sea areas use data from the Hydrographic and Oceanographic Department, Japan Coast Guard.'),
    'zh-cn': dict(me='鳴鳳堂', off='图外', ai=4, credit='地图：根据日本国土地理院的地理院瓦片（分色标高图、阴影起伏图）加工制作。海域部分使用日本海上保安厅海洋情报部的资料制作。'),
    'ko': dict(me='Meihodo', off='지도 밖', ai=5, credit='지도: 일본 국토지리원의 지리원 타일(색별 표고도·음영 기복도)을 가공하여 작성. 해역 부분은 일본 해상보안청 해양정보부 자료를 사용하여 작성.'),
}
MAPX['zh-tw'] = dict(me='鳴鳳堂', off=_S2T.convert('图外'), ai=4, credit=_S2T.convert(MAPX['zh-cn']['credit']), tw=1)
NAMED = ('s', 'o', 'f')   # 件数が少ない分類は、名前を図に直接書く。多い分類は番号だけ(重なるため)


def _merc(lat, lon, z=12):
    n = 2 ** z
    return (lon + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n


def _proj(B):
    kt = 40075.017 * math.cos(math.radians(B['clat'])) / 2 ** 12
    half = B['R'] / kt
    cx, cy = _merc(B['clat'], B['clon'])
    W = B.get('W', 600)
    return lambda ll: ((_merc(ll[0], ll[1])[0] - cx) / (2 * half) * 600 + W / 2, (_merc(ll[0], ll[1])[1] - (cy - half)) / (2 * half) * 600)


def _tw_(s):
    return sum(13.6 if ord(ch) > 0x2E7F else 7.4 for ch in s)


def svg_map(L, t, c='s', lang='ja', yoko=False):
    """阿蘇の地形図の上に場所を置いた図。L = [(番号, item, id)]"""
    E = html.escape
    X = MAPX[lang]
    B = BASES['wide' if c == 'f' else 'asoL' if yoko else 'aso']
    W = B.get('W', 600)
    P = _proj(B)
    nk = 'ja' if lang in ('ja', 'zh-cn', 'zh-tw') else 'en'
    g = f'<image href="{B["img"]}" x="0" y="0" width="{W}" height="600" preserveAspectRatio="none"/>'
    boxes = []   # 文字や丸が占めている四角 (x0, y0, x1, y1)

    def free(b):
        return b[0] >= 3 and b[1] >= 3 and b[2] <= W - 3 and b[3] <= 597 and not any(b[0] < q[2] and b[2] > q[0] and b[1] < q[3] and b[3] > q[1] for q in boxes)

    mx, my = P(MEI)
    # 丸の位置を先に決める(重なりは少しずらす)
    pos = [(mx, my)]
    boxes.append((mx - 26, my - 26, mx + 26, my + 26))
    pins = []
    for n, o, i in L:
        px, py = P(o['ll'])
        off = px < 14 or px > W - 14 or py < 14 or py > 586
        px, py = min(max(px, 16), W - 16), min(max(py, 16), 584)
        for _ in range(80):
            hit = [(qx, qy) for qx, qy in pos if (px - qx) ** 2 + (py - qy) ** 2 < (39 if (qx, qy) == (mx, my) else 25) ** 2]
            if not hit:
                break
            qx, qy = hit[0]
            ang = math.atan2(py - qy, px - qx) if (px, py) != (qx, qy) else 0.9 * len(pos)
            px, py = px + 9 * math.cos(ang), py + 9 * math.sin(ang)
        px, py = min(max(px, 16), W - 16), min(max(py, 16), 584)
        pos.append((px, py)); pins.append((n, o, i, px, py, off))
    for qx, qy in pos:
        boxes.append((qx - 13, qy - 13, qx + 13, qy + 13))
    lab = ''
    # 鳴鳳堂の名前
    w = _tw_(X['me']) * 1.1
    for bx, an, tx in ((mx - 29 - w, 'end', mx - 29), (mx + 29, 'start', mx + 29)):
        b = (bx, my - 10, bx + w, my + 9)
        if free(b):
            boxes.append(b); lab += f'<text class="mn" x="{tx:.1f}" y="{my+5:.1f}" text-anchor="{an}">{E(X["me"])}</text>'
            break
    # 場所の名前(件数の少ない分類だけ)
    if c in NAMED:
        for n, o, i, px, py, off in pins:
            nm = o['n'][nk] + (f'（{X["off"]}）' if off and nk == 'ja' else f' ({X["off"]})' if off else '')
            w = _tw_(nm)
            for bx, by, an, tx, ty in ((px + 17, py - 9, 'start', px + 17, py + 4.5), (px - 17 - w, py - 9, 'end', px - 17, py + 4.5),
                                       (px - w / 2, py + 15, 'middle', px, py + 28), (px - w / 2, py - 33, 'middle', px, py - 19)):
                b = (bx, by, bx + w, by + 18)
                if free(b):
                    boxes.append(b); lab += f'<text class="nm" x="{tx:.1f}" y="{ty:.1f}" text-anchor="{an}">{E(nm)}</text>'
                    break
    # 地域の名前(阿蘇の図だけ)。場所の名前と重なるときは出さない
    ar = ''
    if B.get('areas'):
        for a in AREAS:
            nm = a[X['ai']]
            if X.get('tw'):
                nm = _S2T.convert(nm)
            ax, ay = P((a[0], a[1])); w = _tw_(nm) * 1.25 + 4 * len(nm)
            b = (ax - w / 2, ay - 16, ax + w / 2, ay + 6)
            if free(b):
                boxes.append(b); ar += f'<text class="ar" x="{ax:.1f}" y="{ay:.1f}">{E(nm)}</text>'
    # 2026-12-15: 名前を書かない分類でも、図の外にある場所(熊本市動植物園・くじゅう自然動物園など)は丸の横に「この先」と書く
    if c not in NAMED:
        for n, o, i, px, py, off in pins:
            if not off:
                continue
            w = _tw_(X['off'])
            for bx, by, an, tx, ty in ((px + 17, py - 9, 'start', px + 17, py + 4.5), (px - 17 - w, py - 9, 'end', px - 17, py + 4.5),
                                       (px - w / 2, py - 33, 'middle', px, py - 19), (px - w / 2, py + 15, 'middle', px, py + 28)):
                b = (bx, by, bx + w, by + 18)
                if free(b):
                    boxes.append(b); lab += f'<text class="nm" x="{tx:.1f}" y="{ty:.1f}" text-anchor="{an}">{E(X["off"])}</text>'
                    break
    g += ar + lab
    for n, o, i, px, py, off in pins:
        g += f'<a class="pt" href="#{i}"><circle cx="{px:.1f}" cy="{py:.1f}" r="12"/><text x="{px:.1f}" y="{py+4.5:.1f}">{n}</text></a>'
    # 2026-12-10 施設長の指示: 鳴鳳堂の印は鳴鳳堂のロゴマークにする
    g += (f'<g class="me"><circle cx="{mx:.1f}" cy="{my:.1f}" r="25"/><clipPath id="nrlg-{c}{'y' if yoko else ''}"><circle cx="{mx:.1f}" cy="{my:.1f}" r="23"/></clipPath>'
          f'<image href="/images/hp/meihodo-logo-mark.webp" x="{mx-23:.1f}" y="{my-23:.1f}" width="46" height="46" clip-path="url(#nrlg-{c}{'y' if yoko else ''})"/></g>')
    bl = B['bar'] / (2 * B['R']) * 600
    g += f'<g class="sc"><path d="M14 585v-6M14 582h{bl:.1f}M{14+bl:.1f} 585v-6"/><text x="{14+bl/2:.1f}" y="575">{B["bar"]}{t["km"]}</text></g>'
    return f'<svg class="{"yk" if yoko else "sq" + ("" if c == "f" else " hy")}" viewBox="0 0 {W} 600" role="img" aria-label="{E(t["mapbtn"])}">{g}</svg>'


def render(lang):
    """(タイトル, 説明, 本文HTML) を返す"""
    E = html.escape
    t = T[lang]
    nk = 'ja' if lang in ('ja', 'zh-cn', 'zh-tw') else 'en'   # 名前: 中国語は日本語の表記(漢字)を主に、英語を添える。英語・韓国語は英語を主に、日本語を添える
    sk = 'en' if nk == 'ja' else 'ja'
    IT = items()
    chips = ''.join(f'<a href="#nr-{c}" data-c="{c}">{E(t["chip"][c])}</a>' for c, _ in CATS)
    body = f'<p class="nr-lead">{E(t["lead"])}</p><p class="nr-note">{E(t["note"])}</p><nav class="nr-chips" aria-label="{E(t["h"])}">{chips}</nav>'
    for c, en in CATS:
        L = [o for o in IT if o['c'] == c]
        num, groups, order = [], [], []
        for o in L:
            if o['s'] not in order:
                order.append(o['s'])
        if c in SUBORD:
            order.sort(key=SUBORD[c].index)
        k = 0
        for s in order:
            G = []
            # 2026-12-15: アクティビティは、種類ごとに車の時間の近い順(同じ時間は ROWS の並び)
            for o in sorted([x for x in L if x['s'] == s], key=lambda x: ROAD[x['n']['ja']][1] if c == 'a' else 0):
                k += 1
                G.append((k, o, f'nr-{c}{k}'))
            groups.append((s, G)); num += G
        sec = f'<section class="nr-sec" id="nr-{c}"><small>{en}</small><h2>{E(t["cat"][c])}</h2>'
        # 2026-12-12 施設長の指示: 分類のボタンを押すとその分類だけを出す。アクティビティ・食事・お店は、ゲストサービスと同じ種類ごとのボタンで絞れるようにする。
        subs = [s for s, _ in groups if s]
        if subs:
            short = lambda x: re.split(r'[(（]', x)[0]
            sec += (f'<div class="nr-sub" role="group"><button type="button" class="on" data-s="">{E(ALL_T[lang])}</button>'
                    + ''.join(f'<button type="button" data-s="{s}">{E(short(t["sub"][s]))}</button>' for s in subs) + '</div>')
        sec += f'<div class="nr-map">{svg_map(num, t, c, lang)}{svg_map(num, t, c, lang, yoko=True) if c != "f" else ""}<p>{E(t["mapn"])}</p><p class="nr-cr">{E(MAPX[lang]["credit"])}</p></div>'
        for s, G in groups:
            sec += f'<div class="nr-g" data-s="{s}">'
            if s:
                sec += f'<h3>{E(t["sub"][s])}</h3>'
            sec += '<ul class="nr-l">'
            for n, o, i in G:
                q = urllib.parse.quote(o['n']['ja'] + ' ' + o['a']['ja'].split('(')[0])
                kd, rm = ROAD[o['n']['ja']]
                ks = f'{kd:.1f}' if round(kd, 1) < 10 else f'{kd:.0f}'
                mm = '<span class="nr-mn">' + E(t['dist'].format(k=ks)) + '<br>' + E(t['min'].format(m=rm)) + '</span>'
                gz, gx, gy = GPOS[o['n']['ja']]
                gsrc = f'https://maps.google.com/maps?saddr={MEI[0]},{MEI[1]}&amp;daddr={o["ll"][0]},{o["ll"][1]}+to:{o["ll"][0]},{o["ll"][1]}&amp;dirflg=d&amp;hl={GM_HL[lang]}&amp;z={gz}&amp;output=embed'
                # 2026-12-12 施設長の指示: 地図の白い住所の札は見せない。Googleマップの枠の中は消せないので、札の位置に「鳴鳳堂から 約◯km・車で約◯分」を重ねる。地図は少し縮めて(0.75倍)道が広く入るようにする。
                glab = f'<span class="nr-go"><b>{E(ROUTE_F[lang])}</b><span>{E(t["dist"].format(k=ks))}<i>/</i>{E(t["min"].format(m=rm))}</span></span>'
                gbox = lambda cls: f'<div class="nr-gw {cls}"><div class="nr-gs"><iframe data-src="{gsrc}" tabindex="-1" title="{E(ROUTE_A[lang])}" referrerpolicy="no-referrer-when-downgrade"></iframe><img class="nr-me" src="/images/hp/meihodo-logo-mark.webp" alt="" width="46" height="46" loading="lazy" style="left:{gx}px;top:{gy}px">{glab}</div></div>'
                gmap = gbox('nr-gm') + f'<details class="nr-rt"><summary>{E(ROUTE_T[lang])}</summary>{gbox("nr-gd")}</details>'
                jn = f'<span class="nr-jn" lang="{sk}">{E(o["n"][sk])}</span>' if lang != 'ja' and o['n']['ja'] != o['n']['en'] else ''
                cl = f'<span class="nr-cl">{E(CLOSED_T[lang])}</span>' if o['n']['ja'] in CLOSED else ''
                site = f'<a href="https://{E(o["u"])}" rel="noopener">{E(t["site"])}<i></i></a>' if o['u'] else ''
                sec += (f'<li id="{i}">{gmap}<div class="nr-hd"><b><i>{n}</i>{E(o["n"][nk])}</b>{mm}</div>{jn}<span class="nr-ar">{E(o["a"][lang])}</span>'
                        f'{cl}<p>{E(o["d"][lang])}</p><div class="nr-ln"><a href="https://www.google.com/maps/search/?api=1&amp;query={q}" rel="noopener">{E(t["map"])}<i></i></a>{site}</div></li>')
            sec += '</ul></div>'
        body += sec + '</section>'
    body += f'<p class="nr-note nr-end">{E(t["asof"])}<br>{E(t["fix"])}</p>'
    body += '''<script>{const W=document.querySelector('.wrap.nr')||document.body,S=[...document.querySelectorAll('.nr-sec')],C=[...document.querySelectorAll('.nr-chips a')];
const show=(c,jump)=>{if(!S.some(x=>x.id==='nr-'+c))c='s';S.forEach(x=>x.classList.toggle('on',x.id==='nr-'+c));C.forEach(a=>{const o=a.dataset.c===c;a.classList.toggle('on',o);if(o)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')});
if(jump){const el=jump===1?document.querySelector('.nr-chips'):jump;if(el)el.scrollIntoView({block:'start'})}};
const fromHash=(first)=>{const h=location.hash.slice(1),m=/^nr-([a-z])(\\d*)$/.exec(h);const it=m&&m[2]?document.getElementById(h):null;show(m?m[1]:'s',it||(first&&!m?0:1))};
W.classList.add('nr-js');fromHash(true);addEventListener('hashchange',()=>fromHash(false));
C.forEach(a=>a.addEventListener('click',e=>{e.preventDefault();history.replaceState(null,'','#nr-'+a.dataset.c);show(a.dataset.c,1)}));
document.querySelectorAll('.nr-sub').forEach(n=>n.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;n.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));n.parentNode.querySelectorAll('.nr-g').forEach(g=>{g.hidden=!!b.dataset.s&&g.dataset.s!==b.dataset.s})}));}</script><script>{const mq=matchMedia('(min-width:1025px)');let io=null;
const pc=()=>{if(!mq.matches||io)return;io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){const f=e.target.querySelector('iframe');if(!f.src)f.src=f.dataset.src;io.unobserve(e.target)}})},{rootMargin:'600px 0px'});document.querySelectorAll('.nr-gm').forEach(f=>io.observe(f))};
pc();mq.addEventListener('change',pc);
const fit=d=>{const w=d.querySelector('.nr-gd'),g=w.querySelector('.nr-gs'),k=w.clientWidth/560;if(k>0){g.style.transform='scale('+k+')';w.style.height=Math.round(400*k)+'px'}};
document.querySelectorAll('.nr-rt').forEach(d=>d.addEventListener('toggle',()=>{const f=d.querySelector('iframe');if(d.open){fit(d);if(!f.src)f.src=f.dataset.src}}));
addEventListener('resize',()=>document.querySelectorAll('.nr-rt[open]').forEach(fit));}</script>'''
    return t, body
