function ACT_CLIENT_() {
  var ME = [32.9235488, 131.0129356];
  var IMG = "https://www.meihodo.com/images/guest/act-band.webp";
  var CAT = [
    { k: "h", ic: "\u{1F40E}" }, { k: "s", ic: "\u{1F388}" }, { k: "i", ic: "\u{1F353}" }, { k: "c", ic: "\u{1F6B2}" }, { k: "f", ic: "\u{1F404}" }
  ];
  var SP = [
    { c: "h", ll: [32.9301646, 131.0233998], m: 4, km: 1.7, q: "阿蘇うま牧場 阿蘇市永草1290-1" },
    { c: "h", ll: [32.9286336, 131.0419375], m: 8, km: 4.3, q: "阿蘇ハイランド乗馬クラブ 阿蘇市乙姫2167-3" },
    { c: "h", ll: [33.0142832, 131.0601051], m: 28, km: 18.3, q: "夢大地グリーンバレー 阿蘇市湯浦1674-18" },
    { c: "h", ll: [32.9914894, 131.1460047], m: 30, km: 21.4, q: "エル・パティオ牧場 阿蘇市一の宮町三野2305-1" },
    { c: "s", ll: [32.9698463, 131.0485808], m: 14, km: 9.9, q: "阿蘇ネイチャーランド 阿蘇市内牧1092-1" },
    { c: "i", ll: [32.8365129, 131.0591611], m: 23, km: 17.9, q: "心いちご園 南阿蘇村中松" },
    { c: "i", ll: [32.8363966, 131.0692881], m: 24, km: 19.1, q: "南阿蘇ふれあい農園 南阿蘇村一関" },
    { c: "i", ll: [32.816981, 131.101582], m: 30, km: 23.3, q: "南阿蘇岩下さんちのいちご園" },
    { c: "c", ll: [32.9369809, 131.0807656], m: 12, km: 7.5, q: "道の駅阿蘇 阿蘇市黒川1440-1" },
    { c: "f", ll: [32.9326097, 131.0669273], m: 9, km: 6.0, q: "阿蘇カドリー・ドミニオン 阿蘇市黒川2163" },
    { c: "f", ll: [32.9760748, 131.051105], m: 16, km: 10.2, q: "ASO MILK FACTORY 阿蘇市小里781" }
  ];
  var TX = {
    ja: {
      band: "阿蘇のアクティビティ", bandS: "乗馬・熱気球・いちご狩りなど", back: "戻る", pick: "ご覧になりたい項目をお選びください。",
      note: "所要時間はお車での目安です。料金・営業日・予約の要否は各施設の公式情報をご確認ください。ご不明な点はスタッフへお尋ねください。",
      mapT: "鳴鳳堂からの位置", mapN: "「鳴」が鳴鳳堂です。番号を押すと、その場所のご案内に移ります。地図は2本の指で動かせます。",
      route: "鳴鳳堂からの道のりを見る", map: "地図", nav: "ルート", min: "分", me: "鳴",
      cats: { h: ["乗馬", "草原のホーストレッキング・引き馬"], s: ["空の体験", "熱気球・パラグライダー"], i: ["いちご狩り", "南阿蘇の農園(冬〜春)"], c: ["サイクリング", "電動マウンテンバイクのツアー"], f: ["牧場・動物", "ミルク工房・動物とのふれあい"] },
      lead: { h: "阿蘇の草原や林の中を馬に乗って歩きます。身長・体重の制限がある施設があります。", s: "熱気球は早朝、天候がよい日のみの実施です。前日までの予約が必要です。", i: "いちご狩りは冬から春(おおむね12月〜5月)です。いちごがなくなり次第終了する日があります。", c: "ガイドと一緒に電動アシスト付きのマウンテンバイクで走るツアーです。", f: "動物とふれあえる施設や、牧場の乳製品の工房です。" },
      sp: [
        ["阿蘇うま牧場", "阿蘇市 永草", "鳴鳳堂からいちばん近い乗馬の牧場です。"],
        ["阿蘇ハイランド乗馬クラブ", "阿蘇市 乙姫", "ガイドが馬を引くコースから遠乗りまであります。夜に星空の下を進むコースもあります。"],
        ["夢★大地 グリーンバレー", "阿蘇市 湯浦(北外輪山)", "大観峰に近い外輪山の上の乗馬クラブです。草原の中を馬で進む外乗りができます。"],
        ["エル・パティオ牧場", "阿蘇市 一の宮町(やまなみハイウェイ沿い)", "阿蘇五岳とくじゅう連山を望む草原で、引き馬からホーストレッキングまで8つのコースがあります。"],
        ["阿蘇ネイチャーランド", "阿蘇市 内牧", "熱気球(早朝)とパラグライダーの体験ができます。どちらもインストラクターが付きます。"],
        ["心いちご園", "南阿蘇村 中松", "土耕栽培のいちごを摘み取れる農園です。"],
        ["南阿蘇ふれあい農園", "南阿蘇村 一関", "時間無制限の食べ放題があるいちご狩りの農園です。予約不要(先着順)です。"],
        ["南阿蘇 岩下さんちのいちご園", "南阿蘇村 両併", "南阿蘇のいちご狩りの農園です。"],
        ["あそBe隊 E-MTBツアー", "集合: 道の駅阿蘇(阿蘇市 黒川)", "阿蘇の自然を知るガイドと、電動アシスト付きのマウンテンバイクで走ります。"],
        ["阿蘇カドリー・ドミニオン", "阿蘇市 黒川", "クマや犬・猫、カピバラなどの動物とふれあえる施設です。園内でヘリコプターの遊覧もあります。"],
        ["ASO MILK FACTORY", "阿蘇市 小里", "チーズ工房・ジェラート・いちご園・バラ園がある牧場の施設です。"]
      ]
    },
    en: {
      band: "Aso activities", bandS: "Horse riding, hot-air balloon, strawberry picking", back: "Back", pick: "Please choose a category.",
      note: "Times are approximate by car. Please check each venue's official information for prices, opening days and booking. Ask our staff if you have any questions.",
      mapT: "Location from Meihodo", mapN: "“M” is Meihodo. Tap a number to jump to that place. Move the map with two fingers.",
      route: "See the route from Meihodo", map: "Map", nav: "Directions", min: "min", me: "M",
      cats: { h: ["Horse riding", "Trekking on the grasslands, pony rides"], s: ["In the sky", "Hot-air balloon, paragliding"], i: ["Strawberry picking", "Farms in Minamiaso (winter–spring)"], c: ["Cycling", "E-mountain bike tours"], f: ["Farms & animals", "Dairy workshop, meeting animals"] },
      lead: { h: "Ride a horse across Aso's grasslands and woods. Some venues have height and weight limits.", s: "The balloon flies early in the morning on fine days only. Book by the day before.", i: "Strawberry season runs from winter to spring (about December to May). Some days end early when the berries run out.", c: "A guided tour on electric-assist mountain bikes.", f: "Places to meet animals, and a dairy workshop." },
      sp: [
        ["Aso Uma Bokujo (horse ranch)", "Nagakusa, Aso City", "The horse-riding ranch closest to Meihodo."],
        ["Aso Highland Riding Club", "Otohime, Aso City", "Courses from guided pony rides to longer rides, including a night course under the stars."],
        ["Green Valley", "Yunoura, Aso City (northern rim)", "A riding club on the outer rim near Daikanbo. Ride out across the grasslands."],
        ["El Patio Ranch", "Ichinomiya, Aso City (Yamanami Highway)", "Eight courses, from pony rides to horse trekking, on grasslands facing the Aso and Kuju mountains."],
        ["Aso Nature Land", "Uchinomaki, Aso City", "Hot-air balloon rides (early morning) and paragliding, with an instructor."],
        ["Kokoro Strawberry Farm", "Nakamatsu, Minamiaso", "Pick strawberries grown in the soil."],
        ["Minamiaso Fureai Farm", "Ichinoseki, Minamiaso", "Strawberry picking with an all-you-can-eat course. No booking needed (first come, first served)."],
        ["Iwashita Strawberry Farm", "Ryohei, Minamiaso", "A strawberry-picking farm in Minamiaso."],
        ["Aso Be-tai E-MTB tour", "Meet at Michi-no-Eki Aso (Kurokawa)", "Ride electric-assist mountain bikes with a local guide."],
        ["Aso Cuddly Dominion", "Kurokawa, Aso City", "Meet bears, dogs, cats, capybaras and more. Helicopter rides inside the park."],
        ["ASO MILK FACTORY", "Ozato, Aso City", "Cheese workshop, gelato, strawberry farm and rose garden."]
      ]
    },
    zh: {
      band: "阿苏的户外活动", bandS: "骑马・热气球・草莓采摘等", back: "返回", pick: "请选择一个类别。",
      note: "所需时间为驾车的大致时间。费用、营业日及是否需要预约，请查看各设施的官方信息。如有疑问，请询问工作人员。",
      mapT: "与鸣凤堂的位置关系", mapN: "「鸣」是鸣凤堂。点击数字可跳到该地点的介绍。可用两根手指移动地图。",
      route: "查看从鸣凤堂出发的路线", map: "地图", nav: "路线", min: "分钟", me: "鸣",
      cats: { h: ["骑马", "草原骑马・牵马体验"], s: ["空中体验", "热气球・滑翔伞"], i: ["草莓采摘", "南阿苏的农园(冬季至春季)"], c: ["骑行", "电动山地车导览"], f: ["牧场・动物", "乳制品工坊・与动物互动"] },
      lead: { h: "骑马穿行于阿苏的草原和树林。部分设施有身高和体重限制。", s: "热气球仅在天气良好的清晨进行，需提前一天预约。", i: "草莓采摘季节为冬季至春季(约12月至5月)。草莓采完后当天可能提前结束。", c: "与导游一起骑电动助力山地车的导览活动。", f: "可以与动物互动的设施，以及牧场的乳制品工坊。" },
      sp: [
        ["阿苏马牧场", "阿苏市 永草", "距离鸣凤堂最近的骑马牧场。"],
        ["阿苏高地骑马俱乐部", "阿苏市 乙姬", "有牵马路线到远程骑行，还有在星空下骑行的夜间路线。"],
        ["梦★大地 Green Valley", "阿苏市 汤浦(北外轮山)", "位于大观峰附近外轮山上的骑马俱乐部，可在草原中骑马前行。"],
        ["El Patio 牧场", "阿苏市 一之宫町(山并高速公路沿线)", "在可远眺阿苏五岳和九重连山的草原上，有从牵马到骑马徒步共8条路线。"],
        ["阿苏 Nature Land", "阿苏市 内牧", "可体验热气球(清晨)和滑翔伞，均有教练陪同。"],
        ["心草莓园", "南阿苏村 中松", "可采摘土壤栽培草莓的农园。"],
        ["南阿苏 Fureai 农园", "南阿苏村 一关", "有不限时吃到饱的草莓采摘农园，无需预约(先到先得)。"],
        ["南阿苏 岩下家草莓园", "南阿苏村 两併", "南阿苏的草莓采摘农园。"],
        ["Aso Be 队 电动山地车之旅", "集合:道之站阿苏(阿苏市 黑川)", "与熟悉阿苏自然的导游一起骑电动助力山地车。"],
        ["阿苏卡德利动物乐园", "阿苏市 黑川", "可与熊、猫狗、水豚等动物互动。园内还有直升机观光。"],
        ["ASO MILK FACTORY", "阿苏市 小里", "设有奶酪工坊、意式冰淇淋、草莓园和玫瑰园的牧场设施。"]
      ]
    },
    "zh-TW": {
      band: "阿蘇的戶外活動", bandS: "騎馬・熱氣球・草莓採摘等", back: "返回", pick: "請選擇一個類別。",
      note: "所需時間為開車的大約時間。費用、營業日及是否需要預約，請查看各設施的官方資訊。如有疑問，請詢問工作人員。",
      mapT: "與鳴鳳堂的位置關係", mapN: "「鳴」是鳴鳳堂。點擊數字可跳到該地點的介紹。可用兩根手指移動地圖。",
      route: "查看從鳴鳳堂出發的路線", map: "地圖", nav: "路線", min: "分鐘", me: "鳴",
      cats: { h: ["騎馬", "草原騎馬・牽馬體驗"], s: ["空中體驗", "熱氣球・飛行傘"], i: ["草莓採摘", "南阿蘇的農園(冬季至春季)"], c: ["騎行", "電動登山車導覽"], f: ["牧場・動物", "乳製品工坊・與動物互動"] },
      lead: { h: "騎馬穿行於阿蘇的草原和樹林。部分設施有身高和體重限制。", s: "熱氣球僅在天氣良好的清晨進行，需提前一天預約。", i: "草莓採摘季節為冬季至春季(約12月至5月)。草莓採完後當天可能提前結束。", c: "與導遊一起騎電動輔助登山車的導覽活動。", f: "可以與動物互動的設施，以及牧場的乳製品工坊。" },
      sp: [
        ["阿蘇馬牧場", "阿蘇市 永草", "距離鳴鳳堂最近的騎馬牧場。"],
        ["阿蘇高地騎馬俱樂部", "阿蘇市 乙姬", "有牽馬路線到遠程騎行，還有在星空下騎行的夜間路線。"],
        ["夢★大地 Green Valley", "阿蘇市 湯浦(北外輪山)", "位於大觀峰附近外輪山上的騎馬俱樂部，可在草原中騎馬前行。"],
        ["El Patio 牧場", "阿蘇市 一之宮町(山並公路沿線)", "在可遠眺阿蘇五岳和九重連山的草原上，有從牽馬到騎馬健行共8條路線。"],
        ["阿蘇 Nature Land", "阿蘇市 內牧", "可體驗熱氣球(清晨)和飛行傘，均有教練陪同。"],
        ["心草莓園", "南阿蘇村 中松", "可採摘土壤栽培草莓的農園。"],
        ["南阿蘇 Fureai 農園", "南阿蘇村 一關", "有不限時吃到飽的草莓採摘農園，無需預約(先到先得)。"],
        ["南阿蘇 岩下家草莓園", "南阿蘇村 兩併", "南阿蘇的草莓採摘農園。"],
        ["Aso Be 隊 電動登山車之旅", "集合:道之站阿蘇(阿蘇市 黑川)", "與熟悉阿蘇自然的導遊一起騎電動輔助登山車。"],
        ["阿蘇卡德利動物樂園", "阿蘇市 黑川", "可與熊、貓狗、水豚等動物互動。園內還有直升機觀光。"],
        ["ASO MILK FACTORY", "阿蘇市 小里", "設有起司工坊、義式冰淇淋、草莓園和玫瑰園的牧場設施。"]
      ]
    },
    ko: {
      band: "아소의 액티비티", bandS: "승마・열기구・딸기 따기 등", back: "뒤로", pick: "보고 싶은 항목을 선택해 주세요.",
      note: "소요 시간은 차량 기준의 대략적인 시간입니다. 요금・영업일・예약 필요 여부는 각 시설의 공식 정보를 확인해 주세요. 궁금한 점은 직원에게 문의해 주세요.",
      mapT: "메이호도에서의 위치", mapN: "「鳴」이 메이호도입니다. 번호를 누르면 해당 장소 안내로 이동합니다. 지도는 두 손가락으로 움직일 수 있습니다.",
      route: "메이호도에서 가는 길 보기", map: "지도", nav: "길찾기", min: "분", me: "鳴",
      cats: { h: ["승마", "초원 트레킹・말 끌어주기 체험"], s: ["하늘 체험", "열기구・패러글라이딩"], i: ["딸기 따기", "미나미아소의 농원(겨울~봄)"], c: ["사이클링", "전기 산악자전거 투어"], f: ["목장・동물", "유제품 공방・동물과의 교감"] },
      lead: { h: "아소의 초원과 숲을 말을 타고 걷습니다. 키와 체중 제한이 있는 시설도 있습니다.", s: "열기구는 날씨가 좋은 날 이른 아침에만 운행합니다. 전날까지 예약이 필요합니다.", i: "딸기 따기는 겨울부터 봄까지(대략 12월~5월)입니다. 딸기가 다 떨어지면 일찍 끝나는 날도 있습니다.", c: "가이드와 함께 전기 어시스트 산악자전거를 타는 투어입니다.", f: "동물과 교감할 수 있는 시설과 목장의 유제품 공방입니다." },
      sp: [
        ["아소 우마 목장", "아소시 나가쿠사", "메이호도에서 가장 가까운 승마 목장입니다."],
        ["아소 하이랜드 승마 클럽", "아소시 오토히메", "말을 끌어주는 코스부터 장거리 코스까지 있으며, 밤하늘 아래를 걷는 야간 코스도 있습니다."],
        ["유메다이치 그린밸리", "아소시 유노우라(북쪽 외륜산)", "다이칸보 근처 외륜산 위의 승마 클럽으로, 초원을 말을 타고 달릴 수 있습니다."],
        ["엘 파티오 목장", "아소시 이치노미야마치(야마나미 하이웨이)", "아소 오악과 구주 연산이 보이는 초원에서, 말 끌어주기부터 트레킹까지 8개 코스가 있습니다."],
        ["아소 네이처랜드", "아소시 우치노마키", "열기구(이른 아침)와 패러글라이딩을 강사와 함께 체험할 수 있습니다."],
        ["고코로 딸기농원", "미나미아소무라 나카마쓰", "흙에서 키운 딸기를 딸 수 있는 농원입니다."],
        ["미나미아소 후레아이 농원", "미나미아소무라 이치노세키", "시간 제한 없이 먹을 수 있는 딸기 따기 농원입니다. 예약 없이(선착순) 이용할 수 있습니다."],
        ["미나미아소 이와시타네 딸기농원", "미나미아소무라 료헤이", "미나미아소의 딸기 따기 농원입니다."],
        ["아소 Be대 E-MTB 투어", "집합: 미치노에키 아소(아소시 구로카와)", "아소의 자연을 잘 아는 가이드와 전기 어시스트 산악자전거를 탑니다."],
        ["아소 카드리 도미니언", "아소시 구로카와", "곰, 개, 고양이, 카피바라 등과 교감할 수 있는 시설입니다. 원내에서 헬리콥터 유람도 있습니다."],
        ["ASO MILK FACTORY", "아소시 오자토", "치즈 공방・젤라또・딸기 농원・장미 정원이 있는 목장 시설입니다."]
      ]
    },
    th: {
      band: "กิจกรรมในอาโสะ", bandS: "ขี่ม้า บอลลูน เก็บสตรอว์เบอร์รี", back: "กลับ", pick: "กรุณาเลือกหมวดหมู่",
      note: "เวลาเดินทางเป็นเวลาโดยประมาณเมื่อไปด้วยรถยนต์ กรุณาตรวจสอบราคา วันเปิดทำการ และการจองจากข้อมูลทางการของแต่ละสถานที่ หากมีข้อสงสัย สอบถามพนักงานได้",
      mapT: "ตำแหน่งจากเมโฮโด", mapN: "“鳴” คือเมโฮโด แตะตัวเลขเพื่อไปยังข้อมูลของสถานที่นั้น เลื่อนแผนที่ด้วยสองนิ้ว",
      route: "ดูเส้นทางจากเมโฮโด", map: "แผนที่", nav: "เส้นทาง", min: "นาที", me: "鳴",
      cats: { h: ["ขี่ม้า", "ขี่ม้าบนทุ่งหญ้า จูงม้า"], s: ["กิจกรรมบนท้องฟ้า", "บอลลูน พาราไกลดิ้ง"], i: ["เก็บสตรอว์เบอร์รี", "ฟาร์มในมินามิอาโสะ (ฤดูหนาว–ฤดูใบไม้ผลิ)"], c: ["ปั่นจักรยาน", "ทัวร์จักรยานเสือภูเขาไฟฟ้า"], f: ["ฟาร์มและสัตว์", "โรงทำผลิตภัณฑ์นม สัมผัสสัตว์"] },
      lead: { h: "ขี่ม้าผ่านทุ่งหญ้าและป่าของอาโสะ บางแห่งมีข้อจำกัดเรื่องส่วนสูงและน้ำหนัก", s: "บอลลูนขึ้นเฉพาะตอนเช้าตรู่ในวันที่อากาศดี ต้องจองภายในวันก่อนหน้า", i: "ฤดูเก็บสตรอว์เบอร์รีคือฤดูหนาวถึงฤดูใบไม้ผลิ (ประมาณธันวาคม–พฤษภาคม) บางวันปิดเร็วเมื่อผลหมด", c: "ทัวร์ปั่นจักรยานเสือภูเขาไฟฟ้ากับไกด์", f: "สถานที่สัมผัสสัตว์ และโรงทำผลิตภัณฑ์นมของฟาร์ม" },
      sp: [
        ["ฟาร์มม้าอาโสะ (Aso Uma Bokujo)", "นางาคุสะ เมืองอาโสะ", "ฟาร์มขี่ม้าที่อยู่ใกล้เมโฮโดที่สุด"],
        ["Aso Highland Riding Club", "โอโตฮิเมะ เมืองอาโสะ", "มีตั้งแต่คอร์สจูงม้าไปจนถึงขี่ระยะไกล และคอร์สกลางคืนใต้ท้องฟ้าเต็มไปด้วยดาว"],
        ["Green Valley", "ยุโนอุระ เมืองอาโสะ (ขอบปล่องด้านเหนือ)", "คลับขี่ม้าบนขอบปล่องภูเขาไฟใกล้ไดคันโบ ขี่ม้าออกไปบนทุ่งหญ้าได้"],
        ["El Patio Ranch", "อิจิโนมิยะ เมืองอาโสะ (ถนนยามานามิ)", "มี 8 คอร์ส ตั้งแต่จูงม้าจนถึงเทรกกิ้ง บนทุ่งหญ้าที่มองเห็นภูเขาอาโสะและคุจู"],
        ["Aso Nature Land", "อุจิโนมากิ เมืองอาโสะ", "บอลลูน (เช้าตรู่) และพาราไกลดิ้ง พร้อมผู้สอน"],
        ["Kokoro Strawberry Farm", "นากามัตสึ มินามิอาโสะ", "ฟาร์มเก็บสตรอว์เบอร์รีที่ปลูกในดิน"],
        ["Minamiaso Fureai Farm", "อิจิโนเซกิ มินามิอาโสะ", "เก็บสตรอว์เบอร์รีแบบกินไม่อั้นไม่จำกัดเวลา ไม่ต้องจอง (มาก่อนได้ก่อน)"],
        ["Iwashita Strawberry Farm", "เรียวเฮ มินามิอาโสะ", "ฟาร์มเก็บสตรอว์เบอร์รีในมินามิอาโสะ"],
        ["Aso Be-tai ทัวร์ E-MTB", "จุดนัดพบ: มิจิโนะเอกิอาโสะ (คุโรคาวะ)", "ปั่นจักรยานเสือภูเขาไฟฟ้ากับไกด์ท้องถิ่น"],
        ["Aso Cuddly Dominion", "คุโรคาวะ เมืองอาโสะ", "สัมผัสหมี สุนัข แมว คาปิบารา และอื่น ๆ มีเฮลิคอปเตอร์ชมวิวในสวน"],
        ["ASO MILK FACTORY", "โอซาโตะ เมืองอาโสะ", "โรงทำชีส เจลาโต ฟาร์มสตรอว์เบอร์รี และสวนกุหลาบ"]
      ]
    }
  };
  function lg() { var l = "en"; try { l = LG; } catch (e) {} l = String(l || "en"); return TX[l] ? l : (TX[l.slice(0, 2)] ? l.slice(0, 2) : "en"); }
  function T() { return TX[lg()]; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function gm(path) { return "https://www.google.com/maps/" + path; }
  var css = document.createElement("style");
  css.textContent =
    "#qk .gm5-exp.act-b{background-image:linear-gradient(90deg,rgba(8,12,16,.86) 0%,rgba(8,12,16,.55) 48%,rgba(8,12,16,.08) 100%),url(" + IMG + ")!important;background-size:cover!important;background-position:center 30%!important}" +
    "#qk .gm5-exp.act-b .gm5-qi{background:none!important;-webkit-mask:none!important;mask:none!important;display:flex;align-items:center;justify-content:center}" +
    "#qk .gm5-exp.act-b .gm5-qi svg{width:26px;height:26px}" +
    "#act-o{position:fixed;inset:0;z-index:9000;background:#f6f3ec;overflow-y:auto;-webkit-overflow-scrolling:touch;font-family:inherit;color:#1c2333}" +
    "#act-o .ah{position:sticky;top:0;z-index:5;background:#151b2b;color:#fff;padding:12px 16px;display:flex;align-items:center;gap:12px}" +
    "#act-o .ab{flex:none;border:1px solid #b8933f;border-radius:20px;padding:5px 12px;font-size:13px;color:#e8d7a8;background:none;font-family:inherit}" +
    "#act-o .ah small{display:block;font-size:9px;letter-spacing:.3em;color:#c9a45a}#act-o .ah b{font-size:19px;letter-spacing:.12em;font-weight:500}" +
    "#act-o .ai{max-width:640px;margin:0 auto;padding:14px 14px 40px}" +
    "#act-o .al{font-size:13px;color:#555;text-align:center;margin:4px 0 14px}" +
    "#act-o .ac{display:flex;align-items:center;gap:12px;width:100%;text-align:left;background:#fff;border:0;border-radius:14px;padding:14px;margin:0 0 10px;box-shadow:0 1px 3px rgba(0,0,0,.07);font-family:inherit;color:inherit;cursor:pointer}" +
    "#act-o .ac i{flex:none;width:40px;height:40px;border-radius:50%;background:#151b2b;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:18px}" +
    "#act-o .ac b{display:block;font-size:16px;font-weight:600;letter-spacing:.06em}#act-o .ac span span{display:block;font-size:12px;color:#777;margin-top:2px}" +
    "#act-o .ac:after{content:'›';margin-left:auto;color:#b8933f;font-size:20px}" +
    "#act-o .an{background:#fff;border-left:3px solid #c9a45a;border-radius:8px;font-size:13px;padding:10px 12px;color:#555;margin:4px 0 12px;line-height:1.75}" +
    "#act-o .am{background:#fff;border:1px solid #e7dcc2;border-radius:12px;overflow:hidden;margin:0 0 14px}" +
    "#act-o .am .t{padding:9px 12px;font-size:13px;color:#9a7a35}#act-o .am .mp{height:260px;background:#e9eedd}#act-o .am .n{font-size:11.5px;color:#777;padding:8px 12px;border-top:1px solid #eee;line-height:1.6}" +
    "#act-o .pin{width:26px;height:26px;border-radius:50%;background:#fff6e0;border:2px solid #b8933f;color:#6b5420;font:700 12px/22px sans-serif;text-align:center;box-shadow:0 1px 3px rgba(0,0,0,.3)}" +
    "#act-o .pin.me{background:#151b2b;border-color:#151b2b;color:#fff;width:30px;height:30px;line-height:26px;font-size:13px}" +
    "#act-o .ad{background:#fff;border-radius:14px;padding:14px;margin:0 0 12px;box-shadow:0 1px 3px rgba(0,0,0,.07);scroll-margin-top:80px}" +
    "#act-o .ad.hl{box-shadow:0 0 0 2px #c9a45a}" +
    "#act-o .dt{display:flex;align-items:flex-start;gap:9px}#act-o .no{flex:none;width:24px;height:24px;border:1px solid #b8933f;border-radius:50%;font-size:12px;display:flex;align-items:center;justify-content:center;color:#6b5420;margin-top:2px}" +
    "#act-o .dt b{flex:1;font-size:16px;font-weight:600;line-height:1.45}#act-o .tm{text-align:right;color:#b8933f;font-size:22px;line-height:1;white-space:nowrap}#act-o .tm small{font-size:11px}#act-o .tm div{font-size:11px;color:#666;margin-top:3px}" +
    "#act-o .ar{display:inline-block;background:#f3ead4;font-size:11px;padding:3px 9px;border-radius:10px;margin:8px 0 6px}" +
    "#act-o .ds{font-size:13.5px;line-height:1.8;color:#333}" +
    "#act-o .bt{display:flex;gap:7px;margin-top:10px;flex-wrap:wrap}#act-o .bt a{border:1px solid #333;border-radius:18px;padding:6px 13px;font-size:12.5px;color:#1c2333;text-decoration:none}#act-o .bt a.g{border-color:#b8933f;color:#8a6d2b}";
  document.head.appendChild(css);
  var IC = '<svg viewBox="0 0 24 24" fill="none" stroke="#c9a45a" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M2 19l6-9 4 5 3-4 7 8z"/><circle cx="17" cy="6" r="2"/></svg>';
  var ov = null, curCat = null, mapObj = null;
  function close() { if (ov) { try { if (mapObj) mapObj.remove(); } catch (e) {} mapObj = null; ov.remove(); ov = null; document.documentElement.style.overflow = ""; } }
  function shell(title) {
    if (!ov) { ov = document.createElement("div"); ov.id = "act-o"; document.body.appendChild(ov); document.documentElement.style.overflow = "hidden"; }
    var t = T();
    ov.innerHTML = '<div class="ah"><button type="button" class="ab">‹ ' + esc(t.back) + '</button><div><small>MEIHODO</small><b>' + esc(title) + '</b></div></div><div class="ai"></div>';
    ov.querySelector(".ab").addEventListener("click", function () { if (curCat) { curCat = null; home(); } else close(); });
    ov.scrollTop = 0;
    return ov.querySelector(".ai");
  }
  function home() {
    var t = T(); try { if (mapObj) mapObj.remove(); } catch (e) {} mapObj = null;
    var b = shell(t.band);
    b.innerHTML = '<p class="al">' + esc(t.pick) + '</p>' + CAT.map(function (c) {
      return '<button type="button" class="ac" data-c="' + c.k + '"><i>' + c.ic + '</i><span><b>' + esc(t.cats[c.k][0]) + '</b><span>' + esc(t.cats[c.k][1]) + '</span></span></button>';
    }).join("") + '<div class="an">' + esc(t.note) + '</div>';
    [].forEach.call(b.querySelectorAll(".ac"), function (x) { x.addEventListener("click", function () { cat(x.getAttribute("data-c")); }); });
  }
  function cat(k) {
    curCat = k; var t = T(), b = shell(t.cats[k][0]), L = [];
    SP.forEach(function (s, i) { if (s.c === k) L.push(i); });
    var cards = L.map(function (i, n) {
      var s = SP[i], x = t.sp[i];
      return '<div class="ad" id="act-' + (n + 1) + '"><div class="dt"><div class="no">' + (n + 1) + '</div><b>' + esc(x[0]) + '</b><div class="tm">' + s.m + '<small>' + esc(t.min) + '</small><div>' + s.km + ' km</div></div></div>' +
        '<span class="ar">' + esc(x[1]) + '</span><div class="ds">' + esc(x[2]) + '</div><div class="bt">' +
        '<a class="g" target="_blank" rel="noopener" href="' + gm("dir/?api=1&origin=" + ME.join(",") + "&destination=" + s.ll.join(",") + "&travelmode=driving") + '">' + esc(t.route) + '</a>' +
        '<a target="_blank" rel="noopener" href="' + gm("search/?api=1&query=" + encodeURIComponent(s.q)) + '">' + esc(t.map) + '</a>' +
        '<a target="_blank" rel="noopener" href="' + gm("dir/?api=1&destination=" + s.ll.join(",") + "&travelmode=driving") + '">' + esc(t.nav) + '</a></div></div>';
    }).join("");
    b.innerHTML = '<div class="an">' + esc(t.lead[k]) + '</div><div class="am"><div class="t">' + esc(t.mapT) + '</div><div class="mp"></div><div class="n">' + esc(t.mapN) + '</div></div>' + cards + '<div class="an">' + esc(t.note) + '</div>';
    leaflet(function (LL) {
      if (!ov || curCat !== k) return;
      var el = b.querySelector(".mp");
      try {
        mapObj = LL.map(el, { scrollWheelZoom: false, dragging: !LL.Browser.mobile, tap: false, zoomControl: true });
        LL.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", { maxZoom: 18, attribution: "&copy; OpenStreetMap contributors" }).addTo(mapObj);
        var pts = [ME];
        LL.marker(ME, { icon: LL.divIcon({ className: "", html: '<div class="pin me">' + esc(t.me) + '</div>', iconSize: [30, 30], iconAnchor: [15, 15] }), zIndexOffset: 1000 }).addTo(mapObj);
        L.forEach(function (i, n) {
          pts.push(SP[i].ll);
          LL.marker(SP[i].ll, { icon: LL.divIcon({ className: "", html: '<div class="pin">' + (n + 1) + '</div>', iconSize: [26, 26], iconAnchor: [13, 13] }) }).addTo(mapObj).on("click", function () {
            var c = document.getElementById("act-" + (n + 1)); if (!c) return;
            c.scrollIntoView({ behavior: "smooth", block: "start" }); c.classList.add("hl"); setTimeout(function () { c.classList.remove("hl"); }, 1600);
          });
        });
        mapObj.fitBounds(pts, { padding: [28, 28] });
      } catch (e) { el.style.display = "none"; }
    });
  }
  var LQ = null;
  function leaflet(cb) {
    var x = window.L;
    if (x && x.map && x.version) return cb(x);
    if (LQ) { LQ.push(cb); return; }
    LQ = [cb];
    var keep = window.L;
    if (!document.querySelector('link[href*="leaflet"]')) { var lk = document.createElement("link"); lk.rel = "stylesheet"; lk.href = "https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css"; document.head.appendChild(lk); }
    var sc = document.createElement("script"); sc.src = "https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js";
    sc.onload = function () { var n = window.L; try { if (keep && n && keep !== n) { for (var k in keep) { if (!(k in n)) n[k] = keep[k]; } } } catch (e) {} var q = LQ; LQ = null; q.forEach(function (f) { try { f(n); } catch (e) {} }); };
    sc.onerror = function () { LQ = null; };
    document.head.appendChild(sc);
  }
  function band() {
    try {
      var qk = document.getElementById("qk"); if (!qk) return;
      var old = qk.querySelector(":scope > .act-b"); if (old) old.remove();
      var c1 = qk.querySelector('[data-g3c="1"]'); if (!c1) return;
      var src = null, bs = c1.querySelectorAll("button");
      for (var i = 0; i < bs.length; i++) { if (!bs[i].classList.contains("act-r") && (bs[i].getAttribute("data-q") || bs[i].getAttribute("data-i") || bs[i].getAttribute("data-x"))) { src = bs[i]; break; } }
      if (!src) return;
      var t = T(), r = c1.querySelector("button.act-r");
      if (!r) {
        r = src.cloneNode(true); r.classList.add("act-r");
        ["data-q", "data-i", "data-x", "id", "onclick"].forEach(function (a) { r.removeAttribute(a); });
        [].forEach.call(r.querySelectorAll("[data-q],[data-i],[data-x],[id]"), function (n) { n.removeAttribute("data-q"); n.removeAttribute("data-i"); n.removeAttribute("data-x"); n.removeAttribute("id"); });
        var sv = r.querySelector("svg"); if (sv) { var w = document.createElement("span"); w.innerHTML = IC; var ns = w.firstChild; ns.setAttribute("class", sv.getAttribute("class") || ""); ns.setAttribute("width", sv.getAttribute("width") || "24"); ns.setAttribute("height", sv.getAttribute("height") || "24"); sv.parentNode.replaceChild(ns, sv); }
        var tx = [], walk = function (n) { [].forEach.call(n.childNodes, function (c) { if (c.nodeType === 3 && c.nodeValue.trim()) tx.push(c); else if (c.nodeType === 1) walk(c); }); };
        walk(r); r._t = tx;
        r.addEventListener("click", function (e) { e.preventDefault(); e.stopPropagation(); curCat = null; home(); }, true);
      }
      if (r.parentNode !== src.parentNode || r.nextSibling !== src) src.parentNode.insertBefore(r, src);
      var x = r._t || [];
      if (x[0] && x[0].nodeValue !== t.band) x[0].nodeValue = t.band;
      if (x[1] && x[1].nodeValue !== t.bandS) x[1].nodeValue = t.bandS;
      for (var k = 2; k < x.length; k++) if (x[k].nodeValue.trim() && x[k].nodeValue.trim() !== "›" && x[k].nodeValue.trim() !== ">") x[k].nodeValue = "";
    } catch (e) {}
  }
  var lastLg = null;
  setInterval(function () {
    band();
    var l = lg(); if (lastLg && l !== lastLg && ov) { if (curCat) cat(curCat); else home(); } lastLg = l;
  }, 500);
  band();
}
