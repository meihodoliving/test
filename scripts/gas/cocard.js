/* 2026-12-05 施設長: チェックアウトのカードは「精算あり・請求書の件数と合計」と「チェックアウトへ進む」だけにまとめる。請求書の追加・確認は畳んで残す */
(function(){
  if(typeof payPanel!=="function"||window.__coCardWrap)return;window.__coCardWrap=1;
  var p0=payPanel;
  payPanel=function(d,bid,io){
    var h=p0(d,bid,io);
    try{
      if(io!=="o"||!h)return h;
      var C=S.expChecks||{},pk=d+"|"+bid+"|";
      if(C[pk+"paydoneo"]||C[pk+"paylatero"])return h;
      var fs=(((S.payFiles||{})[pk+"payfileo"])||[]).filter(function(f){return !(f.paid&&(f.paid.ci||f.paid.inv));});
      var t=0,ok=fs.length>0;fs.forEach(function(f){if(f.inf&&+f.inf.t>0)t+=+f.inf.t;else ok=false;});
      var tt=fs.length?(ok?" ・ "+OL("合計","Total","合计")+" ¥"+String(t).replace(/\B(?=(\d{3})+(?!\d))/g,","):""):"";
      return '<div class="co-cd"><div class="co-cn"><b>● '+esc(OL("精算あり","Payment due","需结算"))+'</b><small>'+esc(OL("請求書","Invoices","账单")+" "+fs.length+OL("件"," ","张"))+esc(tt)+'</small></div><button type="button" class="co-cb" onclick="ciOpen(\''+esc(d+"|"+bid+"|o")+'\')">'+esc(OL("チェックアウトへ進む ›","Go to check-out ›","前往退房 ›"))+'</button><details class="co-cdt"><summary>'+esc(OL("請求書を追加・確認","Add / check invoices","添加・确认账单"))+"</summary>"+h+"</details></div>";
    }catch(e){return h;}
  };
  var st=document.createElement("style");
  st.textContent=".co-cd{margin:10px 0 4px}.co-cn{display:flex;align-items:center;gap:8px;background:#fdecec;border:1px solid #e9b8b8;border-radius:10px;padding:9px 12px}.co-cn b{color:#a12e2e;font-size:14px}.co-cn small{margin-left:auto;font-size:12px;color:#7a4b4b}.co-cb{display:block;width:100%;margin-top:8px;background:#1c2a4a;color:#f1dfae;border:1px solid #c9a45a;border-radius:22px;padding:11px;font:inherit;font-size:14px;letter-spacing:.12em;cursor:pointer}.co-cdt{margin-top:6px}.co-cdt>summary{cursor:pointer;font-size:12px;color:#8a6d2b;padding:4px 2px}";
  document.head.appendChild(st);
  try{if(typeof renderAll==="function")renderAll();}catch(e){}
})();
