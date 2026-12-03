/* 鴻臚館(b02) 設備の使い方(檜の間サンプルと同じ形: 操作パネルの図＋番号) */
(function(){try{if(typeof B==="undefined"||B!=="b02")return;
function N(x,y,n){return '<circle cx="'+x+'" cy="'+y+'" r="8" fill="#b08d57"/><text x="'+x+'" y="'+(y+3.5)+'" font-size="9.5" text-anchor="middle" fill="#fff" font-weight="700">'+n+'</text>';}
function T(x,y,s,sz,c,w){return '<text x="'+x+'" y="'+y+'" font-size="'+(sz||9)+'" text-anchor="middle" fill="'+(c||"#222")+'"'+(w?' font-weight="700"':'')+' font-family="Noto Sans JP,sans-serif">'+s+'</text>';}
function R(x,y,w,h,r,f,s){return '<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+(r||4)+'" fill="'+(f||"#fff")+'" stroke="'+(s||"#bbb")+'"/>';}
function SV(h,b){return '<svg viewBox="0 0 400 '+h+'" xmlns="http://www.w3.org/2000/svg">'+b+'</svg>';}
function B2(x,y,w,h,a,b,f,c){return R(x,y,w,h,5,f||"#fff",c||"#bbb")+T(x+w/2,y+(b?h/2-1:h/2+3.5),a,8.5,f&&f!=="#fff"&&f!=="#f4f4f0"?"#fff":"#222")+(b?T(x+w/2,y+h/2+10,b,7,f&&f!=="#fff"&&f!=="#f4f4f0"?"#ddd":"#555"):"");}
/* 1 玄関 SwitchBot キーパッドタッチ(外)・ロック Pro(内) */
var k1=R(20,8,150,210,10,"#26282c","#26282c")+'<circle cx="122" cy="22" r="4" fill="#4cd964"/>';
[["1","2"],["3","4"],["5","6"],["7","8"],["9","0"]].forEach(function(r,i){k1+='<circle cx="72" cy="'+(42+i*26)+'" r="10" fill="#3a3d43"/>'+T(72,46+i*26,r[0],9,"#fff")+'<circle cx="118" cy="'+(42+i*26)+'" r="10" fill="#3a3d43"/>'+T(118,46+i*26,r[1],9,"#fff");});
k1+='<circle cx="72" cy="172" r="10" fill="#3a3d43"/>'+T(72,176,"🔒",8,"#fff")+'<circle cx="118" cy="172" r="10" fill="#3a3d43"/>'+T(118,176,"✓",10,"#fff")+'<circle cx="95" cy="200" r="9" fill="#111" stroke="#555"/>'+N(40,94,1)+N(146,172,2)+N(46,172,3)+T(95,232,"外：ドアの横",8.5,"#888");
var g1=SV(240,k1+R(230,20,120,150,10,"#26282c","#26282c")+'<circle cx="290" cy="128" r="34" fill="#1c1d20" stroke="#555" stroke-width="3"/><circle cx="290" cy="105" r="3" fill="#e2552d"/><rect x="262" y="120" width="56" height="18" rx="3" fill="#f1efe8"/>'+T(290,133,"Press Here",8,"#222")+N(336,104,4)+T(290,232,"内：ドアの鍵",8.5,"#888"));
/* 2 床暖房 SCT-800 */
function fb(x,y,w,c,lb,tc){return R(x,y,w,26,5,c||"#26282c",c||"#26282c")+(lb?T(x+w/2,y+17,lb,9,tc||"#fff"):"");}
var g2=SV(220,R(10,6,380,208,8,"#e9e9e6","#bbb")
 +R(30,14,340,64,3,"#c4c7b8","#888")+R(40,36,18,18,2,"#333","#333")+T(49,49,"A",9,"#fff")+R(60,36,18,18,2,"#333","#333")+T(69,49,"B",9,"#fff")
 +T(250,32,"現在時刻",8,"#333")+T(250,62,"15:31",22,"#222")+T(200,74,"0・2・4・6・8・10・12・14・16・18・20・22・0",7,"#333")
 +fb(70,102,40,"","▼")+fb(116,102,40,"","▲")+N(70,128,3)
 +T(182,98,"温度設定",8,"#333")+fb(162,102,40)+N(162,128,3)+T(228,98,"時計",8,"#333")+fb(208,102,40)+T(274,98,"セット",8,"#333")+fb(254,102,40)+T(320,98,"クリア",8,"#333")+fb(300,102,40)
 +T(70,150,"入/切",9,"#333")+R(46,156,48,40,5,"#f08a24","#d06a10")+'<rect x="100" y="152" width="8" height="5" fill="#999"/>'+N(46,156,1)
 +T(130,150,"A",9,"#333")+T(186,150,"B",9,"#333")+R(130,156,56,40,5,"#26282c","#26282c")+T(158,181,"切替",10,"#fff")+N(186,196,2)
 +T(240,150,"かんたん",8.5,"#333")+R(216,156,48,40,5,"#26282c","#26282c")+T(318,150,"タイマー",8.5,"#333")+R(294,156,48,40,5,"#26282c","#26282c")+N(279,196,4)
 +T(200,210,"Three S TECHNO SCT-800（ふたを開けた中）",8,"#888"));
/* 3 ウォーターサーバー Coway (WaterOne) */
var g3=SV(170,R(10,6,380,158,14,"#fbfbf8","#cfcac0")
 +T(80,30,"UV Clean",8,"#777")+T(150,30,"水補充",8,"#777")+T(330,24,"・連続",7.5,"#555")+T(330,38,"・大",7.5,"#555")+T(330,52,"・小",7.5,"#555")
 +T(60,78,"節電",10)+T(60,90,"(3秒押し)",7,"#777")+T(130,78,"🔒 温水",10)+T(130,90,"(3秒押し)",7,"#777")+T(200,78,"常温水",10)+T(265,78,"冷水",10)+T(330,78,"抽出量",10)
 +'<circle cx="200" cy="128" r="16" fill="#fff" stroke="#bbb"/>'+T(200,133,"💧",12)
 +N(130,58,1)+N(200,58,2)+N(265,58,3)+N(330,66,4)+N(226,124,5));
/* 4 トイレ Panasonic CH1602 */
var g4=SV(200,R(6,8,388,186,8,"#fbfbf8","#cfcac0")
 +B2(62,20,40,30,"ハネ抑制")+B2(110,20,60,30,"小")+B2(210,20,70,30,"大")+B2(290,20,40,30,"脱臭")+N(190,18,1)
 +'<circle cx="90" cy="88" r="22" fill="#fff" stroke="#555"/>'+T(90,92,"■",12)+T(130,92,"停止",9)+N(70,66,3)
 +'<circle cx="190" cy="88" r="22" fill="#fff" stroke="#555"/>'+T(190,92,"おしり",8)+'<circle cx="285" cy="88" r="22" fill="#fff" stroke="#555"/>'+T(285,92,"ビデ",8.5)+N(238,70,2)
 +B2(170,120,40,20,"弱")+T(240,133,"洗浄強さ",8,"#555")+B2(270,120,40,20,"強")+N(330,128,4)
 +R(14,148,372,1,0,"#ddd","#ddd")+B2(26,158,36,22,"🔒")+T(44,190,"ロック(3秒)",7,"#555")+N(70,160,5)
 +B2(90,158,150,22,"便器水位 ノズル掃除 ノズル除菌")+B2(250,158,46,22,"切タイマー")+B2(306,158,70,22,"便座 温水"));
/* 5 給湯リモコン(洗面所) NORITZ RC-J101ME */
var g5=SV(200,R(70,8,260,186,8,"#fbfbf8","#cfcac0")+R(90,20,220,54,4,"#1c1f26","#1c1f26")+T(150,62,"給湯温度",8,"#ddd")
 +'<rect x="96" y="80" width="18" height="4" fill="#f2c94c"/>'+B2(84,88,58,26,"運転 入/切")+B2(146,88,54,26,"呼出")+B2(204,88,54,26,"追いだき")+B2(262,88,58,26,"ふろ自動")+N(84,86,1)
 +R(84,122,236,64,4,"#f2f2ee","#ddd")+T(202,134,"（下のふたを開けた中）",7.5,"#888")+R(98,142,30,18,4,"#e5532d","#e5532d")+T(113,155,"＋",11,"#fff")+R(98,162,30,18,4,"#3b6ea8","#3b6ea8")+T(113,175,"－",11,"#fff")+T(155,165,"給湯温度",8)+N(130,140,2)
 +T(250,165,"音量 ふろ予約 時計",8,"#777"));
/* 6 浴室リモコン NORITZ RC-J101SE */
var g6=SV(210,R(6,8,388,196,8,"#fbfbf8","#cfcac0")+R(110,16,180,40,4,"#1c1f26","#1c1f26")+T(150,68,"給湯温度",7.5)+T(260,68,"ふろ温度",7.5)
 +'<rect x="30" y="64" width="18" height="4" fill="#f2c94c"/>'+B2(14,74,72,26,"運転 入/切")+B2(90,74,70,26,"優先")+B2(164,74,70,26,"呼出")+B2(238,74,72,26,"追いだき")+B2(314,74,72,26,"ふろ自動")
 +N(14,72,1)+N(386,72,2)+N(310,72,3)+N(90,72,7)
 +R(14,110,372,86,4,"#f2f2ee","#ddd")+T(200,122,"（下のふたを開けた中）",7.5,"#888")
 +R(90,130,30,22,4,"#e5532d","#e5532d")+T(105,146,"＋",11,"#fff")+R(90,156,30,22,4,"#3b6ea8","#3b6ea8")+T(105,172,"－",11,"#fff")+T(105,190,"給湯温度",7.5)+N(124,130,4)
 +R(230,130,30,22,4,"#e5532d","#e5532d")+T(245,146,"＋",11,"#fff")+R(230,156,30,22,4,"#3b6ea8","#3b6ea8")+T(245,172,"－",11,"#fff")+T(245,190,"ふろ温度",7.5)+N(226,130,5)
 +B2(280,130,32,22,"＋")+B2(280,156,32,22,"－")+T(296,190,"ふろ湯量",7.5)+T(345,145,"◀ たし湯",8,"#c0392b")+T(345,171,"◀ たし水",8,"#3b6ea8")+N(372,130,6)
 +B2(30,140,34,22,"音量")+B2(180,140,36,30,"保温","時間"));
/* 7 ジェット(アクアフィール) */
var g7=SV(190,R(110,8,180,176,8,"#a9abae","#888")+'<rect x="170" y="18" width="60" height="5" rx="2" fill="#666"/>'+T(200,40,"入/切",11)+T(200,100,"≈▯ アクアフィール",9,"#555")
 +T(140,150,"● ● ●",9)+T(140,163,"強　　弱",8)+T(140,176,"つよさ",9)+'<rect x="115" y="180" width="50" height="3" fill="#666"/>'
 +T(258,150,"● ● ●",9)+T(258,163,"腰　肩",8)+T(258,176,"位置",9)+'<rect x="235" y="180" width="50" height="3" fill="#666"/>'
 +N(240,24,1)+N(118,140,2)+N(288,140,3));
/* 8 浴室の照明リモコン */
var g8=SV(230,R(110,6,180,218,10,"#2a2c30","#2a2c30")+T(200,24,"SCENE SELECT",8,"#ccc")
 +'<circle cx="185" cy="70" r="36" fill="none" stroke="#888"/><circle cx="185" cy="44" r="9" fill="#444" stroke="#999"/>'+T(185,48,"☀",9,"#fff")+'<circle cx="185" cy="96" r="9" fill="#444" stroke="#999"/>'+T(185,100,"☼",9,"#fff")
 +'<circle cx="159" cy="70" r="9" fill="#444"/><circle cx="159" cy="70" r="4" fill="#f2c94c"/><circle cx="211" cy="70" r="9" fill="#444"/><circle cx="211" cy="70" r="4" fill="#5aa7e6"/>'
 +'<circle cx="256" cy="48" r="11" fill="none" stroke="#8fbfe6"/>'+T(256,51,"Cool",6.5,"#8fbfe6")+'<circle cx="256" cy="72" r="11" fill="none" stroke="#e6d36b"/>'+T(256,75,"Natural",5.5,"#e6d36b")+'<circle cx="256" cy="96" r="11" fill="none" stroke="#e69a5a"/>'+T(256,99,"Warm",6,"#e69a5a")
 +T(200,132,"☀ ベースライト",8.5,"#eee")+T(200,154,"▲ アクアタワーライト",8.5,"#eee")+T(200,180,"▢ アクアフィールライト",8.5,"#eee")+T(200,202,"△ スポットライト",8.5,"#eee")
 +N(185,30,2)+N(140,70,3)+N(276,72,4)+N(122,132,1));
/* 9 檜の外風呂 */
var g9='<img src="https://www.meihodo.com/images/guest/korokan-hinoki.webp" alt="" style="width:100%;border-radius:10px;display:block">';
/* 10 洗濯乾燥機 AQUA AQW-DX12P */
var g10=SV(150,R(6,10,388,130,8,"#15171b","#15171b")
 +T(50,40,"洗い",9,"#6fb6ff")+T(95,40,"すすぎ",9,"#6fb6ff")+T(140,40,"脱水",9,"#6fb6ff")+T(185,40,"乾燥",9,"#6fb6ff")+T(232,40,"お湯洗い",8,"#6fb6ff")+T(290,40,"自動投入",8,"#6fb6ff")
 +R(318,24,42,26,4,"#15171b","#6fb6ff")+T(339,41,"洗乾切替",7.5,"#6fb6ff")
 +[["設定",40],["予約",85],["標準",130],["スピード",175],["自分流",235],["セレクト",280],["エアウォッシュ",338]].map(function(a){return R(a[1]-20,78,40,30,4,"#15171b","#6fb6ff")+T(a[1],120,a[0],8,"#6fb6ff");}).join("")
 +R(352,10,36,18,4,"#15171b","#999")+T(370,23,"⏻",9,"#ccc")+T(370,36,"電源",7,"#ccc")
 +N(388,12,1)+N(110,74,2)+N(300,74,3)+N(318,22,4));
/* 11 照明リモコン ODELIC */
var g11=SV(230,R(140,6,120,218,12,"#fbfbf8","#cfcac0")+R(152,14,96,40,4,"#cfd1c4","#999")+T(200,40,"AM 2:07",9,"#333")
 +'<circle cx="174" cy="72" r="12" fill="#ddd" stroke="#999"/>'+T(174,75,"シーン",6.5)+'<circle cx="226" cy="72" r="12" fill="#f2d33a" stroke="#999"/>'+T(226,75,"全灯",7.5)
 +'<circle cx="174" cy="102" r="12" fill="#2f4558" stroke="#999"/>'+T(174,105,"常夜灯",6,"#f2d33a")+'<circle cx="226" cy="102" r="12" fill="#222"/>'+T(226,105,"消灯",7.5,"#fff")
 +R(178,122,44,12,6,"#ddd","#999")+T(200,131,"中間色",6.5)+T(158,150,"暖色",7,"#e5892d")+T(242,150,"寒色",7,"#3b8fc4")
 +'<circle cx="200" cy="170" r="26" fill="#ddd" stroke="#999"/>'+T(200,158,"▲明",8)+T(200,190,"暗▼",8)+T(183,174,"◀",8,"#e5892d")+T(217,174,"▶",8,"#3b8fc4")
 +T(200,214,"ODELIC",8,"#aaa")+N(246,60,1)+N(246,112,2)+N(154,112,3)+N(232,184,4)+N(152,150,5));
/* 12 エアコン(寝室) 霧ヶ峰 */
var g12=SV(250,R(130,6,140,238,10,"#fbfbf8","#cfcac0")+R(144,14,112,56,4,"#cfd1c4","#999")+T(200,30,"暖房",8,"#222",1)+T(185,60,"21℃",18,"#222")
 +B2(144,78,54,26,"冷房")+B2(202,78,54,26,"暖房")+B2(144,108,54,26,"除湿")+B2(202,108,54,26,"送風")
 +B2(144,138,34,30,"除湿","調節")+B2(182,138,36,64,"▲温度▼")+R(222,138,34,64,4,"#f4b13c","#d99a2c")+T(239,174,"停止",9,"#fff")+B2(144,172,34,30,"かんたん","切")
 +B2(144,206,34,26,"かんたん","入")+B2(182,206,36,26,"風速")+B2(222,206,34,26,"風向")
 +N(130,92,1)+N(200,136,2)+N(258,140,3)+N(258,220,4));
/* 13 エアコン(リビング) 霧ヶ峰 */
var g13=SV(230,R(130,6,140,218,10,"#fbfbf8","#cfcac0")+R(144,14,112,64,4,"#cfd1c4","#999")+T(200,28,"暖房",8,"#222",1)+T(180,62,"22℃",18,"#222")+T(235,44,"風速 自動",6.5,"#333")
 +B2(144,86,54,26,"冷房")+B2(202,86,54,26,"暖房")+B2(144,116,54,26,"除湿")+B2(202,116,54,26,"空清")
 +B2(144,148,34,26,"除湿","調節")+B2(144,178,34,26,"かんたん","切")+B2(182,148,36,56,"▲温度▼")+R(222,148,34,56,4,"#f4b13c","#d99a2c")+T(239,166,"長押しで",5.5,"#fff")+T(239,173,"無線無効",5.5,"#fff")+T(239,190,"停止",9,"#fff")
 +R(144,210,112,8,2,"#eee","#ddd")+T(200,232,"（下はふた）",7,"#999")
 +N(130,100,1)+N(200,146,2)+N(258,150,3));
/* 14 ネスプレッソ */
var g14=SV(220,'<path d="M150 70 V20 H250 V70" fill="none" stroke="#999" stroke-width="6"/>'+R(150,16,100,10,3,"#222","#222")
 +'<circle cx="200" cy="110" r="52" fill="#c9cacc" stroke="#999"/><circle cx="176" cy="84" r="9" fill="#222"/>'+T(176,87,"☕",7,"#fff")+'<circle cx="200" cy="78" r="9" fill="#222"/>'+T(200,81,"☕",7,"#fff")+'<circle cx="224" cy="84" r="9" fill="#222"/>'+T(224,87,"☕",7,"#fff")
 +T(200,128,"お湯 HOT WATER",6.5,"#333")+'<circle cx="200" cy="146" r="9" fill="#222"/>'+T(200,149,"|||",6,"#fff")
 +R(160,170,80,40,4,"#333","#333")+T(200,194,"カップ台",8,"#fff")
 +T(150,82,"RISTRETTO",6,"#555")+T(250,82,"LUNGO",6,"#555")+T(200,66,"ESPRESSO",6,"#555")
 +N(258,20,1)+N(240,96,2)+N(220,146,3));
/* 15 電子レンジ YAMAZEN MW-Y205 */
var g15=SV(200,R(120,6,160,188,10,"#1c1f26","#1c1f26")+T(200,26,"出力切換",9,"#fff")+T(160,44,"解凍200W",7,"#fff")+T(200,40,"500W",7,"#fff")+T(244,44,"700W",7,"#fff")
 +'<circle cx="200" cy="72" r="20" fill="#ccc" stroke="#888"/><rect x="196" y="54" width="8" height="36" rx="4" fill="#eee" stroke="#888"/>'
 +T(200,112,"タイマー(分)",9,"#fff")+T(200,126,"0",7,"#fff")+T(226,132,"1",7,"#fff")+T(236,150,"2",7,"#fff")+T(228,170,"3",7,"#fff")+T(214,182,"4",7,"#fff")+T(186,182,"5",7,"#fff")+T(168,168,"10",7,"#fff")+T(166,140,"15",7,"#fff")
 +'<circle cx="200" cy="152" r="22" fill="#ccc" stroke="#888"/><rect x="196" y="132" width="8" height="40" rx="4" fill="#eee" stroke="#888"/>'
 +N(268,72,1)+N(268,152,2));
var IC={lock:'<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 018 0v4"/>',floor:'<path d="M3 19h18"/><path d="M6 15c1.5-1.5 1.5-3 0-4.5S4.5 7.5 6 6M12 15c1.5-1.5 1.5-3 0-4.5S10.5 7.5 12 6M18 15c1.5-1.5 1.5-3 0-4.5S16.5 7.5 18 6"/>',drop:'<path d="M12 3s6 7 6 11a6 6 0 01-12 0c0-4 6-11 6-11z"/>',wc:'<path d="M7 4h7v8H7z"/><path d="M5 12h14a6 6 0 01-6 6h-2a6 6 0 01-6-6z"/><path d="M9 18v2h6v-2"/>',bath:'<path d="M4 12h16v3a4 4 0 01-4 4H8a4 4 0 01-4-4z"/><path d="M6 12V6a2 2 0 014 0"/>',light:'<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 00-4 10.5c.7.7 1 1.5 1 2.5h6c0-1 .3-1.8 1-2.5A6 6 0 0012 3z"/>',wash:'<rect x="5" y="3" width="14" height="18" rx="2"/><circle cx="12" cy="13" r="4.5"/><path d="M8 6h2"/>',ac:'<rect x="3" y="5" width="18" height="8" rx="2"/><path d="M6 10h12M8 16v3M12 16v4M16 16v3"/>',cup:'<path d="M5 8h11v6a5 5 0 01-5 5h-1a5 5 0 01-5-5z"/><path d="M16 10h2a2 2 0 010 4h-2"/>',mw:'<rect x="3" y="6" width="18" height="12" rx="2"/><rect x="5.5" y="8.5" width="9" height="7" rx="1"/><path d="M17.5 9v.01M17.5 12v.01"/>'};
/* 文: «ボタン» はボタンの札で表示 */
var D=[
{ic:"lock",g:g1,u:"",
 ja:{n:"玄関の鍵",m:"SwitchBot ・ 外はキーパッド、内はドアの鍵の本体",
  lg:[["数字のボタン","暗証番号を入れる"],["✓","番号を入れたあとに押すと、鍵が開く"],["🔒","外から鍵をかける"],["Press Here（内側）","押すと、鍵が開く・かかる"]],
  st:"出入りのしかた",s:["外から入るときは、キーパッドで暗証番号を入れて «✓» を押します。鍵が開きます。","出かけるときは、ドアを閉めてから、キーパッドの «🔒» を押します。","中にいるときは、ドアの鍵の «Press Here» を押すと、鍵が開く・かかるを切り替えられます。"],
  fq:[["鍵が開かない","番号をゆっくり入れ直して «✓» を押してください。開かないときは、スタッフへお知らせください。"],["暗証番号がわからない","ご予約のご案内でお知らせしています。わからないときは、スタッフへお知らせください。"]],
  c:"出かけるときは、鍵がかかったか確かめてください。暗証番号はほかの人に教えないでください。",
  src:"出典：SwitchBot ロック Pro・キーパッドタッチの使い方、本体の表示。"},
 en:{n:"Front door lock",m:"SwitchBot ・ keypad outside, lock unit inside",
  lg:[["Number buttons","Enter the passcode"],["✓","Press after the passcode to unlock"],["🔒","Lock the door from outside"],["Press Here (inside)","Press to unlock / lock"]],
  st:"Coming and going",s:["From outside, enter the passcode on the keypad and press «✓». The door unlocks.","When you go out, close the door and press «🔒» on the keypad.","From inside, press «Press Here» on the lock to unlock or lock."],
  fq:[["It does not unlock","Enter the passcode again slowly and press «✓». If it still does not open, please message our staff."],["I do not know the passcode","It is in your booking information. If you cannot find it, please message our staff."]],
  c:"When you go out, check that the door is locked. Please do not share the passcode.",
  src:"Source: SwitchBot Lock Pro / Keypad Touch usage and the devices themselves."},
 zh:{n:"玄关门锁",m:"SwitchBot ・ 门外是密码键盘，门内是门锁本体",
  lg:[["数字键","输入密码"],["✓","输入密码后按下即开锁"],["🔒","在门外上锁"],["Press Here（门内）","按下即可开锁・上锁"]],
  st:"进出方法",s:["从外面进入时，在键盘上输入密码后按 «✓»，门锁即打开。","外出时，关好门后按键盘上的 «🔒»。","在房间内时，按门锁上的 «Press Here» 即可开锁或上锁。"],
  fq:[["打不开","请慢慢重新输入密码并按 «✓»。仍打不开时请告知工作人员。"],["不知道密码","已在预订说明中告知。找不到时请告知工作人员。"]],
  c:"外出时请确认已上锁。请勿将密码告诉他人。",
  src:"出处：SwitchBot 智能门锁 Pro・指纹键盘的使用方法、设备本身。"}},
{ic:"floor",g:g2,u:"",
 ja:{n:"床暖房",m:"スリーエステクノ SCT-800 ・ 各部屋の壁のコントローラー（ふたを開けた中）",
  lg:[["入/切（オレンジ）","床暖房をつける・消す。右のランプが点きます"],["切替","暖める場所（A・B）を切り替える"],["温度設定 → ▲ ▼","温度を変える"],["かんたん・タイマー・時計・セット・クリア","時刻やタイマーの設定用です。お客様は操作しなくて大丈夫です"]],
  st:"つける・消す",s:["ふたを開けて、オレンジの «入/切» を押します。右のランプが点きます。","温度を変えるときは «温度設定» を押してから «▲» «▼»。","消すときは、もう一度 «入/切»。"],
  fq:[["つけてもすぐ暖かくならない","床が暖まるまで30分〜1時間ほどかかります。"],["一部だけ暖かい","«切替» で暖める場所（A・B）を選べます。"],["ランプが点かない・暖かくならない","スタッフへお知らせください。"]],
  c:"床の上に長い時間、直接寝転がらないでください（低温やけどのおそれがあります）。厚い敷物やふとんを敷いたままにしないでください。",
  src:"出典：本体の表示面と、同じ形式の床暖房コントローラーの取扱説明書。"},
 en:{n:"Floor heating",m:"Three S TECHNO SCT-800 ・ wall controller in each room (open the cover)",
  lg:[["入/切 (orange)","Turn floor heating on / off. The lamp on the right lights"],["切替 (Switch)","Choose which area (A / B) is heated"],["温度設定 → ▲ ▼","Change the temperature"],["かんたん, タイマー, 時計, セット, クリア","For clock and timer settings. You do not need to use them"]],
  st:"Turning it on and off",s:["Open the cover and press the orange «入/切». The lamp on the right lights.","To change the temperature, press «温度設定», then «▲» «▼».","To turn it off, press «入/切» again."],
  fq:[["It does not get warm right away","The floor takes about 30 minutes to an hour to warm up."],["Only part of the floor is warm","Use «切替» to choose the area (A / B)."],["The lamp does not light / it stays cold","Please message our staff."]],
  c:"Do not lie directly on the heated floor for a long time (risk of low-temperature burns). Do not leave thick rugs or futons spread on it.",
  src:"Source: the controller panel and instructions for floor-heating controllers of the same type."},
 zh:{n:"地暖",m:"Three S TECHNO SCT-800 ・ 各房间墙上的控制器（打开盖子）",
  lg:[["入/切（橙色）","打开・关闭地暖，右侧指示灯会亮"],["切替（切换）","切换加热区域（A・B）"],["温度設定 → ▲ ▼","调节温度"],["かんたん・タイマー・時計・セット・クリア","用于设置时钟和定时，无需操作"]],
  st:"开・关",s:["打开盖子，按橙色的 «入/切»，右侧指示灯会亮。","调节温度时先按 «温度設定»，再按 «▲» «▼»。","关闭时再按一次 «入/切»。"],
  fq:[["打开后没有马上变暖","地板变暖需要约30分钟〜1小时。"],["只有部分地方暖","可用 «切替» 选择加热区域（A・B）。"],["指示灯不亮・一直不暖","请告知工作人员。"]],
  c:"请勿长时间直接躺在地板上（有低温烫伤的风险）。请勿一直铺着厚地毯或被褥。",
  src:"出处：控制器面板，以及同类型地暖控制器的使用说明。"}},
{ic:"drop",g:g3,u:"https://waterone.jp/clear/official/wp-content/uploads/2023/02/touchpanel.pdf",
 ja:{n:"ウォーターサーバー",m:"コーウェイ（WaterOne）・ 各部屋",
  lg:[["温水（3秒押し）","お湯。やけど防止のロックがあるので、3秒押してから出します"],["常温水","常温の水"],["冷水","冷たい水"],["抽出量","1回に出る量（小・大・連続）を選ぶ"],["💧（中央のボタン）","押すと、選んだ水が出ます"]],
  st:"水・お湯を出す",s:["コップを注ぎ口の下に置きます。","«常温水» か «冷水» を押してから、«💧» を押します。","お湯のときは、«温水» を3秒押してロックを外してから、«💧» を押します。","量は «抽出量» で選べます。「連続」のときは、もう一度 «💧» を押すと止まります。"],
  fq:[["ボタンを押すとピッと鳴って水が出ない","すべてのボタンにロックがかかっています。«温水» と «常温水» を同時に3秒押すと外れます。"],["「水補充」のランプが点いた","水が少なくなっています。スタッフへお知らせください。"]],
  c:"お湯はとても熱いです。お子さまが触れないようにしてください。注いでいる間は、注ぎ口の下に手を入れないでください。",
  src:"出典：WaterOne タッチパネル操作の説明（全操作ロック・節電）、本体の表示。"},
 en:{n:"Water dispenser",m:"Coway (WaterOne) ・ in each room",
  lg:[["温水 Hot (hold 3 s)","Hot water. It has a safety lock, so hold for 3 seconds first"],["常温水 Room temp.","Room-temperature water"],["冷水 Cold","Cold water"],["抽出量 Amount","Choose how much comes out (small, large, continuous)"],["💧 (centre button)","Press to pour the selected water"]],
  st:"Pouring water",s:["Place a cup under the spout.","Press «常温水» or «冷水», then press «💧».","For hot water, hold «温水» for 3 seconds to unlock it, then press «💧».","Choose the amount with «抽出量». On “連続” (continuous), press «💧» again to stop."],
  fq:[["It beeps and nothing comes out","All buttons are locked. Hold «温水» and «常温水» together for 3 seconds to unlock."],["The “水補充” (refill) lamp is on","The water is low. Please message our staff."]],
  c:"The hot water is very hot. Keep children away. Do not put your hand under the spout while pouring.",
  src:"Source: WaterOne touch-panel guide (full lock, eco mode) and the machine panel."},
 zh:{n:"饮水机",m:"Coway（WaterOne）・ 各房间",
  lg:[["温水（按3秒）","热水。有防烫锁，需先按3秒"],["常温水","常温水"],["冷水","冷水"],["抽出量","选择出水量（小・大・连续）"],["💧（中间的按钮）","按下即流出所选的水"]],
  st:"接水・接热水",s:["把杯子放在出水口下方。","按 «常温水» 或 «冷水»，再按 «💧»。","接热水时，先按住 «温水» 3秒解锁，再按 «💧»。","用 «抽出量» 选择出水量。选择“連続”时，再按一次 «💧» 即停止。"],
  fq:[["按键时“哔”一声不出水","所有按键已上锁。同时按住 «温水» 和 «常温水» 3秒即可解锁。"],["“水補充”指示灯亮了","水快用完了，请告知工作人员。"]],
  c:"热水非常烫，请勿让儿童触碰。出水时请勿把手放在出水口下方。",
  src:"出处：WaterOne 触控面板说明（全部按键锁・节电）、机身标示。"}},
{ic:"wc",g:g4,u:"",
 ja:{n:"トイレ",m:"パナソニック アラウーノ ・ 壁のリモコン CH1602（2か所）",
  lg:[["大／小","水を流す"],["おしり／ビデ","洗浄する（ビデは女性用）"],["停止","洗浄を止める"],["弱／強","水の強さ"],["ロック（3秒押し）","ボタンが効かないときは、ロックがかかっています"]],
  st:"使う",s:["便座に座って、«おしり» か «ビデ» を押します。止めるときは «停止»。","水の強さは «弱» «強» で変えられます。","終わったら «大» か «小» を押して流します。"],
  fq:[["ボタンを押しても反応しない","ロックがかかっています。«🔒（ロック）» を3秒押すと外れます。"],["においが気になる","«パワー脱臭» を押してください。"]],
  c:"トイレットペーパー以外のものは流さないでください。",
  src:"出典：パナソニック アラウーノ S160 取扱説明書（リモコン CH1602）、リモコンの表示面。"},
 en:{n:"Toilet",m:"Panasonic Alauno ・ wall remote CH1602 (2 toilets)",
  lg:[["大 / 小","Full / half flush"],["おしり / ビデ","Rear wash / bidet"],["停止 Stop","Stop washing"],["弱 / 強","Water pressure"],["ロック (hold 3 s)","If the buttons do not respond, the lock is on"]],
  st:"Using the toilet",s:["Sit down and press «おしり» or «ビデ». Press «停止» to stop.","Change the pressure with «弱» «強».","When finished, press «大» or «小» to flush."],
  fq:[["The buttons do not respond","The lock is on. Hold «🔒 (ロック)» for 3 seconds to release it."],["Odour","Press «パワー脱臭» (deodorise)."]],
  c:"Please flush nothing but toilet paper.",
  src:"Source: Panasonic Alauno S160 instructions (remote CH1602) and the remote panel."},
 zh:{n:"卫生间",m:"松下 Alauno ・ 墙面遥控器 CH1602（2处）",
  lg:[["大／小","大冲／小冲"],["おしり／ビデ","臀部清洗／女性清洗"],["停止","停止清洗"],["弱／強","水压"],["ロック（按3秒）","按键没反应时，说明已上锁"]],
  st:"使用方法",s:["坐下后按 «おしり» 或 «ビデ»。停止按 «停止»。","用 «弱» «強» 调节水压。","结束后按 «大» 或 «小» 冲水。"],
  fq:[["按键没反应","已上锁。按住 «🔒（ロック）» 3秒即可解锁。"],["有异味","请按 «パワー脱臭»（除臭）。"]],
  c:"除卫生纸外，请勿冲入其他物品。",
  src:"出处：松下 Alauno S160 使用说明书（遥控器 CH1602）、遥控器面板。"}},
{ic:"drop",g:g5,u:"",
 ja:{n:"お湯（洗面所の給湯リモコン）",m:"ノーリツ RC-J101ME ・ 洗面所の壁（2か所）",
  lg:[["運転 入/切","ランプが点いていれば、お湯が出ます"],["給湯温度 ＋ －（ふたの中）","蛇口・シャワーのお湯の温度を変える"]],
  st:"お湯を使う",s:["ランプが消えていたら «運転 入/切» を押します。","蛇口を開けると、画面の温度のお湯が出ます。","温度を変えるときは、下のふたを開けて «＋» «－»。"],
  fq:[["温度が変えられない","浴室のリモコンが優先になっています。浴室のリモコンで変えてください。"],["画面に数字のエラーが出た","スタッフへお知らせください。"]],
  c:"やけど防止のため、使う前に手でお湯の温度を確かめてください。だれかがシャワーを使っている間は、運転を切ったり温度を変えたりしないでください。",
  src:"出典：ノーリツ 給湯器リモコン RC-J101 の表示面と注意表示。"},
 en:{n:"Hot water (washroom remote)",m:"NORITZ RC-J101ME ・ washroom wall (2 places)",
  lg:[["運転 入/切 (Power)","Hot water flows when the lamp is on"],["給湯温度 ＋ － (under the cover)","Change the tap and shower temperature"]],
  st:"Using hot water",s:["If the lamp is off, press «運転 入/切».","Open a tap; water comes out at the temperature shown.","To change it, open the lower cover and press «＋» «－»."],
  fq:[["The temperature will not change","The bathroom remote has priority. Change it there."],["An error number appears","Please message our staff."]],
  c:"To avoid burns, check the water with your hand first. While someone is showering, do not switch off or change the temperature.",
  src:"Source: NORITZ RC-J101 remote panel and warning label."},
 zh:{n:"热水（洗脸台热水器遥控器）",m:"能率 NORITZ RC-J101ME ・ 洗脸台墙上（2处）",
  lg:[["運転 入/切（电源）","指示灯亮着即有热水"],["給湯温度 ＋ －（盖子里）","调节水龙头・淋浴的水温"]],
  st:"使用热水",s:["指示灯熄灭时，请按 «運転 入/切»。","打开水龙头，即流出画面所示温度的热水。","调节温度请打开下方盖子按 «＋» «－»。"],
  fq:[["无法调节温度","浴室遥控器为优先，请在浴室遥控器上调节。"],["画面显示错误数字","请告知工作人员。"]],
  c:"为防止烫伤，使用前请用手确认水温。有人淋浴时，请勿关闭电源或更改温度。",
  src:"出处：能率 RC-J101 遥控器面板及注意标示。"}},
{ic:"bath",g:g6,u:"",
 ja:{n:"お風呂（浴室のリモコン）",m:"ノーリツ RC-J101SE ・ LIXILの浴室の壁",
  lg:[["運転 入/切","ランプが点いていれば、お湯が使えます"],["ふろ自動","浴槽に自動でお湯をはり、たまると音声で知らせます"],["追いだき","浴槽のお湯を温め直す"],["給湯温度 ＋ －","シャワー・蛇口のお湯の温度"],["ふろ温度 ＋ －","浴槽のお湯の温度"],["たし湯／たし水","お湯を足す／ぬるくする"],["優先","温度が変えられないときに押す"]],
  st:"お風呂をためる",s:["浴槽の栓をして、ランプが消えていたら «運転 入/切» を押します。","«ふろ自動» を押すと、浴槽にお湯がたまります。たまると音声でお知らせします。","ぬるいときは «追いだき»。下のふたの中の «たし湯» «たし水» で、お湯を足したりぬるくしたりできます。"],
  fq:[["温度が変えられない","«優先» を押してから «＋» «－» を押してください。"],["「呼出」を押した","洗面所のリモコンが鳴るだけで、スタッフにはつながりません。"],["画面に数字のエラーが出た","スタッフへお知らせください。"]],
  c:"やけど防止のため、シャワー・入浴の前に必ず手でお湯の温度を確かめてください。浴槽のお湯は毎日入れ替えています。入浴剤は、硫黄・酸・アルカリ・オイル・アルコールを含むものや、溶けにくいものは使わないでください。浴槽やカウンターの上に乗らないでください。",
  src:"出典：ノーリツ RC-J101 リモコンの表示面、浴室のLIXIL「安全上のご注意」ラベル（RPU-0296）。"},
 en:{n:"Bath (bathroom remote)",m:"NORITZ RC-J101SE ・ LIXIL bathroom wall",
  lg:[["運転 入/切 (Power)","Hot water is ready when the lamp is on"],["ふろ自動 (Auto bath)","Fills the tub automatically and announces when it is full"],["追いだき (Reheat)","Reheats the tub water"],["給湯温度 ＋ －","Shower and tap temperature"],["ふろ温度 ＋ －","Bath water temperature"],["たし湯 / たし水","Add hot water / add cold water"],["優先 (Priority)","Press when the temperature will not change"]],
  st:"Filling the bath",s:["Put the plug in the tub. If the lamp is off, press «運転 入/切».","Press «ふろ自動». The tub fills and a voice tells you when it is ready.","If it is lukewarm press «追いだき». Under the lower cover, «たし湯» adds hot water and «たし水» adds cold water."],
  fq:[["The temperature will not change","Press «優先» first, then «＋» «－»."],["I pressed “呼出” (Call)","It only rings the washroom remote; it does not reach our staff."],["An error number appears","Please message our staff."]],
  c:"To avoid burns, always check the water with your hand before showering or bathing. Do not use bath additives containing sulphur, acid, alkali, oil or alcohol, or ones that do not dissolve. Do not stand on the tub or counter.",
  src:"Source: NORITZ RC-J101 remote panel and the LIXIL safety label in the bathroom (RPU-0296)."},
 zh:{n:"浴室（浴室遥控器）",m:"能率 NORITZ RC-J101SE ・ LIXIL 浴室墙上",
  lg:[["運転 入/切（电源）","指示灯亮着即可使用热水"],["ふろ自動（自动放水）","自动往浴缸放水，放满后语音提示"],["追いだき（追加加热）","重新加热浴缸里的水"],["給湯温度 ＋ －","淋浴・水龙头的水温"],["ふろ温度 ＋ －","浴缸的水温"],["たし湯／たし水","加热水／加冷水"],["優先（优先）","无法调节温度时按"]],
  st:"放洗澡水",s:["塞好浴缸的塞子，指示灯熄灭时按 «運転 入/切»。","按 «ふろ自動»，浴缸会自动放水，放满后语音提示。","水温不够按 «追いだき»。下方盖子里的 «たし湯» «たし水» 可加热水或加冷水。"],
  fq:[["无法调节温度","请先按 «優先»，再按 «＋» «－»。"],["按了“呼出”","只会让洗脸台的遥控器响铃，无法联系工作人员。"],["画面显示错误数字","请告知工作人员。"]],
  c:"为防止烫伤，淋浴或泡澡前请务必用手确认水温。请勿使用含硫磺・酸・碱・油・酒精或难以溶解的入浴剂。请勿站在浴缸或台面上。",
  src:"出处：能率 RC-J101 遥控器面板、浴室内 LIXIL“安全注意事项”标签（RPU-0296）。"}},
{ic:"bath",g:g7,u:"",
 ja:{n:"ジェット（アクアフィール）",m:"LIXIL アクアフィール ・ 浴室の壁のスイッチ",
  lg:[["入/切","ジェットを出す・止める"],["つよさ","押すたびに強さが変わる（3段階）"],["位置","押すたびに当たる場所が変わる（腰・肩）"]],
  st:"ジェットを使う",s:["浴槽にお湯をはり、ジェットの噴き出し口が湯に沈んでから使います。","«入/切» を押すとジェットが出ます。","強さは «つよさ»、当たる場所は «位置» で変えられます。止めるときは、もう一度 «入/切»。"],
  fq:[["ジェットが出ない","お湯の量が少ないと動きません。お湯を足してから押してください。"]],
  c:"吸込口に髪の毛や体を近づけないでください。吸込口や噴射口をふさがないでください。安全カバーがゆるんでいる・外れているときは使わないでください。浴槽の中にもぐらないでください。お子さまだけのときは使わないでください。",
  src:"出典：浴槽に貼られたLIXILの警告ラベル（RPU-0294B）、スイッチの表示面。"},
 en:{n:"Jet bath (Aqua Feel)",m:"LIXIL Aqua Feel ・ switch on the bathroom wall",
  lg:[["入/切 On/Off","Start / stop the jets"],["つよさ Strength","Each press changes the strength (3 levels)"],["位置 Position","Each press changes where it hits (lower back / shoulders)"]],
  st:"Using the jets",s:["Fill the tub until the jet outlets are under water.","Press «入/切» to start the jets.","Change the strength with «つよさ» and the position with «位置». Press «入/切» again to stop."],
  fq:[["The jets do not start","They will not run if the water is too low. Add water and try again."]],
  c:"Keep hair and body away from the suction inlet. Do not block the inlet or outlets. Do not use if a safety cover is loose or missing. Do not put your head under water. Do not let children use the jets alone.",
  src:"Source: LIXIL warning label on the tub (RPU-0294B) and the switch panel."},
 zh:{n:"按摩喷流（Aqua Feel）",m:"LIXIL Aqua Feel ・ 浴室墙上的开关",
  lg:[["入/切","打开・关闭喷流"],["つよさ（强度）","每按一次改变强度（3档）"],["位置","每按一次改变冲击位置（腰・肩）"]],
  st:"使用喷流",s:["往浴缸放水，等喷口没入水中后再使用。","按 «入/切» 喷流开始。","用 «つよさ» 调节强度，用 «位置» 改变冲击位置。停止时再按一次 «入/切»。"],
  fq:[["没有喷流","水量太少时不会运转，请加水后再按。"]],
  c:"请勿让头发或身体靠近吸水口，也不要堵住吸水口或喷口。安全盖松动或脱落时请勿使用。请勿潜入浴缸。请勿让儿童单独使用。",
  src:"出处：浴缸上 LIXIL 警告标签（RPU-0294B）、开关面板。"}},
{ic:"light",g:g8,u:"",
 ja:{n:"浴室の照明",m:"LIXIL 浴室の壁の照明リモコン（SCENE SELECT）",
  lg:[["ベースライトなど4つのボタン","それぞれの明かりをつける・消す"],["上下のボタン","明るく・暗くする"],["左右のボタン","色を変える（黄色＝あたたかい色、青＝白い色）"],["Cool／Natural／Warm","光の色をまとめて選ぶ"]],
  st:"明かりをつける",s:["«ベースライト» を押すと、浴室全体が明るくなります。","明るさは上下のボタン、色は左右のボタンや «Cool» «Natural» «Warm» で選べます。","ほかの明かり（アクアタワー・アクアフィール・スポット）は、それぞれのボタンでつけ消しします。"],
  fq:[["反応しない","リモコンを照明のほうに向けて押してください。"]],
  c:"リモコンはぬらさないよう、使ったら壁のホルダーに戻してください。",
  src:"出典：リモコンの表示面。"},
 en:{n:"Bathroom lighting",m:"LIXIL bathroom light remote (SCENE SELECT) on the wall",
  lg:[["Four buttons (Base light, etc.)","Turn each light on / off"],["Up / down buttons","Brighter / dimmer"],["Left / right buttons","Change the colour (yellow = warm, blue = white)"],["Cool / Natural / Warm","Choose a light colour preset"]],
  st:"Turning on the lights",s:["Press «ベースライト» to light the whole bathroom.","Use the up/down buttons for brightness and the left/right buttons or «Cool» «Natural» «Warm» for colour.","The other lights (Aqua Tower, Aqua Feel, Spot) each have their own button."],
  fq:[["Nothing happens","Point the remote at the lights and press again."]],
  c:"Keep the remote dry and return it to the wall holder after use.",
  src:"Source: the remote panel."},
 zh:{n:"浴室照明",m:"LIXIL 浴室墙上的照明遥控器（SCENE SELECT）",
  lg:[["底灯等4个按键","分别打开・关闭各个灯"],["上下键","调亮・调暗"],["左右键","改变颜色（黄色＝暖光、蓝色＝白光）"],["Cool／Natural／Warm","选择光色"]],
  st:"开灯",s:["按 «ベースライト»，整个浴室会亮起来。","用上下键调节亮度，用左右键或 «Cool» «Natural» «Warm» 选择颜色。","其他灯（水塔灯・按摩灯・射灯）用各自的按键开关。"],
  fq:[["没有反应","请把遥控器对着灯再按一次。"]],
  c:"请勿弄湿遥控器，用后请放回墙上的支架。",
  src:"出处：遥控器面板。"}},
{ic:"bath",g:g9,u:"",
 ja:{n:"檜の外風呂（お湯の出し方）",m:"檜の湯船の蛇口",
  lg:[],
  st:"お湯をためる",s:["湯船の栓を閉めます。","蛇口のハンドルを左（反時計回り）に回すと、お湯が出ます。","湯船にお湯がたまったら、ハンドルを右（時計回り）に回して止めてください。"],
  fq:[["お湯が出ない・ぬるい","スタッフへお知らせください。"]],
  c:"出始めのお湯はとても熱いことがあります。入る前に、必ず手で温度を確かめてください。お湯を出したまま離れないでください。湯船からあふれます。",
  src:"鳴鳳堂のご案内（写真は実際の蛇口です）。"},
 en:{n:"Hinoki outdoor bath",m:"Tap on the hinoki-wood tub",
  lg:[],
  st:"Filling the bath",s:["Put the plug in the tub.","Turn the tap handle to the left (anticlockwise). Hot water comes out.","When the tub is full, turn the handle to the right (clockwise) to stop."],
  fq:[["No hot water / it is lukewarm","Please message our staff."]],
  c:"The first water can be very hot. Always check the temperature with your hand before getting in. Do not leave the water running unattended; the tub will overflow.",
  src:"Meihodo guide (the photo shows the actual tap)."},
 zh:{n:"桧木室外浴池",m:"桧木浴池的水龙头",
  lg:[],
  st:"放洗澡水",s:["塞好浴池的塞子。","把水龙头的把手向左（逆时针）转，热水就会流出。","浴池放满后，请把把手向右（顺时针）转关闭。"],
  fq:[["不出热水・水不热","请告知工作人员。"]],
  c:"刚流出的热水可能非常烫，入浴前请务必用手确认水温。放水时请勿离开，否则会溢出浴池。",
  src:"鸣凤堂的说明（照片为实际的水龙头）。"}},
{ic:"wash",g:g10,u:"",
 ja:{n:"洗濯乾燥機",m:"AQUA AQW-DX12P ・ 洗面所",
  lg:[["電源（長押し）","電源を入れる・切る"],["標準など","コースを選ぶ（ふだんは「標準」）"],["セレクト","「U-4 ジェルボール」など、ほかのコースを選ぶ"],["洗乾切替","押すたびに「洗濯」「洗濯→乾燥」「乾燥」などが切り替わる"]],
  st:"洗濯する",s:["右上の «電源» を長押しします。","備え付けの洗剤（ジェルボール）を1個ドラムの奥に入れてから、洗濯物を入れてドアを閉めます。","«セレクト» で「U-4 ジェルボール」を選びます。乾燥までするときは «洗乾切替» で「洗濯→乾燥」にします。","«スタート» を押します。"],
  fq:[["ドアが開かない","運転中や乾燥の直後はロックされています。ドアロックの表示が消えるまでお待ちください。"],["画面にエラーが出て止まった","スタッフへお知らせください。"]],
  c:"お子さまをドラムに入れないでください。ドアの近くに手を置いたまま閉めないでください。ジェルボールは洗剤の入れ口ではなく、ドラムに直接入れてください。",
  src:"出典：AQUA ドラム式洗濯乾燥機 取扱説明書（同じシリーズ AQW-D12P：電源・洗乾切替・ジェルボール・ドアロック）、本体の表示。"},
 en:{n:"Washer-dryer",m:"AQUA AQW-DX12P ・ washroom",
  lg:[["Power (hold)","Switch on / off"],["標準 etc.","Choose a course (normally “標準” Standard)"],["セレクト Select","Choose other courses such as “U-4 ジェルボール” (gel ball)"],["洗乾切替 Wash/Dry","Each press switches wash, wash→dry, dry, etc."]],
  st:"Doing laundry",s:["Hold «電源» (top right) to switch on.","Put one detergent gel ball (provided) at the back of the drum, add your laundry and close the door.","Press «セレクト» and choose “U-4 ジェルボール”. To dry as well, set «洗乾切替» to wash→dry.","Press «スタート»."],
  fq:[["The door will not open","It is locked during a cycle and just after drying. Wait until the door-lock mark goes off."],["An error appears and it stops","Please message our staff."]],
  c:"Never let children into the drum. Keep hands away from the door when closing it. Put gel balls straight into the drum, not into the detergent drawer.",
  src:"Source: AQUA drum washer-dryer instructions (same series AQW-D12P: power, wash/dry, gel ball, door lock) and the machine panel."},
 zh:{n:"洗衣烘干机",m:"AQUA AQW-DX12P ・ 洗脸间",
  lg:[["电源（长按）","开机・关机"],["標準等","选择程序（平时用“標準”）"],["セレクト（选择）","选择“U-4 ジェルボール”（洗衣凝珠）等其他程序"],["洗乾切替","每按一次切换“洗衣”“洗衣→烘干”“烘干”等"]],
  st:"洗衣",s:["长按右上方的 «電源»。","先在滚筒里侧放入1颗备用洗衣凝珠，再放入衣物并关好机门。","按 «セレクト» 选择“U-4 ジェルボール”。需要烘干时，用 «洗乾切替» 选择“洗衣→烘干”。","按 «スタート»。"],
  fq:[["机门打不开","运转中或刚烘干后会上锁，请等到门锁标志熄灭。"],["显示错误并停止","请告知工作人员。"]],
  c:"请勿让儿童进入滚筒。关门时请勿把手放在机门附近。洗衣凝珠请直接放入滚筒，不要放进洗剂投放口。",
  src:"出处：AQUA 滚筒洗衣烘干机使用说明书（同系列 AQW-D12P：电源・洗烘切换・洗衣凝珠・门锁）、机身标示。"}},
{ic:"light",g:g11,u:"",
 ja:{n:"部屋の照明リモコン",m:"オーデリック ・ 各部屋",
  lg:[["全灯","いちばん明るくつける"],["消灯","明かりを消す"],["常夜灯","小さな明かりにする"],["明 ▲ ／ 暗 ▼","明るさを変える"],["暖色 ◀ ／ 寒色 ▶・中間色","光の色を変える"]],
  st:"使う",s:["リモコンを照明に向けて «全灯» を押すと、明かりがつきます。","«明» «暗» で明るさ、«暖色» «寒色» «中間色» で色を変えられます。","寝るときは «常夜灯» か «消灯»。"],
  fq:[["反応しない","照明に向けて、近くから押してください。"]],
  c:"",
  src:"出典：リモコンの表示面。"},
 en:{n:"Room light remote",m:"ODELIC ・ in each room",
  lg:[["全灯 Full","Lights on at full brightness"],["消灯 Off","Lights off"],["常夜灯 Night light","Small night light"],["明 ▲ / 暗 ▼","Brighter / dimmer"],["暖色 ◀ / 寒色 ▶ ・ 中間色","Change the light colour (warm / cool / neutral)"]],
  st:"Using it",s:["Point the remote at the light and press «全灯» to turn it on.","Change brightness with «明» «暗» and colour with «暖色» «寒色» «中間色».","At bedtime, press «常夜灯» or «消灯»."],
  fq:[["Nothing happens","Point it at the light and press from closer."]],
  c:"",
  src:"Source: the remote panel."},
 zh:{n:"房间照明遥控器",m:"ODELIC ・ 各房间",
  lg:[["全灯","全亮"],["消灯","关灯"],["常夜灯","小夜灯"],["明 ▲ ／ 暗 ▼","调亮・调暗"],["暖色 ◀ ／ 寒色 ▶・中間色","调节光色（暖光・冷光・中间色）"]],
  st:"使用方法",s:["把遥控器对着灯按 «全灯»，灯就会亮。","用 «明» «暗» 调节亮度，用 «暖色» «寒色» «中間色» 调节颜色。","睡觉时按 «常夜灯» 或 «消灯»。"],
  fq:[["没有反应","请对着灯、靠近一些再按。"]],
  c:"",
  src:"出处：遥控器面板。"}},
{ic:"ac",g:g12,u:"",
 ja:{n:"エアコン（寝室）",m:"三菱電機 霧ヶ峰 ・ 小さい2部屋のリモコン",
  lg:[["冷房・暖房・除湿・送風","押すと、その運転で始まる"],["温度 ▲ ▼","温度を変える"],["停止（オレンジ）","止める"],["風速・風向","風の強さ・向きを変える"]],
  st:"つける・消す",s:["リモコンをエアコンに向けて、«暖房» か «冷房» を押します。","«温度 ▲» «温度 ▼» で温度を合わせます。","消すときは «停止»。"],
  fq:[["風が出てこない","暖房は、暖まるまで少し時間がかかります。"],["リモコンが反応しない","エアコンに向けて押してください。"]],
  c:"外出するときや窓を開けるときは止めてください。",
  src:"出典：三菱電機 霧ヶ峰 リモコンの表示面。"},
 en:{n:"Air conditioner (bedrooms)",m:"Mitsubishi Kirigamine ・ remote for the two smaller rooms",
  lg:[["冷房 Cool・暖房 Heat・除湿 Dry・送風 Fan","Press to start in that mode"],["温度 ▲ ▼","Change the temperature"],["停止 Stop (orange)","Turn off"],["風速・風向","Fan speed / direction"]],
  st:"Turning it on and off",s:["Point the remote at the unit and press «暖房» (heat) or «冷房» (cool).","Set the temperature with «温度 ▲» «温度 ▼».","Press «停止» to turn it off."],
  fq:[["No air comes out","In heating mode it takes a little while to warm up."],["The remote does not work","Point it at the unit."]],
  c:"Please turn it off when you go out or open the windows.",
  src:"Source: Mitsubishi Kirigamine remote panel."},
 zh:{n:"空调（卧室）",m:"三菱电机 霧ヶ峰 ・ 两个小房间的遥控器",
  lg:[["冷房・暖房・除湿・送風","按下即以该模式运行"],["温度 ▲ ▼","调节温度"],["停止（橙色）","关闭"],["風速・風向","调节风量・风向"]],
  st:"开・关",s:["把遥控器对着空调按 «暖房»（制暖）或 «冷房»（制冷）。","用 «温度 ▲» «温度 ▼» 调节温度。","关闭时按 «停止»。"],
  fq:[["不出风","制暖时需要一点时间预热。"],["遥控器没反应","请对着空调按。"]],
  c:"外出或开窗时请关闭空调。",
  src:"出处：三菱电机 霧ヶ峰 遥控器面板。"}},
{ic:"ac",g:g13,u:"",
 ja:{n:"エアコン（リビング）",m:"三菱電機 霧ヶ峰 ・ 大きい部屋のリモコン",
  lg:[["冷房・暖房・除湿・空清","押すと、その運転で始まる"],["温度 ▲ ▼","温度を変える"],["停止（オレンジ）","短く押して止める"]],
  st:"つける・消す",s:["リモコンをエアコンに向けて、«暖房» か «冷房» を押します。","«温度 ▲» «温度 ▼» で温度を合わせます。","消すときは «停止» を短く押します。"],
  fq:[["リモコンが反応しない","エアコンに向けて押してください。"]],
  c:"«停止» は長く押さないでください（長押しすると無線の設定が変わります）。外出するときや窓を開けるときは止めてください。",
  src:"出典：三菱電機 霧ヶ峰 リモコンの表示面。"},
 en:{n:"Air conditioner (living room)",m:"Mitsubishi Kirigamine ・ remote for the large room",
  lg:[["冷房 Cool・暖房 Heat・除湿 Dry・空清 Air clean","Press to start in that mode"],["温度 ▲ ▼","Change the temperature"],["停止 Stop (orange)","Press briefly to turn off"]],
  st:"Turning it on and off",s:["Point the remote at the unit and press «暖房» (heat) or «冷房» (cool).","Set the temperature with «温度 ▲» «温度 ▼».","Press «停止» briefly to turn it off."],
  fq:[["The remote does not work","Point it at the unit."]],
  c:"Do not hold «停止» down (a long press changes the wireless setting). Please turn it off when you go out or open the windows.",
  src:"Source: Mitsubishi Kirigamine remote panel."},
 zh:{n:"空调（客厅）",m:"三菱电机 霧ヶ峰 ・ 大房间的遥控器",
  lg:[["冷房・暖房・除湿・空清","按下即以该模式运行"],["温度 ▲ ▼","调节温度"],["停止（橙色）","短按关闭"]],
  st:"开・关",s:["把遥控器对着空调按 «暖房»（制暖）或 «冷房»（制冷）。","用 «温度 ▲» «温度 ▼» 调节温度。","关闭时短按 «停止»。"],
  fq:[["遥控器没反应","请对着空调按。"]],
  c:"请勿长按 «停止»（长按会改变无线设置）。外出或开窗时请关闭空调。",
  src:"出处：三菱电机 霧ヶ峰 遥控器面板。"}},
{ic:"cup",g:g14,u:"",
 ja:{n:"コーヒーメーカー",m:"ネスプレッソ ・ リビング",
  lg:[["開閉レバー","上げてポッドを入れる・使い終わったポッドを落とす"],["抽出ボタン（3つ）","左からリストレット・エスプレッソ・ルンゴ"],["お湯ボタン","約85℃のお湯が約125ml出る"]],
  st:"コーヒーをいれる",s:["電源ボタンを押します。ボタンの点滅が点灯に変わるまで待ちます。","開閉レバーを上げてポッドを入れ、水平の位置までしっかり下ろします。","カップを置いて、抽出ボタンを押します。決まった量で止まります。","終わったらレバーを上げると、使ったポッドが中に落ちます。レバーを戻します。"],
  fq:[["ボタンが赤く点滅する","水が足りません。スタッフへお知らせください。"],["レバーが上がらない","ボタンが点滅している間はロックされています。点灯に変わるまで待ってください。"],["レバーが下がりきらない","ポッド入れがいっぱいです。スタッフへお知らせください。"]],
  c:"ボタンが点滅している間は、レバーを無理に上げないでください。コーヒーとお湯は熱いので注意してください。",
  src:"出典：備え付けのネスプレッソ使い方カード。"},
 en:{n:"Coffee machine",m:"Nespresso ・ living room",
  lg:[["Lever","Lift to insert a pod / drop the used pod"],["Coffee buttons (3)","From left: Ristretto, Espresso, Lungo"],["Hot water button","About 125 ml of hot water (about 85°C)"]],
  st:"Making coffee",s:["Press the power button. Wait until the buttons stop blinking and stay lit.","Lift the lever, insert a pod and close the lever fully to the horizontal position.","Place a cup and press a coffee button. It stops automatically.","Lift the lever to drop the used pod inside, then close it again."],
  fq:[["The buttons blink red","Water is needed. Please message our staff."],["The lever will not lift","It is locked while the buttons blink. Wait until they stay lit."],["The lever will not close","The pod container is full. Please message our staff."]],
  c:"Do not force the lever while the buttons are blinking. Coffee and hot water are hot.",
  src:"Source: the Nespresso instruction card in the room."},
 zh:{n:"咖啡机",m:"Nespresso ・ 客厅",
  lg:[["开合手柄","抬起放入胶囊・排出用过的胶囊"],["萃取按键（3个）","从左起：Ristretto・Espresso・Lungo"],["热水按键","流出约85℃的热水约125ml"]],
  st:"冲咖啡",s:["按电源键。等按键从闪烁变为常亮。","抬起手柄放入胶囊，再把手柄放到水平位置。","放好杯子，按萃取按键，到量自动停止。","结束后抬起手柄，用过的胶囊会落入机内，再放回手柄。"],
  fq:[["按键红色闪烁","需要加水，请告知工作人员。"],["手柄抬不起来","按键闪烁时会上锁，请等到常亮。"],["手柄放不到底","胶囊盒已满，请告知工作人员。"]],
  c:"按键闪烁时请勿强行抬起手柄。咖啡和热水很烫，请小心。",
  src:"出处：房间内的 Nespresso 使用说明卡。"}},
{ic:"mw",g:g15,u:"",
 ja:{n:"電子レンジ",m:"山善 MW-Y205 ・ ダイヤル式",
  lg:[["出力切換（上のダイヤル）","解凍200W・500W・700W"],["タイマー（下のダイヤル）","回すと加熱が始まり、0に戻ると終わる（最大15分）"]],
  st:"あたためる",s:["食品を入れて、ドアを閉めます。","上のダイヤルで出力を選びます（ふだんは500W）。","下のダイヤルを時間に合わせます。0に戻ると終わります。"],
  fq:[["途中で止めたい","ドアを開けると止まります。"]],
  c:"金属やアルミの容器・アルミホイル、殻付きの卵やゆで卵はあたためないでください。お弁当はふたとラップを外してください。",
  src:"出典：本体の表示面。"},
 en:{n:"Microwave",m:"YAMAZEN MW-Y205 ・ dial type",
  lg:[["出力切換 Power (upper dial)","解凍 Defrost 200W ・ 500W ・ 700W"],["タイマー Timer (lower dial)","Turn to start; it stops at 0 (up to 15 min)"]],
  st:"Heating food",s:["Put the food in and close the door.","Choose the power with the upper dial (normally 500W).","Turn the lower dial to the time. It stops at 0."],
  fq:[["To stop part way","Open the door."]],
  c:"Do not heat metal or aluminium containers, foil, or eggs in their shells (including boiled eggs). Remove lids and plastic wrap from boxed meals.",
  src:"Source: the microwave panel."},
 zh:{n:"微波炉",m:"山善 YAMAZEN MW-Y205 ・ 旋钮式",
  lg:[["出力切換（上方旋钮）","解冻200W・500W・700W"],["タイマー（下方旋钮）","转动即开始加热，回到0结束（最长15分钟）"]],
  st:"加热",s:["放入食物，关上炉门。","用上方旋钮选择功率（平时用500W）。","转动下方旋钮设定时间，回到0即结束。"],
  fq:[["中途停止","打开炉门即停止。"]],
  c:"请勿加热金属或铝制容器、铝箔，以及带壳的鸡蛋或煮鸡蛋。便当请取下盖子和保鲜膜。",
  src:"出处：机身面板。"}}
];
var UI={ja:["設備の使い方","鴻臚館にある設備の使い方","メーカーの取扱説明書をもとに、よく使う操作だけをまとめました。わからないときは、スタッフへメッセージでお知らせください。","ボタンの位置","こんなときは","ご注意","メーカーの説明書を見る","ほかにわからないことがあれば、お気軽にスタッフへお知らせください。","スタッフにメッセージ","館内の場所（地図の番号は下の説明の番号です。押すとその説明へ移ります）"],
 en:["How to use your room","Equipment in Korokan","Based on the manufacturers’ manuals, here are the operations you will use most. If anything is unclear, please send our staff a message.","Button positions","If this happens","Please note","Manufacturer’s manual","If anything else is unclear, please let our staff know.","Message our staff","Where things are (map numbers match the sections below; tap a name to jump to it)"],
 zh:["设备使用方法","鸿胪馆的设备使用方法","根据厂家说明书，整理了常用的操作。如有不明白之处，请给工作人员留言。","按键位置","遇到这些情况","注意","查看厂家说明书","如有其他不明白之处，欢迎随时告知工作人员。","给工作人员留言","设备位置（地图上的编号与下方说明的编号相同，点击名称即可跳转）"]};

function flatItem(o){var a=[o.n,o.m,o.st,o.c,o.src];o.lg.forEach(function(p){a.push(p[0],p[1]);});o.s.forEach(function(x){a.push(x);});o.fq.forEach(function(p){a.push(p[0],p[1]);});return a;}
function fromFlat(o,a,i){var r={n:a[i],m:a[i+1],st:a[i+2],c:a[i+3],src:a[i+4]};i+=5;r.lg=o.lg.map(function(){var p=[a[i],a[i+1]];i+=2;return p;});r.s=o.s.map(function(){return a[i++];});r.fq=o.fq.map(function(){var p=[a[i],a[i+1]];i+=2;return p;});return {r:r,i:i};}
function flat(){var a=UI.ja.slice();D.forEach(function(d){a=a.concat(flatItem(d.ja));});return a;}
function unflat(a){var ui=a.slice(0,UI.ja.length),i=UI.ja.length,it=D.map(function(d){var x=fromFlat(d.ja,a,i);i=x.i;return x.r;});return {ui:ui,it:it};}
var AT={},BUSY={};
function auto(L){if(AT[L]||BUSY[L])return;var src=flat(),ck="mh_eq1_b02_"+L;try{var c=JSON.parse(localStorage.getItem(ck)||"null");if(c&&c.length===src.length){AT[L]=unflat(c);return;}}catch(e){}
  BUSY[L]=1;try{google.script.run.withSuccessHandler(function(a){BUSY[L]=0;if(a&&a.length===src.length){AT[L]=unflat(a);try{localStorage.setItem(ck,JSON.stringify(a));}catch(e){}if(LG===L){var w=document.getElementById("em");if(w&&w.classList.contains("on")&&w.querySelector(".eqx"))eqOpen();try{ui();}catch(e){}}}}).withFailureHandler(function(){BUSY[L]=0;}).guestTr({l:L,t:src});}catch(e){BUSY[L]=0;}}
function pack(){var L=LG;if(UI[L])return {ui:UI[L],it:D.map(function(d){return d[L];})};auto(L);if(AT[L])return AT[L];return {ui:UI.en,it:D.map(function(d){return d.en;})};}
function e2(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c];});}
function K(s){return e2(s).replace(/«([^»]*)»/g,'<span class="k">$1</span>');}
function css(){if(document.getElementById("eqx-css"))return;var s=document.createElement("style");s.id="eqx-css";s.textContent=".eqx{color:#1a1d26;font-family:'Noto Sans JP','Hiragino Sans',sans-serif;padding:4px 0 30px}.eqx .ser{font-family:'Shippori Mincho','Hiragino Mincho ProN','Yu Mincho','Noto Serif JP',serif}.eqx .lead{background:#fffdf8;border:1px solid #e7dfcd;border-radius:16px;padding:16px 18px;font-size:14.5px;line-height:1.8;text-align:center;margin:6px 0}.eqx .lead b{font-size:16px;font-weight:600;display:block;margin-bottom:4px;letter-spacing:.06em}.eqx .it{background:#fffdf8;border:1px solid #e7dfcd;border-radius:18px;margin-top:16px;overflow:hidden;box-shadow:0 1px 3px rgba(0,0,0,.04)}.eqx .it-h{display:flex;align-items:center;gap:12px;padding:16px 18px 12px;border-bottom:1px solid #e7dfcd}.eqx .it-h .i{flex:0 0 auto;width:42px;height:42px;border-radius:50%;border:1px solid #b08d57;display:flex;align-items:center;justify-content:center;color:#b08d57}.eqx .it-h svg{width:20px;height:20px}.eqx .it-n{font-size:19px;font-weight:600;letter-spacing:.08em;margin:0;color:#1a1d26}.eqx .it-m{font-size:11.5px;color:#6f6659;letter-spacing:.06em;margin-top:2px}.eqx .dg{margin:14px 18px 6px;background:#f7f3ea;border:1px solid #e7dfcd;border-radius:14px;padding:12px 10px 6px}.eqx .dg svg{width:100%;height:auto;display:block}.eqx .dg-t{font-size:11.5px;color:#6f6659;letter-spacing:.12em;text-align:center;margin:4px 0 0}.eqx .leg{margin:10px 18px 4px;padding:0;list-style:none;display:grid;gap:7px}.eqx .leg li{display:flex;gap:10px;align-items:flex-start;font-size:13.5px;line-height:1.6;color:#1a1d26}.eqx .leg li i{flex:0 0 auto;width:20px;height:20px;border-radius:50%;background:#b08d57;color:#fff;font-style:normal;font-size:11px;font-weight:700;display:flex;align-items:center;justify-content:center;margin-top:2px}.eqx .sub{margin:14px 18px 6px;font-size:15px;font-weight:600;letter-spacing:.1em;color:#1d2740;border-bottom:1px solid #e7dfcd;padding-bottom:6px}.eqx ol{margin:4px 18px 10px;padding:0;list-style:none;counter-reset:s}.eqx ol li{counter-increment:s;position:relative;padding-left:34px;margin:0 0 11px;font-size:14.5px;line-height:1.65;color:#1a1d26}.eqx ol li::before{content:counter(s);position:absolute;left:0;top:1px;width:24px;height:24px;border-radius:50%;background:#1d2740;color:#fff;font-size:12.5px;display:flex;align-items:center;justify-content:center;font-weight:700}.eqx .k{display:inline-block;border:1px solid #cfc6b3;background:#fff;color:#1a1d26;border-radius:7px;padding:0 6px;font-size:13px;font-weight:700;margin:0 1px}.eqx .nt{margin:12px 18px 14px;padding:11px 14px;background:#fdeeee;border-left:3px solid #a33a2a;border-radius:8px;font-size:13px;line-height:1.7;color:#6b231a}.eqx .nt b{display:block;font-size:12px;letter-spacing:.12em;margin-bottom:2px}.eqx .src{margin:0 18px 16px;font-size:11.5px;color:#6f6659;line-height:1.6}.eqx .src a{color:#1d2740}.eqx .mpl{display:flex;flex-wrap:wrap;gap:6px;margin:10px 2px 4px}.eqx .mpl a{display:inline-flex;align-items:center;gap:5px;background:#fffdf8;border:1px solid #e7dfcd;border-radius:999px;padding:4px 10px 4px 4px;font-size:12.5px;color:#1a1d26;cursor:pointer}.eqx .mpl a i{width:20px;height:20px;border-radius:50%;background:#b08d57;color:#fff;font-style:normal;font-size:11px;font-weight:700;display:flex;align-items:center;justify-content:center}.eqx .it-n .no{display:inline-flex;width:24px;height:24px;border-radius:50%;background:#b08d57;color:#fff;font-size:13px;align-items:center;justify-content:center;margin-right:8px;vertical-align:3px;font-family:sans-serif}.eqx .help{margin-top:22px;text-align:center;font-size:13.5px;line-height:1.8;color:#6f6659}.eqx .help button{display:inline-block;margin-top:8px;background:#1d2740;color:#fff;border:0;border-radius:999px;padding:10px 22px;font-size:14px;letter-spacing:.06em}";document.head.appendChild(s);}
function eqOpen(){css();var P=pack(),U=P.ui;var h='<div class="eqx"><div class="lead"><b class="ser">'+e2(U[1])+'</b>'+e2(U[2])+'</div>'+'<div class="dg"><a href="https://www.meihodo.com/images/guest/korokan-map.webp?v=2" target="_blank" rel="noopener"><img src="https://www.meihodo.com/images/guest/korokan-map.webp?v=2" alt="" style="width:100%;border-radius:8px;display:block"></a><p class="dg-t">'+e2(U[9])+'</p></div><div class="mpl">'+D.map(function(d,i){return '<a data-j="'+i+'"><i>'+(i+1)+'</i>'+e2(P.it[i].n)+'</a>';}).join('')+'</div>'+D.map(function(d,i){var t=P.it[i];
  return '<section class="it" id="eqs-'+i+'"><div class="it-h"><span class="i"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'+IC[d.ic]+'</svg></span><div><h2 class="it-n ser"><span class="no">'+(i+1)+'</span>'+e2(t.n)+'</h2><div class="it-m">'+e2(t.m)+'</div></div></div>'
   +(d.g?'<div class="dg">'+d.g+'<p class="dg-t">'+e2(U[3])+'</p></div>':'')
   +(t.lg.length?'<ul class="leg">'+t.lg.map(function(p,j){return '<li><i>'+(j+1)+'</i><span><b>'+e2(p[0])+'</b>　'+e2(p[1])+'</span></li>';}).join("")+'</ul>':'')
   +'<div class="sub ser">'+e2(t.st)+'</div><ol>'+t.s.map(function(x){return '<li>'+K(x)+'</li>';}).join("")+'</ol>'
   +(t.fq.length?'<div class="sub ser">'+e2(U[4])+'</div><ul class="leg">'+t.fq.map(function(p){return '<li><i>?</i><span><b>'+e2(p[0])+'</b>　'+K(p[1])+'</span></li>';}).join("")+'</ul>':'')
   +(t.c?'<div class="nt"><b>'+e2(U[5])+'</b>'+e2(t.c)+'</div>':'')+'<p class="src">'+e2(t.src)+(d.u?'（<a href="'+d.u+'" target="_blank" rel="noopener">'+e2(U[6])+'</a>）':'')+'</p></section>';}).join("")
  +'<div class="help">'+e2(U[7])+'<br><button type="button" id="eqx-msg">'+e2(U[8])+'</button></div></div>';
  ov(U[0],h);Array.prototype.forEach.call(document.querySelectorAll(".eqx .mpl a"),function(a){a.onclick=function(){var s=document.getElementById("eqs-"+a.getAttribute("data-j"));if(s)s.scrollIntoView({behavior:"smooth",block:"start"});};});var mb=document.getElementById("eqx-msg");if(mb)mb.onclick=function(){try{ovClose();}catch(e){}var tx=document.getElementById("tx");if(tx){tx.scrollIntoView({behavior:"smooth",block:"center"});setTimeout(function(){tx.focus();},400);}};}
window.eqOpen=eqOpen;
var EQ_ON=false;/* 作り込み中: URLに ?test=1 を付けたときだけ表示 */
try{google.script.url.getLocation(function(l){if(l&&l.parameter&&l.parameter.test==="1"){EQ_ON=true;try{ui();}catch(e){}}});}catch(e){}
var _u=ui;ui=function(){_u.apply(this,arguments);if(!EQ_ON)return;try{var f=document.querySelector(".qk-feat");if(!f)return;var old=f.querySelector('[data-i="eq"]');var lab=pack().ui[0];if(old){var l0=old.querySelector(".ql");if(l0&&l0.textContent!==lab)l0.textContent=lab;return;}var s=f.querySelector("button.qk-ab");if(!s)return;var b=s.cloneNode(true);b.setAttribute("data-i","eq");b.removeAttribute("data-x");var l=b.querySelector(".ql");if(l)l.textContent=lab;b.addEventListener("click",function(e){e.stopPropagation();e.preventDefault();eqOpen();},true);f.appendChild(b);}catch(e){}};
try{ui();}catch(e){}
}catch(e){}})();
