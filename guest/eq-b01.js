/* 迎賓館(b01) 設備の使い方(檜の間サンプルと同じ形: 操作パネルの図＋番号) */
(function(){try{if(typeof B==="undefined"||B!=="b01")return;
function N(x,y,n){return '<circle cx="'+x+'" cy="'+y+'" r="8" fill="#b08d57"/><text x="'+x+'" y="'+(y+3.5)+'" font-size="9.5" text-anchor="middle" fill="#fff" font-weight="700">'+n+'</text>';}
function T(x,y,s,sz,c,w){return '<text x="'+x+'" y="'+y+'" font-size="'+(sz||9)+'" text-anchor="middle" fill="'+(c||"#222")+'"'+(w?' font-weight="700"':'')+' font-family="Noto Sans JP,sans-serif">'+s+'</text>';}
function R(x,y,w,h,r,f,s){return '<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+(r||4)+'" fill="'+(f||"#fff")+'" stroke="'+(s||"#bbb")+'"/>';}
function SV(h,b){return '<svg viewBox="0 0 400 '+h+'" xmlns="http://www.w3.org/2000/svg">'+b+'</svg>';}
/* 1 浴室リモコン NORITZ RC-B001S */
var g1=SV(200,R(10,8,380,184,10,"#fbfbf8","#cfcac0")
 +R(22,20,86,30,4)+T(65,39,"⤳ 優先",10)+N(22,20,8)
 +R(22,54,86,30,4)+T(65,73,"たし湯",10)+R(22,88,86,30,4)+T(65,107,"たし水",10)+N(108,70,7)
 +R(22,122,42,30,4)+T(43,141,"音量",9)+R(66,122,42,30,4)+T(87,141,"時計",9)
 +R(116,20,168,132,6,"#1c1f26","#1c1f26")+T(200,40,"88 88",16,"#3a3f4a")
 +T(150,78,"給湯",9,"#ddd")+T(200,78,"湯量",9,"#ddd")+T(250,78,"ふろ",9,"#ddd")
 +T(150,104,"△",13,"#eee")+T(150,138,"▽",13,"#eee")+T(200,104,"△",13,"#eee")+T(200,138,"▽",13,"#eee")+T(250,104,"△",13,"#eee")+T(250,138,"▽",13,"#eee")
 +N(150,64,3)+N(200,64,4)+N(250,64,5)
 +R(292,20,86,30,4)+T(335,39,"呼出",10)+N(378,20,9)
 +R(292,54,86,30,4)+T(335,73,"追いだき",10)+N(378,54,6)
 +R(292,88,86,30,4)+T(335,107,"ふろ自動",10)+N(378,88,2)
 +R(292,122,42,30,4)+T(313,137,"運転",9)+'<circle cx="303" cy="128" r="3" fill="#f2c94c"/>'+N(292,122,1)
 +R(336,122,42,30,4,"#f2f2ee")+T(357,141,"RC-B001S",6.5,"#666")
 +T(200,180,"浴室の壁のリモコン",9,"#888"));
/* 2 洗面所リモコン NORITZ RC-9008M */
var g2=SV(210,'<rect x="20" y="10" width="360" height="190" rx="10" fill="#fbfbf8" stroke="#cfcac0"/><circle cx="80" cy="50" r="24" fill="#fff" stroke="#bbb"/>'+T(80,48,"運転",11)+T(80,61,"入/切",9)+N(56,28,1)+'<circle cx="108" cy="30" r="4" fill="#5bd35b"/><circle cx="150" cy="50" r="24" fill="#fff" stroke="#bbb"/>'+T(150,48,"運転",11)+T(150,61,"予約",9)+'<circle cx="220" cy="50" r="24" fill="#fff" stroke="#bbb"/>'+T(220,48,"ブザー",11)+T(220,61,"停止",9)
 +'<rect x="45" y="86" width="310" height="40" rx="4" fill="#9fd6ea"/><text x="55" y="101" font-size="9" fill="#123">設定温度</text><text x="60" y="122" font-size="22" font-weight="700" fill="#123" font-family="monospace">45℃</text><rect x="300" y="108" width="34" height="14" fill="#2a4a5a"/>'+T(317,119,"優先",9,"#cfe")+N(45,80,2)
 +'<rect x="45" y="138" width="310" height="54" rx="6" fill="#ecebe6" stroke="#cfcac0"/>'+T(200,149,"（下のふたを開けた中）",8,"#888")
 +R(55,154,40,16,8)+T(75,165.5,"メニュー",8.5)+R(55,172,40,16,8)+T(75,183.5,"もどる",8.5)+R(104,152,34,38,10)+T(121,166,"▲",9)+T(121,186,"▼",9)+N(138,152,3)
 +R(150,154,40,16,8)+T(170,165.5,"優先",8.5)+N(190,154,4)+R(150,172,40,16,8)+T(170,183.5,"決定",8.5)+R(204,154,46,16,8)+T(227,165.5,"モニター",8.5)+R(204,172,46,16,8)+T(227,183.5,"ロック",8.5)+N(250,172,5));
/* 4 トイレ LIXIL DV-G316 壁リモコン */
function tb(x,y,w,h,a,b){return R(x,y,w,h,3)+T(x+w/2,y+(b?h/2-1:h/2+3.5),a,8.5)+(b?T(x+w/2,y+h/2+10,b,7.5,"#555"):"");}
var g4=SV(150,R(6,20,388,104,6,"#fbfbf8","#cfcac0")
 +tb(12,28,40,40,"便フタ","開/閉")+tb(12,72,40,40,"便座","開/閉")+N(32,20,2)
 +tb(56,28,32,84,"流す","大")+tb(92,28,32,84,"流す","小")+N(90,20,1)
 +R(128,36,62,40,3,"#cfd4c8","#9aa")+T(159,60,"11:46",11,"#333")
 +tb(194,28,24,84,"止","■")+N(206,20,3)
 +tb(220,28,30,84,"おしり","")+tb(252,28,30,84,"マイルド","")+N(251,20,4)+tb(284,28,26,84,"ビデ","")+N(297,20,5)
 +tb(312,28,26,40,"強さ","＋")+tb(312,72,26,40,"強さ","－")+N(325,20,6)
 +tb(340,28,24,40,"位置","前")+tb(340,72,24,40,"位置","後")+N(352,132,7)
 +tb(366,28,24,40,"泡","")+tb(366,72,24,40,"乾燥","")+N(378,20,8)
 +T(200,146,"トイレットペーパーの上の壁のリモコン",9,"#888"));
/* 5 洗濯乾燥機 NA-LX113B 操作部(右側) */
var g5=SV(150,R(6,14,388,122,8,"#fbfbf8","#cfcac0")
 +T(70,40,"おまかせ",9,"#555")+T(70,56,"わたし流",9,"#555")+T(70,72,"毛布",9,"#555")+T(70,88,"ナイト",9,"#555")
 +T(150,72,"● 洗濯",9.5,"#333")+T(150,88,"● 乾燥",9.5,"#333")
 +R(30,104,46,22,6)+T(53,119,"∨",10)+R(78,104,46,22,6)+T(101,119,"∧",10)+N(77,100,3)+T(77,134,"コース選択",7.5,"#777")
 +R(130,104,52,22,6)+T(156,119,"洗乾切換",9)+N(182,100,4)
 +R(250,46,60,46,8)+T(280,66,"スタート",9.5)+T(280,80,"一時停止",9.5)+N(250,40,2)
 +R(322,46,52,46,8)+'<circle cx="348" cy="69" r="9" fill="none" stroke="#333" stroke-width="1.5"/><line x1="348" y1="62" x2="348" y2="70" stroke="#333" stroke-width="1.5"/>'+N(374,40,1)
 +T(310,30,"■ ECONAVI",8,"#777"));
/* 6 電子レンジ NE-S370F ダイヤル */
var g6=SV(170,R(110,8,180,154,10,"#fbfbf8","#cfcac0")
 +T(200,24,"時間",10,"#222",1)+'<circle cx="200" cy="62" r="30" fill="#fff" stroke="#333" stroke-width="5"/><rect x="194" y="40" width="12" height="44" rx="6" fill="#eee" stroke="#999"/>'+T(170,36,"0",8)+T(236,62,"2",8)+T(200,102,"5",8)+T(160,72,"10",8)+N(244,36,2)
 +'<circle cx="200" cy="130" r="18" fill="#fff" stroke="#999"/><rect x="195" y="116" width="10" height="28" rx="5" fill="#eee" stroke="#999"/>'+T(148,124,"解凍170W",7.5)+T(148,142,"100W",7.5)+T(244,108,"300W",7.5)+T(254,124,"500W",7.5)+T(256,142,"750W",7.5)+N(162,108,1));
/* 7 石油ファンヒーター CORONA FH-G3225Y */
var g7=SV(150,R(4,16,392,100,22,"#1e2128","#1e2128")
 +'<circle cx="40" cy="62" r="20" fill="#2b2f38" stroke="#666"/>'+T(40,66,"秒速",10,"#fff")+N(40,34,4)
 +'<circle cx="92" cy="62" r="20" fill="#2b2f38" stroke="#666"/>'+T(92,60,"入",9,"#fff")+T(92,71,"タイマー",7.5,"#fff")
 +'<circle cx="144" cy="62" r="20" fill="#2b2f38" stroke="#666"/>'+T(144,60,"表示",8.5,"#fff")+T(144,71,"切換",8.5,"#fff")+N(144,34,5)
 +'<rect x="176" y="44" width="70" height="36" rx="4" fill="#c9cfc4"/>'+T(211,67,"7:47",13,"#333")+T(211,38,"設定温度 室内温度",8,"#ddd")
 +R(254,38,32,24,8,"#2b2f38","#666")+T(270,54,"＋",11,"#fff")+R(254,66,32,24,8,"#2b2f38","#666")+T(270,82,"－",11,"#fff")+N(270,28,2)+T(270,106,"チャイルドロック",7.5,"#ddd")+N(306,104,6)
 +'<circle cx="318" cy="62" r="20" fill="#2b2f38" stroke="#666"/>'+T(318,60,"延長",10,"#fff")+T(318,71,"切タイマー",6.5,"#fff")+N(318,34,3)
 +'<circle cx="368" cy="62" r="22" fill="#2b2f38" stroke="#d9473b" stroke-width="2.5"/>'+T(368,60,"運転",10,"#fff",1)+T(368,72,"入/切",7.5,"#fff")+N(368,30,1));
/* 8 エアコン 壁のリモコン(ダイキン BRC1G系と同じ画面) */
var g8=SV(240,R(60,6,280,228,10,"#f7f7f5","#cfcac0")
 +R(150,14,100,30,4,"#fff","#bbb")+'<rect x="194" y="20" width="12" height="3" rx="1.5" fill="#333"/><circle cx="200" cy="33" r="6" fill="none" stroke="#999"/>'+N(150,14,1)
 +R(150,52,100,130,4,"#cfe0d6","#999")+T(200,64,"15:12",8,"#333")+T(180,84,"暖房",12,"#222",1)+T(222,84,"自動",8,"#333")
 +T(168,118,"設定",7,"#333")+T(168,127,"温度",7,"#333")+T(210,126,"22℃",22,"#222",1)
 +R(154,160,23,16,1,"#333","#333")+T(165.5,171,"温度",7,"#fff")+T(189,171,"ﾓｰﾄﾞ",7,"#333")+T(212,171,"風量",7,"#333")+T(235,171,"風向",7,"#333")+N(250,168,4)
 +R(262,60,58,48,4)+T(291,90,"∧",16,"#666")+R(262,112,58,48,4)+T(291,142,"∨",16,"#666")+N(320,60,2)
 +R(150,190,48,36,4)+T(174,214,"＜",14,"#666")+R(202,190,48,36,4)+T(226,214,"＞",14,"#666")+N(150,190,3)
 +R(72,90,64,22,6)+T(104,105,"Air conditioner",7)+T(104,128,"空调",9));
/* 9 床暖房 スリーエステクノ SCT-800 */
function fb(x,y,w,c,lb,tc){return R(x,y,w,26,5,c||"#26282c",c||"#26282c")+(lb?T(x+w/2,y+17,lb,9,tc||"#fff"):"");}
var g9=SV(220,R(10,6,380,208,8,"#e9e9e6","#bbb")
 +R(30,14,340,64,3,"#c4c7b8","#888")+R(40,36,18,18,2,"#333","#333")+T(49,49,"A",9,"#fff")+R(60,36,18,18,2,"#333","#333")+T(69,49,"B",9,"#fff")
 +T(250,32,"現在時刻",8,"#333")+T(250,62,"15:31",22,"#222")+T(200,74,"0・2・4・6・8・10・12・14・16・18・20・22・0",7,"#333")
 +T(140,96,"",8)+fb(70,102,40,"","▼")+fb(116,102,40,"","▲")+N(70,128,3)
 +T(182,98,"温度設定",8,"#333")+fb(162,102,40)+N(162,128,3)+T(228,98,"時計",8,"#333")+fb(208,102,40)+T(274,98,"セット",8,"#333")+fb(254,102,40)+T(320,98,"クリア",8,"#333")+fb(300,102,40)
 +T(70,150,"入/切",9,"#333")+R(46,156,48,40,5,"#f08a24","#d06a10")+'<rect x="100" y="152" width="8" height="5" fill="#999"/>'+N(46,156,1)
 +T(130,150,"A",9,"#333")+T(186,150,"B",9,"#333")+R(130,156,56,40,5,"#26282c","#26282c")+T(158,181,"切替",10,"#fff")+N(186,196,2)
 +T(240,150,"かんたん",8.5,"#333")+R(216,156,48,40,5,"#26282c","#26282c")+T(318,150,"タイマー",8.5,"#333")+R(294,156,48,40,5,"#26282c","#26282c")+N(279,196,4)
 +T(200,210,"Three S TECHNO SCT-800（ふたを開けた中）",8,"#888"));
/* 10 外のお風呂 お湯・水のバルブ(湯船の横のふたの中) */
function lv(x,open){var b='<rect x="'+(x-70)+'" y="40" width="140" height="22" rx="4" fill="#6b5a4e"/><rect x="'+(x-16)+'" y="36" width="32" height="30" rx="4" fill="#c9a24a"/>';
 b+=open?'<rect x="'+(x-50)+'" y="44" width="70" height="12" rx="3" fill="#eee" stroke="#999"/><rect x="'+(x-62)+'" y="45" width="16" height="10" rx="4" fill="#2f86c5"/>':'<rect x="'+(x-6)+'" y="6" width="12" height="80" rx="3" fill="#eee" stroke="#999"/><rect x="'+(x-5)+'" y="2" width="10" height="16" rx="4" fill="#2f86c5"/><rect x="'+(x-5)+'" y="74" width="10" height="16" rx="4" fill="#2f86c5"/>';
 return b+'<circle cx="'+x+'" cy="51" r="5" fill="#bbb"/>';}
var g10='<img src="https://www.meihodo.com/images/guest/ob-valve2.webp" alt="" style="width:100%;border-radius:10px;display:block;margin-bottom:10px">'+SV(118,R(10,0,185,112,8,"#fbfbf8","#cfcac0")+R(205,0,185,112,8,"#fbfbf8","#cfcac0")+lv(102,0)+lv(297,1)+T(150,106,"✕",13,"#a33a2a",1)+T(345,106,"✓",14,"#2e7d4f",1)+N(24,14,3)+N(219,14,4)+T(118,106,"STOP",8,"#a33a2a",1)+T(312,106,"OPEN",8,"#2e7d4f",1));
var IC={ac:'<rect x="3" y="5" width="18" height="8" rx="2"/><path d="M6 10h12M8 16v3M12 16v4M16 16v3"/>',floor:'<path d="M3 19h18"/><path d="M6 15c1.5-1.5 1.5-3 0-4.5S4.5 7.5 6 6M12 15c1.5-1.5 1.5-3 0-4.5S10.5 7.5 12 6M18 15c1.5-1.5 1.5-3 0-4.5S16.5 7.5 18 6"/>',heat:'<path d="M12 3c3 4 5 6 5 10a5 5 0 01-10 0c0-2 1-3 2-4 0 2 1 3 2 3 0-3-1-5 1-9z"/>',drop:'<path d="M12 3s6 7 6 11a6 6 0 01-12 0c0-4 6-11 6-11z"/>',bath:'<path d="M4 12h16v3a4 4 0 01-4 4H8a4 4 0 01-4-4z"/><path d="M6 12V6a2 2 0 014 0"/>',wc:'<path d="M7 4h7v8H7z"/><path d="M5 12h14a6 6 0 01-6 6h-2a6 6 0 01-6-6z"/><path d="M9 18v2h6v-2"/>',wash:'<rect x="5" y="3" width="14" height="18" rx="2"/><circle cx="12" cy="13" r="4.5"/><path d="M8 6h2"/>',mw:'<rect x="3" y="6" width="18" height="12" rx="2"/><rect x="5.5" y="8.5" width="9" height="7" rx="1"/><path d="M17.5 9v.01M17.5 12v.01"/>'};
/* 文: «ボタン» はボタンの札で表示 */
var D=[
{ic:"drop",g:g1,u:"",
 ja:{n:"お風呂・シャワー（浴室のリモコン）",m:"ノーリツ RC-B001S ・ 浴室の壁のリモコン",
  lg:[["運転","ランプが点いていれば、お湯が使えます"],["ふろ自動","浴槽に自動でお湯をはり、たまると音声で知らせます"],["給湯 ▲▼","シャワー・蛇口のお湯の温度"],["湯量 ▲▼","浴槽にためるお湯の量"],["ふろ ▲▼","浴槽のお湯の温度"],["追いだき","浴槽のお湯を温め直す"],["たし湯／たし水","お湯を足す／ぬるくする"],["優先","温度が変えられないときに押す"],["呼出","もう一つのリモコンを鳴らすだけで、スタッフにはつながりません"]],
  st:"お風呂をためる",s:["ランプが消えていたら «運転» を押します。","«ふろ自動» を押すと、浴槽にお湯がたまります。たまると音声でお知らせします。","ぬるいときは «追いだき»、お湯を足すときは «たし湯»、熱いときは «たし水»。"],
  fq:[["温度が変えられない","«優先» を押してから ▲▼ を押してください。"],["お湯が出ない","浴室と洗面所の両方のリモコンで «運転» のランプが点いているか確かめてください。"],["画面に数字のエラーが出た","スタッフへお知らせください。"]],
  c:"やけど防止のため、シャワー・入浴の前に必ず手でお湯の温度を確かめてください。だれかがシャワーを使っている間は、温度や「優先」を変えたり、運転を切ったりしないでください。",
  src:"出典：ノーリツ 給湯機器リモコン RC-B001 取扱説明書の操作、リモコンの表示面。"},
 en:{n:"Bath & shower (bathroom remote)",m:"NORITZ RC-B001S ・ bathroom wall remote",
  lg:[["運転 (Power)","Hot water is ready when the lamp is on"],["ふろ自動 (Auto bath)","Fills the tub automatically and announces when it is full"],["給湯 ▲▼","Shower and tap temperature"],["湯量 ▲▼","Amount of water in the tub"],["ふろ ▲▼","Bath water temperature"],["追いだき (Reheat)","Reheats the water in the tub"],["たし湯 / たし水","Add hot water / add cold water"],["優先 (Priority)","Press when the temperature will not change"],["呼出 (Call)","Only rings the other remote; it does not reach our staff"]],
  st:"Filling the bath",s:["If the lamp is off, press «運転».","Press «ふろ自動». The tub fills and a voice tells you when it is ready.","If it is lukewarm press «追いだき»; to add hot water press «たし湯»; if too hot press «たし水»."],
  fq:[["The temperature will not change","Press «優先» first, then ▲▼."],["No hot water","Check that the «運転» lamp is on on both the bathroom and washbasin remotes."],["An error number appears","Please send our staff a message."]],
  c:"To avoid burns, always check the water with your hand before showering or bathing. While someone is showering, do not change the temperature or “優先”, or switch the power off.",
  src:"Source: NORITZ remote RC-B001 instructions and the remote panel."},
 zh:{n:"泡澡・淋浴（浴室遥控器）",m:"能率 NORITZ RC-B001S ・ 浴室墙上的遥控器",
  lg:[["運転（电源）","指示灯亮着即可使用热水"],["ふろ自動（自动放水）","自动往浴缸放水，放满后语音提示"],["給湯 ▲▼","淋浴和水龙头的水温"],["湯量 ▲▼","浴缸的放水量"],["ふろ ▲▼","浴缸的水温"],["追いだき（追加加热）","重新加热浴缸里的水"],["たし湯／たし水","加热水／加冷水"],["優先（优先）","无法调节温度时按"],["呼出（呼叫）","只会让另一台遥控器响铃，无法联系工作人员"]],
  st:"放洗澡水",s:["指示灯熄灭时，请按 «運転»。","按 «ふろ自動»，浴缸会自动放水，放满后语音提示。","水温不够按 «追いだき»，要加热水按 «たし湯»，太烫按 «たし水»。"],
  fq:[["无法调节温度","请先按 «優先»，再按 ▲▼。"],["没有热水","请确认浴室和洗脸台两台遥控器的 «運転» 指示灯都亮着。"],["画面显示错误数字","请告知工作人员。"]],
  c:"为防止烫伤，淋浴或泡澡前请务必用手确认水温。有人淋浴时，请勿更改温度或“優先”，也不要关闭电源。",
  src:"出处：能率 RC-B001 遥控器使用说明、遥控器面板。"}},
{ic:"drop",g:g2,u:"",
 ja:{n:"お湯（洗面所のリモコン）",m:"ノーリツ RC-9008M ・ 洗面所の壁のリモコン",
  lg:[["運転 入/切","緑のランプが点いていれば、お湯が出ます"],["画面の数字","いまのお湯の温度"],["▲ ▼（ふたの中）","温度を変える"],["優先（ふたの中）","画面に「優先」と出ていないときに押す"],["ロック（2秒押し）","ボタンが効かないときは、ロックがかかっています"]],
  st:"お湯を使う",s:["緑のランプが消えていたら «運転 入/切» を押します。","蛇口やシャワーを開けると、画面の温度のお湯が出ます。","温度を変えるときは、下のふたを開けて «▲» «▼»。変わらないときは «優先» を押します。"],
  fq:[["ボタンを押しても反応しない","ロックがかかっています。«ロック» を約2秒押すと外れます。"],["画面に数字のエラーが出た","スタッフへお知らせください。"]],
  c:"この給湯器は高い温度のお湯も出せます。使う前に、必ず手で温度を確かめてください。だれかがシャワーを使っている間は、温度や「優先」を変えたり、運転を切ったりしないでください。",
  src:"出典：ノーリツ 給湯器の取扱説明書（優先・安全上の注意）、リモコンの表示面。"},
 en:{n:"Hot water (washbasin remote)",m:"NORITZ RC-9008M ・ washbasin wall remote",
  lg:[["運転 入/切 (Power)","Hot water flows when the green lamp is on"],["Number on the screen","Current water temperature"],["▲ ▼ (under the cover)","Change the temperature"],["優先 (under the cover)","Press if “優先” is not shown on the screen"],["ロック (hold 2 s)","If the buttons do not respond, the lock is on"]],
  st:"Using hot water",s:["If the green lamp is off, press «運転 入/切».","Open a tap or the shower; water comes out at the temperature shown.","To change it, open the lower cover and press «▲» «▼». If it does not change, press «優先»."],
  fq:[["The buttons do not respond","The lock is on. Hold «ロック» for about 2 seconds to release it."],["An error number appears","Please send our staff a message."]],
  c:"This water heater can supply very hot water. Always check the temperature with your hand first. While someone is showering, do not change the temperature or “優先”, or switch the power off.",
  src:"Source: NORITZ water-heater instructions (priority, safety) and the remote panel."},
 zh:{n:"热水（洗脸台遥控器）",m:"能率 NORITZ RC-9008M ・ 洗脸台墙上的遥控器",
  lg:[["運転 入/切（电源）","绿灯亮着即有热水"],["画面上的数字","当前的热水温度"],["▲ ▼（盖子里）","调节温度"],["優先（盖子里）","画面没显示“優先”时按"],["ロック（按2秒）","按键没反应时，说明已上锁"]],
  st:"使用热水",s:["绿灯熄灭时，请按 «運転 入/切»。","打开水龙头或淋浴，即流出画面所示温度的热水。","调节温度请打开下方盖子按 «▲» «▼»；调不了时请按 «優先»。"],
  fq:[["按键没反应","已上锁。按住 «ロック» 约2秒即可解锁。"],["画面显示错误数字","请告知工作人员。"]],
  c:"本热水器可供应高温热水。使用前请务必用手确认水温。有人淋浴时，请勿更改温度或“優先”，也不要关闭电源。",
  src:"出处：能率热水器使用说明（优先・安全注意）、遥控器面板。"}},
{ic:"bath",g:"",u:"",
 ja:{n:"ジェットバス",m:"LIXIL 浴槽（ジェット付き）",lg:[],
  st:"ジェットを使う",s:["浴槽にお湯をはってから使います。","ジェットの入・切は、浴槽の上の黒いリモコンで行います。使い方がわからないときは、スタッフへお知らせください。"],
  fq:[],c:"ジェットの吸込口に、髪の毛や体を近づけないでください。安全カバーがゆるんでいる・外れているときは使わないでください。お子さまだけでは使わせないでください。",
  src:"出典：浴槽に貼られたLIXILの注意ラベル。"},
 en:{n:"Jet bath",m:"LIXIL bathtub with jets",lg:[],
  st:"Using the jets",s:["Fill the tub with hot water first.","Turn the jets on and off with the black remote above the tub. If you are unsure, please message our staff."],
  fq:[],c:"Keep hair and body away from the suction inlet. Do not use the jets if a safety cover is loose or missing. Do not let children use them alone.",
  src:"Source: LIXIL warning label on the bathtub."},
 zh:{n:"按摩浴缸",m:"LIXIL 浴缸（带按摩喷流）",lg:[],
  st:"使用喷流",s:["请先在浴缸里放好热水。","喷流的开关请用浴缸上方的黑色遥控器操作。不清楚时请告知工作人员。"],
  fq:[],c:"请勿让头发或身体靠近喷流的吸水口。安全盖松动或脱落时请勿使用。请勿让儿童单独使用。",
  src:"出处：浴缸上LIXIL的注意标签。"}},
{ic:"wc",g:g4,u:"https://www.lixil.co.jp/support/manual/toiletroom/satis_g3/",
 ja:{n:"トイレ",m:"LIXIL サティスGタイプ DV-G316 ・ 壁のリモコン",
  lg:[["流す 大／小","水を流す（立ち上がると自動でも流れます）"],["便フタ・便座 開/閉","フタ・便座を開け閉めする（近づくと自動で開きます）"],["止","洗浄を止める"],["おしり／マイルド","おしりの洗浄（マイルドはやさしく）"],["ビデ","ビデの洗浄"],["洗浄強さ ＋－","水の強さ"],["洗浄位置 前／後","洗う位置"],["泡／乾燥","便器に泡のクッション／温風で乾かす"]],
  st:"使う",s:["近づくと便フタが自動で開きます。立って使うときは «便座 開/閉»。","洗浄は «おしり» «マイルド» «ビデ»、止めるときは «止»。","立ち上がると自動で流れます。流れないときは «流す 大» か «流す 小»。"],
  fq:[["自動で流れない","«流す 大» または «流す 小» を押してください。"],["フタが開かない","«便フタ 開/閉» を押してください。"]],
  c:"トイレットペーパー以外のものは流さないでください。",
  src:"出典：LIXIL サティスG WEB取扱説明書、リモコンの表示面。"},
 en:{n:"Toilet",m:"LIXIL SATIS G DV-G316 ・ wall remote",
  lg:[["流す 大 / 小","Full / half flush (also flushes automatically when you stand up)"],["便フタ・便座 開/閉","Open or close the lid / seat (the lid opens automatically as you approach)"],["止 (Stop)","Stop washing"],["おしり / マイルド","Rear wash (マイルド is gentler)"],["ビデ","Bidet"],["洗浄強さ ＋－","Water pressure"],["洗浄位置 前 / 後","Nozzle position"],["泡 / 乾燥","Foam cushion in the bowl / warm-air dryer"]],
  st:"Using the toilet",s:["The lid opens automatically. To stand, press «便座 開/閉».","Wash with «おしり», «マイルド» or «ビデ»; press «止» to stop.","It flushes when you stand up. If not, press «流す 大» or «流す 小»."],
  fq:[["It does not flush automatically","Press «流す 大» or «流す 小»."],["The lid does not open","Press «便フタ 開/閉»."]],
  c:"Please flush nothing but toilet paper.",
  src:"Source: LIXIL SATIS G web manual and the remote panel."},
 zh:{n:"卫生间",m:"LIXIL SATIS G DV-G316 ・ 墙面遥控器",
  lg:[["流す 大／小","大冲／小冲（起身后也会自动冲水）"],["便フタ・便座 開/閉","开关马桶盖／座圈（靠近时盖子自动打开）"],["止","停止清洗"],["おしり／マイルド","臀部清洗（マイルド为柔和）"],["ビデ","女性清洗"],["洗浄強さ ＋－","水压"],["洗浄位置 前／後","清洗位置"],["泡／乾燥","马桶内泡沫垫／暖风烘干"]],
  st:"使用方法",s:["靠近时马桶盖自动打开。站立使用请按 «便座 開/閉»。","清洗按 «おしり» «マイルド» «ビデ»，停止按 «止»。","起身后自动冲水。未冲水时请按 «流す 大» 或 «流す 小»。"],
  fq:[["没有自动冲水","请按 «流す 大» 或 «流す 小»。"],["盖子不打开","请按 «便フタ 開/閉»。"]],
  c:"除卫生纸外，请勿冲入其他物品。",
  src:"出处：LIXIL SATIS G 网页版使用说明书、遥控器面板。"}},
{ic:"wash",g:g5,u:"",
 ja:{n:"洗濯乾燥機",m:"パナソニック NA-LX113B ・ 本体右上の操作部",
  lg:[["電源","電源を入れる・切る"],["スタート／一時停止","洗濯を始める・途中で止める"],["∨ ∧（コース選択）","コースを選ぶ（ふだんは「おまかせ」のまま）"],["洗乾切換","「洗濯」「乾燥」のランプで、洗濯だけ・洗濯から乾燥まで・乾燥だけを選ぶ"]],
  st:"洗濯する",s:["«電源» を押します。","ドアを開け、ドラムの奥に備え付けの洗剤（ジェルボール）を1個入れてから、洗濯物を入れます。","乾燥までするときは «洗乾切換» で「洗濯」と「乾燥」のランプを両方つけます。","«スタート／一時停止» を押します。"],
  fq:[["ドアが開かない","運転中や乾燥の直後はロックされています。«スタート／一時停止» を押し、ロックが外れるまで少しお待ちください。"],["画面に「H」や「U」と数字が出て止まった","スタッフへお知らせください。"]],
  c:"お子さまをドラムに入れないでください。ウール・革など、乾燥できない表示の衣類は乾燥しないでください。",
  src:"出典：パナソニック ドラム式洗濯乾燥機 NA-LX113B 本体の表示・注意ラベル。"},
 en:{n:"Washer-dryer",m:"Panasonic NA-LX113B ・ control panel, top right",
  lg:[["Power (①)","Switch on / off"],["スタート／一時停止","Start / pause"],["∨ ∧ (Course)","Choose a course (normally leave it on “おまかせ”, Auto)"],["洗乾切換 (Wash/Dry)","Use the “洗濯” (Wash) and “乾燥” (Dry) lamps to choose wash only, wash + dry, or dry only"]],
  st:"Doing laundry",s:["Press the power button «①».","Open the door, put one detergent capsule (provided) at the back of the drum, then add your laundry.","To wash and dry, press «洗乾切換» until both the “洗濯” and “乾燥” lamps are on.","Press «スタート／一時停止»."],
  fq:[["The door will not open","It is locked during a cycle and right after drying. Press «スタート／一時停止» and wait a moment for it to unlock."],["“H” or “U” and a number appears","Please send our staff a message."]],
  c:"Never let children climb into the drum. Do not tumble-dry wool, leather or items labelled not to be dried.",
  src:"Source: Panasonic NA-LX113B panel and warning labels."},
 zh:{n:"洗衣烘干机",m:"松下 Panasonic NA-LX113B ・ 机身右上方的操作区",
  lg:[["电源（①）","开机・关机"],["スタート／一時停止","开始・暂停"],["∨ ∧（程序选择）","选择程序（平时保持“おまかせ”自动即可）"],["洗乾切換（洗/烘切换）","用“洗濯”（洗）“乾燥”（烘）指示灯选择只洗、洗+烘、只烘"]],
  st:"洗衣",s:["按电源键 «①»。","打开机门，先在滚筒里侧放入1颗备用洗衣凝珠，再放入衣物。","需要烘干时，按 «洗乾切換» 使“洗濯”和“乾燥”指示灯都亮起。","按 «スタート／一時停止»。"],
  fq:[["机门打不开","运转中或刚烘干后机门会上锁。请按 «スタート／一時停止» 并稍等解锁。"],["画面显示“H”或“U”加数字","请告知工作人员。"]],
  c:"请勿让儿童进入滚筒。羊毛、皮革等标示不可烘干的衣物请勿烘干。",
  src:"出处：松下 NA-LX113B 机身标示・注意标签。"}},
{ic:"mw",g:g6,u:"https://panasonic.jp/manualdl/p-db/ne/ne_eh212_s370f_th212_0.pdf",
 ja:{n:"電子レンジ",m:"パナソニック NE-S370F ・ ダイヤル式",
  lg:[["下のダイヤル（出力）","あたため750W・冷凍食品500W・300W・100W・解凍170W"],["上のダイヤル（時間）","回すと加熱が始まり、0に戻ると終わります"]],
  st:"あたためる",s:["食品を入れて、ドアを閉めます。","下のダイヤルで出力を選びます（ふだんは「あたため 750W」）。","上のダイヤルを時間に合わせます。0に戻ると終わります。"],
  fq:[["目安の時間","ごはん1杯 約40秒、牛乳1杯 約1分、お弁当（400g）約1分30秒（本体の表示より）。"],["途中で止めたい","ドアを開けると止まります。"]],
  c:"金属やアルミの容器・アルミホイル、殻付きの卵やゆで卵はあたためないでください。お弁当はふたとラップを外してください。",
  src:"出典：パナソニック「NE-EH212 / NE-S370F / NE-TH212 取扱説明書」"},
 en:{n:"Microwave",m:"Panasonic NE-S370F ・ dial type",
  lg:[["Lower dial (power)","あたため Reheat 750W ・ 冷凍食品 Frozen 500W ・ 300W ・ 100W ・ 解凍 Defrost 170W"],["Upper dial (time)","Turn to start; it stops when it returns to 0"]],
  st:"Heating food",s:["Put the food in and close the door.","Choose the power with the lower dial (normally あたため 750W).","Turn the upper dial to the time. It stops at 0."],
  fq:[["How long?","A bowl of rice about 40 s, a cup of milk about 1 min, a boxed meal (400 g) about 1 min 30 s (from the label on the oven)."],["To stop part way","Open the door."]],
  c:"Do not heat metal or aluminium containers, foil, or eggs in their shells (including boiled eggs). Remove lids and plastic wrap from boxed meals.",
  src:"Source: Panasonic NE-EH212 / NE-S370F / NE-TH212 instructions"},
 zh:{n:"微波炉",m:"松下 Panasonic NE-S370F ・ 旋钮式",
  lg:[["下方旋钮（功率）","あたため加热750W・冷凍食品冷冻食品500W・300W・100W・解凍解冻170W"],["上方旋钮（时间）","转动即开始加热，回到0时结束"]],
  st:"加热",s:["放入食物，关上炉门。","用下方旋钮选择功率（平时用“あたため 750W”）。","转动上方旋钮设定时间，回到0即结束。"],
  fq:[["参考时间","米饭1碗约40秒，牛奶1杯约1分钟，便当（400g）约1分30秒（机身标示）。"],["中途停止","打开炉门即停止。"]],
  c:"请勿加热金属或铝制容器、铝箔，以及带壳的鸡蛋或煮鸡蛋。便当请取下盖子和保鲜膜。",
  src:"出处：松下 NE-EH212 / NE-S370F / NE-TH212 使用说明书"}},
{ic:"bath",g:g10,u:"",
 ja:{n:"外のお風呂（お湯と水の出し方）",m:"湯船の横の「Hot water is here」のふたの中",
  lg:[["奥の赤いパイプ","お湯"],["手前の黒いパイプ","水"],["レバーがパイプと直角（下の図の左）","止まっている"],["レバーがパイプと同じ向き（下の図の右）","出ている"]],
  st:"お湯をためる",s:["湯船の栓を閉めます。","湯船の横の「Hot water is here」と書かれたふたを開けます。","奥の赤いパイプ（お湯）のレバーを回して、パイプと同じ向きにします。お湯が出ます。","熱いときは、手前の黒いパイプ（水）のレバーも回します。両方の開け具合で温度を調整します。","湯船にお湯がたまったら、レバーを元の向き（パイプと直角）に戻して、お湯と水を止めてください。最後にふたを閉めます。"],
  fq:[["お湯が熱すぎる・ぬるい","水のレバーを開けたり閉めたりして調整してください。"],["お湯が出ない","スタッフへお知らせください。"]],
  c:"出始めのお湯はとても熱いことがあります。入る前に、必ず手で温度を確かめてください。お湯を出したまま離れないでください。湯船からあふれます。",
  src:"鳴鳳堂のご案内（写真は実際のふたの中です）。"},
 en:{n:"Outdoor bath (hot and cold water)",m:"Under the lid marked “Hot water is here” beside the tub",
  lg:[["Red pipe (back)","Hot water"],["Black pipe (front)","Cold water"],["Lever across the pipe (left in the drawing)","Closed"],["Lever along the pipe (right in the drawing)","Open"]],
  st:"Filling the bath",s:["Put the plug in the tub.","Open the lid marked “Hot water is here” beside the tub.","Turn the lever on the red pipe (hot) so it lines up with the pipe. Hot water comes out.","If it is too hot, also turn the lever on the black pipe (cold). Adjust the temperature by how far each is open.","When the tub is full, turn the levers back (across the pipe) to stop the water, then close the lid."],
  fq:[["Too hot / too cool","Open or close the cold-water lever to adjust."],["No hot water comes out","Please message our staff."]],
  c:"The first water can be very hot. Always check the temperature with your hand before getting in. Do not leave the water running unattended; the tub will overflow.",
  src:"Meihodo guide (the photo shows the actual valves under the lid)."},
 zh:{n:"室外浴池（热水与冷水）",m:"浴池旁标有“Hot water is here”的盖子里",
  lg:[["里侧的红色管子","热水"],["外侧的黑色管子","冷水"],["手柄与管子垂直（下图左）","关闭"],["手柄与管子同向（下图右）","打开"]],
  st:"放洗澡水",s:["塞好浴池的塞子。","打开浴池旁标有“Hot water is here”的盖子。","转动里侧红色管子（热水）的手柄，使其与管子同向，热水就会流出。","太烫时，也转动外侧黑色管子（冷水）的手柄，用两边的开合程度调节水温。","浴池放满后，请把手柄转回原来的方向（与管子垂直）关闭热水和冷水，最后盖好盖子。"],
  fq:[["太烫・太凉","请开大或关小冷水手柄来调节。"],["不出热水","请告知工作人员。"]],
  c:"刚流出的热水可能非常烫，入浴前请务必用手确认水温。放水时请勿离开，否则会溢出浴池。",
  src:"鸣凤堂的说明（照片为盖子里的实物）。"}},
{ic:"ac",g:g8,u:"",
 ja:{n:"エアコン",m:"壁の「Air conditioner／空调」のパネル",
  lg:[["運転ボタン（上）","つける・消す。運転中は上の線が点きます"],["∧ ∨","温度・運転の種類・風量・風向を変える"],["＜ ＞","下の「温度・モード・風量・風向」を選ぶ"],["画面の下の段","いま選んでいる項目が黒く反転します"]],
  st:"つける・消す",s:["いちばん上の «運転» を押します。","«∧» «∨» で温度を合わせます（1℃ずつ）。","暖房・冷房を変えるときは «＞» で「モード」を選び、«∧» «∨»。風量・風向も同じように選びます。","消すときは、もう一度 «運転»。"],
  fq:[["しばらく触らないと画面が戻った","10秒ほど操作しないと温度の画面に戻ります。設定はそのまま残っています。"],["「集中管理中」「ロック中」と出て操作できない","スタッフへお知らせください。"],["冷房に切り替えられない","建物の設定で切り替えられないことがあります。スタッフへお知らせください。"]],
  c:"外出するときや窓を開けるときは消してください。",
  src:"出典：ダイキン ワイヤードリモコン取扱説明書（同じ画面の機種）、本体の表示。"},
 en:{n:"Air conditioner",m:"Wall panel marked “Air conditioner / 空调”",
  lg:[["Top button","Turn on / off. The line above lights while running"],["∧ ∨","Change temperature, mode, fan speed or direction"],["＜ ＞","Choose 温度 (temp), モード (mode), 風量 (fan) or 風向 (direction) at the bottom"],["Bottom row of the screen","The selected item is shown in black"]],
  st:"Turning it on and off",s:["Press the top button «運転».","Set the temperature with «∧» «∨» (1°C each).","To switch heating/cooling, press «＞» to select “モード”, then «∧» «∨». Fan speed and direction work the same way.","To turn it off, press the top button again."],
  fq:[["The screen went back by itself","After about 10 seconds without input it returns to the temperature screen. Your settings are kept."],["“集中管理中” or “ロック中” appears and nothing works","Please message our staff."],["I cannot switch to cooling","The building setting may prevent it. Please message our staff."]],
  c:"Please turn it off when you go out or open the windows.",
  src:"Source: Daikin wired remote controller instructions (same screen) and the panel itself."},
 zh:{n:"空调",m:"墙上标有“Air conditioner／空调”的面板",
  lg:[["最上方的按键","打开・关闭。运行时上方的线会亮"],["∧ ∨","调节温度・模式・风量・风向"],["＜ ＞","选择屏幕下方的「温度・模式(モード)・风量・风向」"],["屏幕下方一栏","选中的项目以黑底显示"]],
  st:"开・关",s:["按最上方的 «運転» 键。","用 «∧» «∨» 调节温度（每次1℃）。","切换制暖・制冷时，按 «＞» 选择“モード”，再按 «∧» «∨»。风量・风向也同样操作。","关闭时再按一次最上方的键。"],
  fq:[["屏幕自己返回了","约10秒不操作会返回温度画面，设置会保留。"],["显示“集中管理中”或“ロック中”无法操作","请告知工作人员。"],["无法切换到制冷","可能因建筑设置无法切换，请告知工作人员。"]],
  c:"外出或开窗时请关闭空调。",
  src:"出处：大金 线控器使用说明（相同画面的机型）、面板显示。"}},
{ic:"floor",g:g9,u:"",
 ja:{n:"床暖房",m:"スリーエステクノ SCT-800 ・ 壁のコントローラー（ふたを開けた中）",
  lg:[["入/切（オレンジ）","床暖房をつける・消す。右のランプが点きます"],["切替","暖める場所（A・B）を切り替える"],["温度設定 → ▲ ▼","温度を変える"],["かんたん・タイマー・時計・セット・クリア","時刻やタイマーの設定用です。お客様は操作しなくて大丈夫です"]],
  st:"つける・消す",s:["ふたを開けて、オレンジの «入/切» を押します。右のランプが点きます。","温度を変えるときは «温度設定» を押してから «▲» «▼»。","消すときは、もう一度 «入/切»。"],
  fq:[["つけてもすぐ暖かくならない","床が暖まるまで30分〜1時間ほどかかります。"],["一部だけ暖かい","«切替» で暖める場所（A・B）を選べます。"],["ランプが点かない・暖かくならない","スタッフへお知らせください。"]],
  c:"床の上に長い時間、直接寝転がらないでください（低温やけどのおそれがあります）。厚い敷物やふとんを敷いたままにしないでください。",
  src:"出典：本体の表示面と、同じ形式の床暖房コントローラーの取扱説明書。"},
 en:{n:"Floor heating",m:"Three S TECHNO SCT-800 ・ wall controller (open the cover)",
  lg:[["入/切 (orange)","Turn floor heating on / off. The lamp on the right lights"],["切替 (Switch)","Choose which area (A / B) is heated"],["温度設定 → ▲ ▼","Change the temperature"],["かんたん, タイマー, 時計, セット, クリア","For clock and timer settings. You do not need to use them"]],
  st:"Turning it on and off",s:["Open the cover and press the orange «入/切». The lamp on the right lights.","To change the temperature, press «温度設定», then «▲» «▼».","To turn it off, press «入/切» again."],
  fq:[["It does not get warm right away","The floor takes about 30 minutes to an hour to warm up."],["Only part of the floor is warm","Use «切替» to choose the area (A / B)."],["The lamp does not light / it stays cold","Please message our staff."]],
  c:"Do not lie directly on the heated floor for a long time (risk of low-temperature burns). Do not leave thick rugs or futons spread on it.",
  src:"Source: the controller panel and instructions for floor-heating controllers of the same type."},
 zh:{n:"地暖",m:"Three S TECHNO SCT-800 ・ 墙上的控制器（打开盖子）",
  lg:[["入/切（橙色）","打开・关闭地暖，右侧指示灯会亮"],["切替（切换）","切换加热区域（A・B）"],["温度設定 → ▲ ▼","调节温度"],["かんたん・タイマー・時計・セット・クリア","用于设置时钟和定时，无需操作"]],
  st:"开・关",s:["打开盖子，按橙色的 «入/切»，右侧指示灯会亮。","调节温度时先按 «温度設定»，再按 «▲» «▼»。","关闭时再按一次 «入/切»。"],
  fq:[["打开后没有马上变暖","地板变暖需要约30分钟〜1小时。"],["只有部分地方暖","可用 «切替» 选择加热区域（A・B）。"],["指示灯不亮・一直不暖","请告知工作人员。"]],
  c:"请勿长时间直接躺在地板上（有低温烫伤的风险）。请勿一直铺着厚地毯或被褥。",
  src:"出处：控制器面板，以及同类型地暖控制器的使用说明。"}},
{ic:"heat",g:g7,u:"",
 ja:{n:"石油ファンヒーター",m:"コロナ FH-G3225Y ・ 本体のボタン",
  lg:[["運転 入/切","つける・消す"],["＋ －","温度を1℃ずつ変える"],["延長","自動で消える前に押すと、さらに3時間使える"],["秒速","あらかじめ予熱して、すぐ火がつくようにする"],["表示切換","時計と温度の表示を切り換える"],["チャイルドロック","ボタンが効かないときは、ロックがかかっています"]],
  st:"つける・消す",s:["«運転 入/切» を押します。しばらくすると火がつき、温風が出ます。","«＋» «－» で温度を合わせます。","消すときは、もう一度 «運転 入/切»。"],
  fq:[["しばらくして自動で消えた","消し忘れ防止のため、つけてから3時間で自動で消えます。消える前に «延長» を押すと続けて使えます。消えたあとは、もう一度 «運転 入/切»。"],["ボタンを押しても反応しない","チャイルドロックがかかっています。«＋» と «－» を同時に押すと外れます。"],["給油のマークが出た","灯油が少なくなっています。スタッフへお知らせください。"],["画面に「E」と数字が出て止まった","スタッフへお知らせください。"]],
  c:"灯油を燃やす暖房です。1時間に1〜2回、窓を開けて換気してください。寝るときや外出するときは消してください。前に布や物を置いたり、上で洗濯物を乾かしたりしないでください。",
  src:"出典：コロナ 石油ファンヒーター取扱説明書（同じシリーズの3時間自動消火・延長・チャイルドロック）、本体の表示面。"},
 en:{n:"Kerosene fan heater",m:"CORONA FH-G3225Y ・ buttons on the heater",
  lg:[["運転 入/切 (On/Off)","Turn on / off"],["＋ －","Change the temperature 1°C at a time"],["延長 (Extend)","Press before it turns off to run another 3 hours"],["秒速 (Quick start)","Pre-heats so it lights quickly"],["表示切換 (Display)","Switch between clock and temperature"],["チャイルドロック (Child lock)","If the buttons do not respond, the lock is on"]],
  st:"Turning it on and off",s:["Press «運転 入/切». After a short while it lights and warm air comes out.","Set the temperature with «＋» «－».","To turn it off, press «運転 入/切» again."],
  fq:[["It turned off by itself","For safety it turns off 3 hours after lighting. Press «延長» before then to keep it running. If it has already stopped, press «運転 入/切» again."],["The buttons do not respond","Child lock is on. Press «＋» and «－» together to release it."],["The refuel mark appears","Kerosene is low. Please message our staff."],["“E” and a number appears and it stops","Please message our staff."]],
  c:"This heater burns kerosene. Open a window to air the room once or twice an hour. Turn it off when you sleep or go out. Do not put cloth or other things in front of it or dry laundry on top.",
  src:"Source: CORONA kerosene fan heater instructions (3-hour auto-off, extend, child lock in this series) and the heater panel."},
 zh:{n:"煤油暖风机",m:"CORONA FH-G3225Y ・ 机身按键",
  lg:[["運転 入/切（开/关）","打开・关闭"],["＋ －","每按一次调节1℃"],["延長（延长）","自动熄火前按下，可再用3小时"],["秒速（快速点火）","预热后可快速点火"],["表示切換（显示切换）","切换时钟与温度显示"],["チャイルドロック（童锁）","按键没反应时，说明已上锁"]],
  st:"开・关",s:["按 «運転 入/切»，稍后点火并吹出暖风。","用 «＋» «－» 调节温度。","关闭时再按一次 «運転 入/切»。"],
  fq:[["过一会儿自动熄火了","为防止忘记关闭，点火3小时后会自动熄火。熄火前按 «延長» 可继续使用。已熄火时请再按 «運転 入/切»。"],["按键没反应","已开启童锁。同时按 «＋» 和 «－» 即可解除。"],["出现加油标志","煤油快用完了，请告知工作人员。"],["画面显示“E”加数字并停止","请告知工作人员。"]],
  c:"这是燃烧煤油的暖气。请每小时开窗通风1〜2次。睡觉或外出时请关闭。前方请勿放置布料等物品，也不要在上面晾衣服。",
  src:"出处：CORONA 煤油暖风机使用说明（同系列的3小时自动熄火・延长・童锁）、机身面板。"}}
];
var UI={ja:["設備の使い方","迎賓館にある設備の使い方","メーカーの取扱説明書をもとに、よく使う操作だけをまとめました。わからないときは、スタッフへメッセージでお知らせください。","ボタンの位置","こんなときは","ご注意","メーカーの説明書を見る","ほかにわからないことがあれば、お気軽にスタッフへお知らせください。","スタッフにメッセージ"],
 en:["How to use your room","Equipment in Geihinkan","Based on the manufacturers’ manuals, here are the operations you will use most. If anything is unclear, please send our staff a message.","Button positions","If this happens","Please note","Manufacturer’s manual","If anything else is unclear, please let our staff know.","Message our staff"],
 zh:["设备使用方法","迎宾馆的设备使用方法","根据厂家说明书，整理了常用的操作。如有不明白之处，请给工作人员留言。","按键位置","遇到这些情况","注意","查看厂家说明书","如有其他不明白之处，欢迎随时告知工作人员。","给工作人员留言"]};
function flatItem(o){var a=[o.n,o.m,o.st,o.c,o.src];o.lg.forEach(function(p){a.push(p[0],p[1]);});o.s.forEach(function(x){a.push(x);});o.fq.forEach(function(p){a.push(p[0],p[1]);});return a;}
function fromFlat(o,a,i){var r={n:a[i],m:a[i+1],st:a[i+2],c:a[i+3],src:a[i+4]};i+=5;r.lg=o.lg.map(function(){var p=[a[i],a[i+1]];i+=2;return p;});r.s=o.s.map(function(){return a[i++];});r.fq=o.fq.map(function(){var p=[a[i],a[i+1]];i+=2;return p;});return {r:r,i:i};}
function flat(){var a=UI.ja.slice();D.forEach(function(d){a=a.concat(flatItem(d.ja));});return a;}
function unflat(a){var ui=a.slice(0,UI.ja.length),i=UI.ja.length,it=D.map(function(d){var x=fromFlat(d.ja,a,i);i=x.i;return x.r;});return {ui:ui,it:it};}
var AT={},BUSY={};
function auto(L){if(AT[L]||BUSY[L])return;var src=flat(),ck="mh_eq3_b01_"+L;try{var c=JSON.parse(localStorage.getItem(ck)||"null");if(c&&c.length===src.length){AT[L]=unflat(c);return;}}catch(e){}
  BUSY[L]=1;try{google.script.run.withSuccessHandler(function(a){BUSY[L]=0;if(a&&a.length===src.length){AT[L]=unflat(a);try{localStorage.setItem(ck,JSON.stringify(a));}catch(e){}if(LG===L){var w=document.getElementById("em");if(w&&w.classList.contains("on")&&w.querySelector(".eqx"))eqOpen();try{ui();}catch(e){}}}}).withFailureHandler(function(){BUSY[L]=0;}).guestTr({l:L,t:src});}catch(e){BUSY[L]=0;}}
function pack(){var L=LG;if(UI[L])return {ui:UI[L],it:D.map(function(d){return d[L];})};auto(L);if(AT[L])return AT[L];return {ui:UI.en,it:D.map(function(d){return d.en;})};}
function e2(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c];});}
function K(s){return e2(s).replace(/«([^»]*)»/g,'<span class="k">$1</span>');}
function css(){if(document.getElementById("eqx-css"))return;var s=document.createElement("style");s.id="eqx-css";s.textContent=".eqx{color:#1a1d26;font-family:'Noto Sans JP','Hiragino Sans',sans-serif;padding:4px 0 30px}.eqx .ser{font-family:'Shippori Mincho','Hiragino Mincho ProN','Yu Mincho','Noto Serif JP',serif}.eqx .lead{background:#fffdf8;border:1px solid #e7dfcd;border-radius:16px;padding:16px 18px;font-size:14.5px;line-height:1.8;text-align:center;margin:6px 0}.eqx .lead b{font-size:16px;font-weight:600;display:block;margin-bottom:4px;letter-spacing:.06em}.eqx .it{background:#fffdf8;border:1px solid #e7dfcd;border-radius:18px;margin-top:16px;overflow:hidden;box-shadow:0 1px 3px rgba(0,0,0,.04)}.eqx .it-h{display:flex;align-items:center;gap:12px;padding:16px 18px 12px;border-bottom:1px solid #e7dfcd}.eqx .it-h .i{flex:0 0 auto;width:42px;height:42px;border-radius:50%;border:1px solid #b08d57;display:flex;align-items:center;justify-content:center;color:#b08d57}.eqx .it-h svg{width:20px;height:20px}.eqx .it-n{font-size:19px;font-weight:600;letter-spacing:.08em;margin:0;color:#1a1d26}.eqx .it-m{font-size:11.5px;color:#6f6659;letter-spacing:.06em;margin-top:2px}.eqx .dg{margin:14px 18px 6px;background:#f7f3ea;border:1px solid #e7dfcd;border-radius:14px;padding:12px 10px 6px}.eqx .dg svg{width:100%;height:auto;display:block}.eqx .dg-t{font-size:11.5px;color:#6f6659;letter-spacing:.12em;text-align:center;margin:4px 0 0}.eqx .leg{margin:10px 18px 4px;padding:0;list-style:none;display:grid;gap:7px}.eqx .leg li{display:flex;gap:10px;align-items:flex-start;font-size:13.5px;line-height:1.6;color:#1a1d26}.eqx .leg li i{flex:0 0 auto;width:20px;height:20px;border-radius:50%;background:#b08d57;color:#fff;font-style:normal;font-size:11px;font-weight:700;display:flex;align-items:center;justify-content:center;margin-top:2px}.eqx .sub{margin:14px 18px 6px;font-size:15px;font-weight:600;letter-spacing:.1em;color:#1d2740;border-bottom:1px solid #e7dfcd;padding-bottom:6px}.eqx ol{margin:4px 18px 10px;padding:0;list-style:none;counter-reset:s}.eqx ol li{counter-increment:s;position:relative;padding-left:34px;margin:0 0 11px;font-size:14.5px;line-height:1.65;color:#1a1d26}.eqx ol li::before{content:counter(s);position:absolute;left:0;top:1px;width:24px;height:24px;border-radius:50%;background:#1d2740;color:#fff;font-size:12.5px;display:flex;align-items:center;justify-content:center;font-weight:700}.eqx .k{display:inline-block;border:1px solid #cfc6b3;background:#fff;color:#1a1d26;border-radius:7px;padding:0 6px;font-size:13px;font-weight:700;margin:0 1px}.eqx .nt{margin:12px 18px 14px;padding:11px 14px;background:#fdeeee;border-left:3px solid #a33a2a;border-radius:8px;font-size:13px;line-height:1.7;color:#6b231a}.eqx .nt b{display:block;font-size:12px;letter-spacing:.12em;margin-bottom:2px}.eqx .src{margin:0 18px 16px;font-size:11.5px;color:#6f6659;line-height:1.6}.eqx .src a{color:#1d2740}.eqx .help{margin-top:22px;text-align:center;font-size:13.5px;line-height:1.8;color:#6f6659}.eqx .help button{display:inline-block;margin-top:8px;background:#1d2740;color:#fff;border:0;border-radius:999px;padding:10px 22px;font-size:14px;letter-spacing:.06em}";document.head.appendChild(s);}
function eqOpen(){css();var P=pack(),U=P.ui;var h='<div class="eqx"><div class="lead"><b class="ser">'+e2(U[1])+'</b>'+e2(U[2])+'</div>'+D.map(function(d,i){var t=P.it[i];
  return '<section class="it"><div class="it-h"><span class="i"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'+IC[d.ic]+'</svg></span><div><h2 class="it-n ser">'+e2(t.n)+'</h2><div class="it-m">'+e2(t.m)+'</div></div></div>'
   +(d.g?'<div class="dg">'+d.g+'<p class="dg-t">'+e2(U[3])+'</p></div>':'')
   +(t.lg.length?'<ul class="leg">'+t.lg.map(function(p,j){return '<li><i>'+(j+1)+'</i><span><b>'+e2(p[0])+'</b>　'+e2(p[1])+'</span></li>';}).join("")+'</ul>':'')
   +'<div class="sub ser">'+e2(t.st)+'</div><ol>'+t.s.map(function(x){return '<li>'+K(x)+'</li>';}).join("")+'</ol>'
   +(t.fq.length?'<div class="sub ser">'+e2(U[4])+'</div><ul class="leg">'+t.fq.map(function(p){return '<li><i>?</i><span><b>'+e2(p[0])+'</b>　'+K(p[1])+'</span></li>';}).join("")+'</ul>':'')
   +'<div class="nt"><b>'+e2(U[5])+'</b>'+e2(t.c)+'</div><p class="src">'+e2(t.src)+(d.u?'（<a href="'+d.u+'" target="_blank" rel="noopener">'+e2(U[6])+'</a>）':'')+'</p></section>';}).join("")
  +'<div class="help">'+e2(U[7])+'<br><button type="button" id="eqx-msg">'+e2(U[8])+'</button></div></div>';
  ov(U[0],h);var mb=document.getElementById("eqx-msg");if(mb)mb.onclick=function(){try{ovClose();}catch(e){}var tx=document.getElementById("tx");if(tx){tx.scrollIntoView({behavior:"smooth",block:"center"});setTimeout(function(){tx.focus();},400);}};}
window.eqOpen=eqOpen;
var EQ_ON=true;/* 2026-12-03 公開 */
try{google.script.url.getLocation(function(l){if(l&&l.parameter&&l.parameter.test==="1"){EQ_ON=true;try{ui();}catch(e){}}});}catch(e){}
var _u=ui;ui=function(){_u.apply(this,arguments);if(!EQ_ON)return;try{var f=document.querySelector(".qk-feat");if(!f)return;var old=f.querySelector('[data-i="eq"]');var lab=pack().ui[0];if(old){var l0=old.querySelector(".ql");if(l0&&l0.textContent!==lab)l0.textContent=lab;return;}var s=f.querySelector("button.qk-ab");if(!s)return;var b=s.cloneNode(true);b.setAttribute("data-i","eq");b.removeAttribute("data-x");try{b.classList.remove("mp-card");b.removeAttribute("id");b.style.setProperty("background-image",'linear-gradient(90deg,rgba(20,20,20,.80) 0%,rgba(20,20,20,.42) 60%,rgba(20,20,20,.20) 100%),url("https://www.meihodo.com/images/guest/btn-eq.webp")',"important");b.style.setProperty("background-size","cover","important");b.style.setProperty("background-position","center 60%","important");var sv=b.querySelector("svg");if(sv){sv.setAttribute("viewBox","0 0 24 24");sv.setAttribute("fill","none");sv.setAttribute("stroke","currentColor");sv.setAttribute("stroke-width","1.6");sv.setAttribute("stroke-linecap","round");sv.setAttribute("stroke-linejoin","round");sv.innerHTML='<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><circle cx="12" cy="7" r="1.7"/><path d="M10 12h4M10 15h4M10 18h4"/>';}}catch(e){}var l=b.querySelector(".ql");if(l)l.textContent=lab;b.addEventListener("click",function(e){e.stopPropagation();e.preventDefault();eqOpen();},true);f.appendChild(b);}catch(e){}};
try{ui();}catch(e){}
}catch(e){}})();
