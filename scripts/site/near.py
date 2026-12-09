# -*- coding: utf-8 -*-
"""周辺情報(around) ページのデータと描画。
出どころ: お客様ページ(ゲストサービス)の「周辺のお店・観光案内」「阿蘇のアクティビティ」(2026-12-08 施設長の指示で公式HPにも載せる)。
営業時間・料金は変わるので載せない(地図と公式サイトへのリンクにする)。誇張した言い方はHPの決まりに合わせて直してある。
行の形: 分類|小分類|名前ja|名前en|場所ja|場所en|説明ja|説明en|車の分|緯度|経度|公式サイト(https://を除く)
"""
import html, math, urllib.parse

MEI = (32.9235488, 131.0129356)

# 2026-12-09: 観光10件と「少し足をのばして」5件の車の時間は、Claude が道のりから見積もった目安(5分単位)。ゲストサービス由来ではない。
# 2026-12-09: 西湯浦園地展望所を施設長の指示で追加。車の時間は Claude の見積もり、公式サイトは見つからないので空欄。
# 2026-12-09: 「レストラン 藤屋」は公式サイトに長期休業とあるため一覧から外した(再開したら戻す)。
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
a|f|ASO MILK FACTORY|ASO MILK FACTORY|阿蘇市 小里|Ozato, Aso City|チーズ工房・いちご狩り・バラ園がある牧場の施設です。|A dairy-farm facility with a cheese workshop, strawberry picking and a rose garden.|16|32.9761|131.0511|asomilkfactory.com/
e|n|馬方そば屋|Umakata Sobaya|阿蘇市 永草(鳴鳳堂のすぐ近く)|Nagakusa, very close to Meihodo|石臼挽きの十割そば。山芋とろろそばや高菜を使ったそばのほか、そばとご飯物のセットもあります。|Stone-ground 100% buckwheat soba, including yam and takana soba, and set meals with rice.|4|32.9304|131.0208|
e|n|文吾うどん|Bungo Udon|阿蘇市 西町|Nishimachi, Aso City|甘めの出汁ともちもちの麺。大きな海老天がのる一杯があります。|Sweet broth and chewy noodles, with a bowl topped by a large shrimp tempura.|15|32.9371|131.0968|www.instagram.com/bungo_udon/
e|n|しんちゃんうどん|Shinchan Udon|阿蘇市 一の宮町|Ichinomiya, Aso City|古民家の雰囲気が残るうどん店。うどん定食や豆乳キムチうどんがあります。|An udon shop in an old house, with udon set meals and soy-milk kimchi udon.|20|32.9659|131.1148|
e|n|産庵(うぶあん)|Ubuan|阿蘇市 一の宮町坂梨|Sakanashi, Ichinomiya|古民家のそば店。くるみ出汁との食べ比べができ、自家製漬物も味わえます。|Soba in an old farmhouse. Compare regular and walnut dipping broth, with homemade pickles.|22|32.9393|131.1471|
e|n|久木野庵|Kugino-an|南阿蘇村|Minamiaso Village|地元・久木野の在来種のそば粉で打つ手打ちそばの店です。|Handmade soba from the native buckwheat of Kugino.|25|32.8236|131.0289|www.kuginoan.com/
e|w|あそ路|Asoji|阿蘇市 的石(JR市ノ川駅前)|By JR Ichinokawa Station|たかなめしで知られる、阿蘇の郷土料理の食堂です。|A diner for Aso local cuisine, known for takana-meshi (rice with pickled mustard greens).|4|32.9281|131.0081|asoji.com/
e|w|創作料理 いちの川|Ichinokawa|阿蘇市 永草(鳴鳳堂のすぐ近く)|Nagakusa, next to Meihodo|季節の懐石料理の店です。|A restaurant serving seasonal kaiseki.|5|32.9275|131.0125|www.aso-ichinokawa.com/
e|w|日本料理 さか本|Japanese Cuisine Sakamoto|阿蘇市 永草(鳴鳳堂のすぐ近く)|Nagakusa, very close to Meihodo|郷土料理や馬肉料理の膳がある日本料理店です。|A Japanese restaurant with set meals of local dishes and horse-meat cuisine.|5|32.9347|131.0329|nihonryorisakamoto.com/ja/
e|w|阿蘇料理 ひめ路|Himeji (Aso cuisine)|阿蘇市 乙姫|Otohime, Aso City|高菜飯やだご汁など、阿蘇の郷土料理の店です。|Aso local cuisine such as takana-meshi and dago-jiru soup.|6|32.9345|131.0415|aso-himeji.jimdofree.com/
e|w|梅くら|Umekura|阿蘇市|Aso City|和食のお店です。|A Japanese restaurant.|14|32.9426|131.0799|
e|w|めしのやまいち|Meshino Yamaichi|阿蘇市 内牧温泉|Uchinomaki Onsen|漬物店直営の食堂。あか牛ステーキ丼や高菜めし、だご汁などの郷土料理が味わえます。|Run by a pickle shop: aka-ushi steak bowl, takana rice, dago-jiru and other local dishes.|15|32.9751|131.0395|
e|w|いまきん食堂|Imakin Shokudo|阿蘇市 内牧温泉|Uchinomaki Onsen|「あか牛丼」で知られる食堂です。行列ができることもあります。|A diner known for its aka-ushi beef bowl. There may be a queue.|16|32.9750|131.0393|
e|w|和み食堂|Nagomi Shokudo|阿蘇市 一の宮町宮地|Miyaji, Ichinomiya|定食や熊本の料理を味わえる食堂です。|A diner serving set meals and Kumamoto dishes.|16|32.9381|131.1112|nagomisyokudou.foodre.jp/
e|w|古民家レストラン 阿蘇はなびし|Aso Hanabishi|阿蘇市 一の宮(阿蘇神社近く)|Ichinomiya, near Aso Shrine|古民家で味わう和食。あか牛を重箱でいただけます。|Japanese cuisine in an old house, including aka-ushi beef served in a lacquered box.|21|32.9493|131.1169|
e|w|高森田楽の里|Takamori Dengaku-no-Sato|高森町|Takamori Town|囲炉裏で焼く田楽と、地鶏の炭火焼きのお店です。|Dengaku grilled at an irori hearth, and charcoal-grilled local chicken.|35|32.8363|131.1361|www.dengakunosato.com/
e|w|高森田楽保存会|Takamori Dengaku Hozonkai|高森町|Takamori Town|田楽などの郷土料理の店です。|A restaurant for local cuisine such as dengaku.|39|32.8564|131.1579|dengaku-hozonkai.com/
e|g|田子山|Tagoyama|阿蘇市 外輪山(内牧から車で約5分)|Outer rim, 5 min from Uchinomaki|外輪山の眺めの良い場所にある焼肉店。あか牛の焼肉ランチがあります。|Yakiniku with a view from the outer rim, with aka-ushi beef lunch sets.|14|32.9669|131.0312|www.instagram.com/tangoyama_restaurant/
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
"""

# 分類の見出しと小分類
CATS = [('s', 'SIGHTSEEING'), ('a', 'ACTIVITIES'), ('e', 'DINING'), ('o', 'HOT SPRINGS'), ('p', 'SHOPS'), ('f', 'FURTHER AFIELD')]
T = {
 'ja': dict(h='周辺情報', small='AROUND MEIHODO', foot='周辺情報',
            lead='鳴鳳堂の周りの観光、アクティビティ、食事、温泉、お店をご案内します。', asof='2026年12月時点の情報です。', fix='掲載内容の修正や取り下げのご希望は、鳴鳳堂までご連絡ください。', note='「約○km」は鳴鳳堂からの直線距離、「車で約○分」は鳴鳳堂からの目安です。営業日・営業時間・料金は、お出かけ前に各施設へご確認ください。',
            cat=dict(s='観光', a='アクティビティ', e='食事', o='周辺の日帰り温泉', p='お店', f='少し足をのばして'),
            chip=dict(s='観光', a='アクティビティ', e='食事', o='温泉', p='お店', f='少し遠くへ'),
            sub=dict(h='乗馬', k='空の体験(熱気球・パラグライダー)', c='サイクリング', i='いちご狩り・果物狩り(いちごは冬〜春)', f='牧場・動物', n='そば・うどん', w='和食・郷土料理', g='あか牛・焼肉', r='ラーメン', m='スーパー・日用品', v='お土産', d='ドラッグストア'),
            onsen='鳴鳳堂のお風呂は、阿蘇の水を沸かしたお湯です（温泉ではありません）。温泉は周辺の施設をご利用ください。',
            dist='約{k}km', min='車で約{m}分', map='地図を開く', site='公式サイト', mapbtn='位置を図で見る', mapn='「鳴」が鳴鳳堂です。番号は下の一覧と同じです。上が北です。', km='km', desc='阿蘇市周辺の観光、アクティビティ、食事、日帰り温泉、お店を、鳴鳳堂からの車の時間とあわせてご案内します。'),
 'en': dict(h='Around Meihodo', small='AROUND MEIHODO', foot='Around Meihodo',
            lead='Sightseeing, activities, places to eat, hot springs and shops around Meihodo.', asof='Information as of December 2026.', fix='To request a correction or removal of a listing, please contact Meihodo.', note='Distances are straight-line from Meihodo; driving times are approximate. Please check opening days, hours and prices with each place before you go.',
            cat=dict(s='Sightseeing', a='Activities', e='Dining', o='Day-use hot springs nearby', p='Shops', f='Further afield'),
            chip=dict(s='Sightseeing', a='Activities', e='Dining', o='Hot springs', p='Shops', f='Further afield'),
            sub=dict(h='Horse riding', k='In the sky (hot-air balloon, paragliding)', c='Cycling', i='Strawberry & fruit picking (strawberries: winter to spring)', f='Farms & animals', n='Soba & udon', w='Japanese & local cuisine', g='Aka-ushi beef & yakiniku', r='Ramen', m='Supermarkets & daily goods', v='Souvenirs', d='Drugstores'),
            onsen='The baths at Meihodo use heated Aso water (they are not hot springs). For a hot spring, please visit one of the places nearby.',
            dist='About {k} km', min='About {m} min by car', map='Open map', site='Official website', mapbtn='See positions on a diagram', mapn='鳴 marks Meihodo. Numbers match the list below. North is up.', km='km', desc='Sightseeing, activities, dining, day-use hot springs and shops around Aso City, with driving times from Meihodo.'),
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
.nr-map svg{display:block;width:100%;max-width:560px;height:auto;margin:18px auto 0;background:radial-gradient(circle at 50% 50%,rgba(194,161,101,.07),rgba(194,161,101,0) 70%);border:1px solid rgba(194,161,101,.2)}
.nr-map p{font-size:11.5px;color:#a99f8c;margin:10px 0 0;line-height:1.9}
.nr-map .rg{fill:none;stroke:rgba(194,161,101,.28);stroke-width:1;stroke-dasharray:3 5}
.nr-map .rl{fill:#8f8672;font-size:11px;font-family:"Cormorant Garamond",serif;letter-spacing:.1em}
.nr-map .pt circle{fill:#0b0e17;stroke:#c2a165;stroke-width:1.2}
.nr-map .pt text{fill:#ece4d3;font-size:13.5px;text-anchor:middle;font-family:"Cormorant Garamond",serif}
.nr-map .pt:hover circle{fill:#c2a165}.nr-map .pt:hover text{fill:#0b0e17}
.nr-map .me circle{fill:#c2a165;stroke:none}.nr-map .me text{fill:#0b0e17;font-size:13px;text-anchor:middle}
.nr-sec h3{margin:36px 0 0;text-align:left;font-weight:400;font-size:14px;letter-spacing:.26em;color:#c2a165;padding-bottom:10px;border-bottom:1px solid rgba(194,161,101,.4)}
.nr-l{list-style:none;margin:0;padding:0;text-align:left}
.nr-l li{padding:18px 2px;border-bottom:1px solid rgba(194,161,101,.16);scroll-margin-top:16px}
.nr-l li:target{background:rgba(194,161,101,.07)}
.nr-hd{display:flex;justify-content:space-between;align-items:baseline;gap:12px}
.nr-hd b{font-weight:500;font-size:16.5px;letter-spacing:.06em;line-height:1.6}
.nr-hd b i{display:inline-block;min-width:1.5em;margin-right:8px;font:500 14px/1 "Cormorant Garamond",serif;color:#c2a165;font-style:normal}
.nr-mn{flex:none;text-align:right;line-height:1.6;font-size:11.5px;color:#c2a165;letter-spacing:.06em;white-space:nowrap}
.nr-ar{display:block;font-size:12px;color:#a99f8c;margin-top:2px}
.nr-jn{display:block;font-size:12px;color:#a99f8c;margin-top:2px}
.nr-l p{margin:8px 0 0;font-size:13.5px;color:#d9d0be;line-height:1.95}
.nr-ln{display:flex;flex-wrap:wrap;gap:6px 26px;margin-top:10px}
.nr-ln a{display:inline-flex;align-items:center;gap:10px;min-height:32px;font-size:12px;letter-spacing:.18em;color:#c2a165;text-decoration:none}
.nr-ln a i{display:block;width:22px;height:1px;background:#c2a165;transition:width .5s}.nr-ln a:hover i{width:38px}
@media (min-width:700px){.nr-chips{grid-template-columns:repeat(6,1fr)}}
</style>"""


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


def km_xy(ll):
    dy = (ll[0] - MEI[0]) * 110.57
    dx = (ll[1] - MEI[1]) * 111.32 * math.cos(math.radians(MEI[0]))
    return dx, dy


def svg_map(L, t):
    """鳴鳳堂を中心にした位置の図。L = [(番号, item, id)]"""
    pts = [(n, km_xy(o['ll']), i) for n, o, i in L]
    R = max(max(abs(x), abs(y)) for _, (x, y), _ in pts) * 1.12 + 0.6
    S = 280 / R
    rings = [r for r in (2, 5, 10, 20, 40, 80) if R * 0.22 <= r <= R * 1.02][-3:]
    g = ''.join(f'<circle class="rg" cx="300" cy="300" r="{r*S:.1f}"/><text class="rl" x="{300+r*S*0.7071+4:.1f}" y="{300-r*S*0.7071-4:.1f}">{r}{t["km"]}</text>' for r in rings)
    # 重なった番号を少しずらす
    pos = []
    for n, (x, y), i in pts:
        px, py = 300 + x * S, 300 - y * S
        for _ in range(80):
            hit = [(qx, qy) for qx, qy in pos if (px - qx) ** 2 + (py - qy) ** 2 < 26 ** 2]
            if not hit:
                break
            qx, qy = hit[0]
            ang = math.atan2(py - qy, px - qx) if (px, py) != (qx, qy) else 0.9 * len(pos)
            px, py = px + 9 * math.cos(ang), py + 9 * math.sin(ang)
        px, py = min(max(px, 16), 584), min(max(py, 16), 584)
        pos.append((px, py))
        g += f'<a class="pt" href="#{i}"><circle cx="{px:.1f}" cy="{py:.1f}" r="12.5"/><text x="{px:.1f}" y="{py+4.5:.1f}">{n}</text></a>'
    g += '<g class="me"><circle cx="300" cy="300" r="12"/><text x="300" y="304.5">鳴</text></g>'
    return f'<svg viewBox="0 0 600 600" role="img" aria-label="{html.escape(t["mapbtn"])}">{g}</svg>'


def render(lang):
    """(タイトル, 説明, 本文HTML) を返す"""
    E = html.escape
    t = T[lang]
    nk = 'ja' if lang in ('ja', 'zh-cn', 'zh-tw') else 'en'   # 名前: 中国語は日本語の表記(漢字)を主に、英語を添える。英語・韓国語は英語を主に、日本語を添える
    sk = 'en' if nk == 'ja' else 'ja'
    IT = items()
    chips = ''.join(f'<a href="#nr-{c}">{E(t["chip"][c])}</a>' for c, _ in CATS)
    body = f'<p class="nr-lead">{E(t["lead"])}</p><p class="nr-note">{E(t["note"])}</p><nav class="nr-chips" aria-label="{E(t["h"])}">{chips}</nav>'
    for c, en in CATS:
        L = [o for o in IT if o['c'] == c]
        num, groups, order = [], [], []
        for o in L:
            if o['s'] not in order:
                order.append(o['s'])
        k = 0
        for s in order:
            G = []
            for o in [x for x in L if x['s'] == s]:
                k += 1
                G.append((k, o, f'nr-{c}{k}'))
            groups.append((s, G)); num += G
        sec = f'<section class="nr-sec" id="nr-{c}"><small>{en}</small><h2>{E(t["cat"][c])}</h2>'
        if c == 'o':
            sec += f'<p class="nr-on">{E(t["onsen"])}</p>'
        sec += f'<details class="nr-map"><summary>{E(t["mapbtn"])}</summary>{svg_map(num, t)}<p>{E(t["mapn"])}</p></details>'
        for s, G in groups:
            if s:
                sec += f'<h3>{E(t["sub"][s])}</h3>'
            sec += '<ul class="nr-l">'
            for n, o, i in G:
                q = urllib.parse.quote(o['n']['ja'] + ' ' + o['a']['ja'].split('(')[0])
                dx, dy = km_xy(o['ll']); kd = math.hypot(dx, dy)
                ks = f'{kd:.1f}' if round(kd, 1) < 10 else f'{kd:.0f}'
                mm = '<span class="nr-mn">' + E(t['dist'].format(k=ks)) + (('<br>' + E(t['min'].format(m=o['m']))) if o['m'] else '') + '</span>'
                jn = f'<span class="nr-jn" lang="{sk}">{E(o["n"][sk])}</span>' if lang != 'ja' and o['n']['ja'] != o['n']['en'] else ''
                site = f'<a href="https://{E(o["u"])}" rel="noopener">{E(t["site"])}<i></i></a>' if o['u'] else ''
                sec += (f'<li id="{i}"><div class="nr-hd"><b><i>{n}</i>{E(o["n"][nk])}</b>{mm}</div>{jn}<span class="nr-ar">{E(o["a"][lang])}</span>'
                        f'<p>{E(o["d"][lang])}</p><div class="nr-ln"><a href="https://www.google.com/maps/search/?api=1&amp;query={q}" rel="noopener">{E(t["map"])}<i></i></a>{site}</div></li>')
            sec += '</ul>'
        body += sec + '</section>'
    body += f'<p class="nr-note nr-end">{E(t["asof"])}<br>{E(t["fix"])}</p>'
    return t, body
