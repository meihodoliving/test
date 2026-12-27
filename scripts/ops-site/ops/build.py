import re,sys,os
R=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(R,'..','..','..'))
h=open(os.path.join(R,'Index.html'),encoding='utf-8').read()
shim=open(os.path.join(R,'shim.html'),encoding='utf-8').read()
m=re.search(r'<head[^>]*>',h); assert m
out=h[:m.end()]+'\n'+shim+h[m.end():]
badge=''
# (12/14 23:1x 施設長: お客様ページは新しい作りがメインになったため「試作で開く」ボタンは外した)
i=out.rfind('</body>'); assert i>0
out=out[:i]+badge+out[i:]
A='function showNewVer(){if($("newver"))return;'
assert out.count(A)==1
out=out.replace(A,'function showNewVer(){if($("newver"))return;if(window.__opsKey){var a0=document.createElement("a");a0.id="newver";a0.className="newver";a0.textContent=t("newVer");a0.href="#";a0.addEventListener("click",function(e){e.preventDefault();a0.textContent=t("ptrBusy");var dn=false,go=function(){if(dn)return;dn=true;location.reload();};try{fetch("/staff/ops/",{cache:"reload"}).then(go,go);}catch(x9){go();}setTimeout(go,4000);});document.body.appendChild(a0);return;}')
# 2026-12-22: 画面の版(中身から作る番号)を埋め込み、ver.json にも置く。開いたままの端末が見比べて「新しい版」の札を出す
import hashlib
assert out.count('__OPS_BUILD__')==1
VER=hashlib.sha1(out.encode('utf-8')).hexdigest()[:12]
out=out.replace('__OPS_BUILD__',VER)
open(os.path.join(ROOT,'staff','ops','ver.json'),'w',encoding='utf-8').write('{"v":"'+VER+'"}\n')
open(os.path.join(ROOT,'staff','ops','index.html'),'w',encoding='utf-8').write(out)
print(len(h),len(out))
