function coDraw(){
    /* 2026-12-05 施設長: チェックアウトもチェックインのように「精算の内容 → お支払い方法 → お礼の画面」の順に進む */
    if(!document.getElementById("co-css")){var cs=document.createElement("style");cs.id="co-css";cs.textContent="#ci-ov .co-st{font-size:11px;letter-spacing:.35em;color:#b8933f;text-align:center;margin:18px 0 4px}#ci-ov .co-h{font-size:19px;text-align:center;letter-spacing:.14em;margin:0 0 14px;font-weight:600;color:#1c2a4a}#ci-ov .co-inv{background:#fff;border:1px solid #e7dcc2;border-radius:12px;padding:12px 14px;margin-bottom:9px}#ci-ov .co-ir{display:flex;justify-content:space-between;align-items:center;gap:10px;font-size:15px}#ci-ov .co-ir b{font-weight:600}#ci-ov .co-ir span{font-size:17px;font-weight:700;white-space:nowrap}#ci-ov .co-in{display:flex;align-items:center;gap:4px;font-weight:700}#ci-ov .co-in input{width:120px;border:1px solid #c9a45a;border-radius:8px;padding:7px 8px;font:inherit;font-size:16px;text-align:right}#ci-ov .co-view{display:inline-block;margin-top:6px;font-size:13px;color:#8a6d2b}#ci-ov .co-nt{font-size:12px;color:#a12e2e;margin-top:4px}#ci-ov .co-none{font-size:14px;color:#7a4b4b;background:#fdf1f1}#ci-ov .co-tot{display:flex;justify-content:space-between;align-items:baseline;border-top:2px solid #c9a45a;margin:14px 0 6px;padding-top:10px;font-size:15px}#ci-ov .co-tot b{font-size:28px;color:#1c2a4a}#ci-ov .co-go{margin-top:14px}#ci-ov .co-go[disabled]{opacity:.4}#ci-ov .co-amt{text-align:center;font-size:14px;color:#555;margin-bottom:14px}#ci-ov .co-amt b{font-size:26px;color:#1c2a4a;margin-left:10px}#ci-ov .co-pm{display:flex;align-items:center;gap:14px;width:100%;text-align:left;background:#fff;border:1px solid #d9c79b;border-radius:12px;padding:14px;margin-bottom:10px;font:inherit;font-size:16px;color:#1c2a4a;cursor:pointer}#ci-ov .co-pm i{font-style:normal;flex:none;width:38px;height:38px;border-radius:50%;background:#1c2a4a;color:#d8b46a;display:flex;align-items:center;justify-content:center;font-size:16px}#ci-ov .co-pm small{display:block;font-size:12px;color:#888;margin-top:2px}#ci-ov .co-pm.on{border:2px solid #b8933f;background:#fffaf0}#ci-ov .co-ok{text-align:center;font-size:15px;color:#2f6b3a;background:#eef6ef;border:1px solid #bcd9c0;border-radius:10px;padding:12px;margin:16px 0 4px}#ci-ov .co-more{margin-top:22px}#ci-ov .co-more summary{cursor:pointer;color:#8a6d2b;font-size:14px;margin-bottom:8px}";document.head.appendChild(cs);}
    if(!window.__CO||window.__CO.k!==CI.k)window.__CO={k:CI.k,st:0,m:"",amt:{}};
    var CO=window.__CO,c=(S.ci||{})[CI.k]||{},C=S.expChecks||{},pk=CI.d+"|"+CI.bid+"|";
    var fs=(((S.payFiles||{})[pk+"payfileo"])||[]).filter(function(f){return !(f.paid&&(f.paid.ci||f.paid.inv));});
    var need=!!C[pk+"payneedo"]&&!C[pk+"paydoneo"]&&!C[pk+"paylatero"];
    function yen(v){return "¥"+String(Math.round(v)).replace(/\B(?=(\d{3})+(?!\d))/g,",");}
    function amt(f){if(f.inf&&+f.inf.t>0)return +f.inf.t;var v=+CO.amt[f.id];return v>0?v:0;}
    function total(){var s=0;fs.forEach(function(f){s+=amt(f);});return s;}
    var h,o=ov();
    if(CO.st===2){
      h=ghead(true,L3("ありがとうございました","Thank you","谢谢"))+'<div class="ci-th" lang="'+LG()+'"><div class="th-in"><span class="th-eye">MEIHODO · ASO</span><i class="th-ln"></i><h2>'+L3("ありがとう<br>ございました","Thank you<br>for staying with us","衷心感谢<br>您的光临")+'</h2><p class="th-1">'+L3("チェックアウトが完了しました","Your check-out is complete","退房手续已完成")+'</p><p class="th-3">'+L3("鳴鳳堂でのご滞在に、心より御礼申し上げます。<br>どうぞお気をつけてお帰りください。","We are grateful for your stay at Meihodo.<br>We wish you a safe journey home.","衷心感谢您入住鸣凤堂。<br>祝您归途平安。")+'</p><i class="th-ln"></i><p class="th-ret">'+L3("タブレットをスタッフへお返しください。","Please return the tablet to our staff.","请将平板电脑交还给工作人员。")+'</p><button type="button" class="th-home" onclick="coHome()">'+L3("業務管理へ戻る","Back to main page (staff)","返回业务管理（工作人员）")+"</button></div></div>";
      o.style.visibility="hidden";o.innerHTML=h;o.scrollTop=0;requestAnimationFrame(function(){o.style.visibility="";o.scrollTop=0;});return;
    }
    h=head("チェックアウト")+'<div class="ci-bd">';
    if(c.done){
      h+=info()+'<div class="ci-done"><span class="ci-stamp">退館済</span><div style="margin-top:10px">'+E(hm(c.t)+" "+(c.by||""))+'</div><button type="button" class="ci-b lt" onclick="coFinish(true)">取り消す</button></div>';
      o.innerHTML=h+"</div>";return;
    }
    if(CO.st===1){
      var M=[["cash","¥","現金","その場で受け取り"],["card","▭","クレジットカード","カード端末で決済"],["inv","✉","後日、請求書で支払う","スタッフが後日送付"]];
      h+='<div class="co-st">STEP 2 / 2</div><div class="co-h">お支払い方法</div><div class="co-amt">お支払い金額<b>'+(total()>0?yen(total()):"—")+"</b></div>";
      M.forEach(function(m){h+='<button type="button" class="co-pm'+(CO.m===m[0]?" on":"")+'" onclick="coPick(\''+m[0]+'\')"><i>'+m[1]+"</i><span>"+E(m[2])+"<small>"+E(m[3])+"</small></span></button>";});
      h+='<button type="button" class="ci-b dk co-go"'+(CO.m?"":" disabled")+' onclick="coPay()">'+(CO.m==="inv"?"後日請求書払いでチェックアウト完了":"支払いが完了しました")+'</button><button type="button" class="ci-b lt" onclick="coStep(0)">‹ 戻る</button>';
      o.innerHTML=h+"</div>";o.scrollTop=0;return;
    }
    h+=info();
    if(need){
      h+='<div class="co-st">STEP 1 / 2</div><div class="co-h">ご精算の内容</div>';
      if(!fs.length)h+='<div class="ci-card co-none">請求書がまだ上がっていません。業務管理のカードの「請求書を追加・確認」から添付してください。</div>';
      fs.forEach(function(f,i){var a=f.inf&&+f.inf.t>0?+f.inf.t:0;
        h+='<div class="co-inv"><div class="co-ir"><b>請求書 '+(i+1)+"　"+E(f.name||"請求書")+"</b>"+(a?"<span>"+yen(a)+"</span>":'<label class="co-in">¥<input type="number" inputmode="numeric" min="0" placeholder="金額を入力" value="'+(CO.amt[f.id]||"")+'" oninput="coAmt(\''+E(f.id)+'\',this.value)"></label>')+'</div><a class="co-view" href="https://drive.google.com/file/d/'+encodeURIComponent(f.id)+'/view" target="_blank" rel="noopener">請求書を見る ›</a>'+(a?"":'<div class="co-nt">金額を読み取れなかったため、請求書を見て入力してください</div>')+"</div>";});
      h+='<div class="co-tot"><span>合計（税込）</span><b id="co-tot">'+(fs.length?yen(total()):"—")+'</b></div><button type="button" class="ci-b dk co-go" onclick="coStep(1)">精算へ進む ›</button>';
    }else{
      var st0=C[pk+"paydoneo"]?"精算済み":C[pk+"paylatero"]?"後日請求書払い":"精算はありません";
      h+='<div class="co-ok">'+E(st0)+'</div><button type="button" class="ci-b dk co-go" onclick="coPay(\'none\')">✓ チェックアウト完了</button>';
    }
    var on=String(c.chk||"").split("・");
    h+='<details class="co-more"><summary>確認項目・メモ</summary><div class="ci-card" style="padding:4px 12px">';
    CO_ITEMS.forEach(function(t,j){h+='<label class="ci-chk"><input type="checkbox" id="co-'+j+'"'+(on.indexOf(t)>=0?" checked":"")+">"+E(t)+"</label>";});
    h+='</div><textarea id="co-memo" style="width:100%;box-sizing:border-box;min-height:70px;border:1px solid #d9cdb3;border-radius:10px;padding:10px;font:inherit;font-size:15px;margin-top:8px">'+E(c.memo||CO.memo||"")+"</textarea></details>";
    o.innerHTML=h+"</div>";
  }
  function coKeep(){var CO=window.__CO;if(!CO)return;var chk=[];CO_ITEMS.forEach(function(t,j){var e=document.getElementById("co-"+j);if(e&&e.checked)chk.push(t);});if(document.getElementById("co-memo")){CO.chk=chk.join("・");CO.memo=document.getElementById("co-memo").value||"";}}
  window.coStep=function(n){coKeep();window.__CO.st=n;coDraw();};
  window.coPick=function(m){window.__CO.m=m;coDraw();};
  window.coAmt=function(id,v){var CO=window.__CO;CO.amt[id]=String(v||"").replace(/[^0-9]/g,"");var s=0,pk=CI.d+"|"+CI.bid+"|";(((S.payFiles||{})[pk+"payfileo"])||[]).forEach(function(f){if(f.paid&&(f.paid.ci||f.paid.inv))return;s+=f.inf&&+f.inf.t>0?+f.inf.t:(+CO.amt[f.id]||0);});var el=document.getElementById("co-tot");if(el)el.textContent=s>0?"¥"+String(s).replace(/\B(?=(\d{3})+(?!\d))/g,","):"—";};
  window.coPay=function(mode){
    coKeep();var CO=window.__CO,m=mode||CO.m,r=api();if(!r||!m)return;if(CO.busy)return;CO.busy=1;
    var k=CI.k,pk=CI.d+"|"+CI.bid+"|",who=S.staff||"",keys=[];
    if(m==="cash"||m==="card")keys=[pk+"paydoneo",pk+(m==="cash"?"copaycash":"copaycard")];else if(m==="inv")keys=[pk+"paylatero",pk+"copayinv"];
    S.expChecks=S.expChecks||{};keys.forEach(function(x){S.expChecks[x]={by:who,at:Date.now()};run("tickExp",{key:x,on:true,who:who});});
    r.withSuccessHandler(function(st){CO.busy=0;try{apply(st);}catch(e){}if(CI.k===k){CO.st=2;coDraw();}}).withFailureHandler(function(e){CO.busy=0;toast("保存できませんでした。もう一度押してください");}).ciDone({key:k,who:who,chk:CO.chk||"",memo:CO.memo||"",undo:false});
  };
  window.coHome=function(){window.__CO=null;close();};
