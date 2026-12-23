<!DOCTYPE html>
<html>
<head>
<base target="_top">
<meta charset="utf-8">
<style>
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP","Noto Sans SC",sans-serif;background:#f6f3ec;color:#222;-webkit-text-size-adjust:100%}
.hd{background:#1f2a44;color:#fff;padding:18px 16px 16px;text-align:center}
.hdp{background-size:cover;background-position:50% 50%;padding:clamp(120px,17vw,250px) 16px clamp(40px,5vw,70px)}.hd.hdp h1{font-size:clamp(38px,5.2vw,60px);letter-spacing:.12em;margin-top:8px;text-shadow:0 2px 10px rgba(0,0,0,.6)}.hdp .langs button{font-size:14px;padding:5px 13px}.hd.hdp .brand{font-size:clamp(14px,1.5vw,18px);text-shadow:0 1px 6px rgba(0,0,0,.6)}
.hd .brand{font-size:13px;letter-spacing:.25em;opacity:.8}
.hd h1{margin:6px 0 0;font-size:22px;font-weight:700;letter-spacing:.06em}
.langs{display:flex;justify-content:center;gap:6px;margin-top:12px;flex-wrap:wrap}
.langs button{border:1px solid rgba(255,255,255,.45);background:transparent;color:#fff;border-radius:16px;padding:4px 11px;font-size:13px}
.langs button.on{background:#fff;color:#1f2a44;font-weight:700}
.wrap{max-width:640px;margin:0 auto;padding:14px 14px 170px}
.intro{background:#fff;border-radius:12px;padding:14px 15px;font-size:15px;line-height:1.65;box-shadow:0 1px 3px rgba(0,0,0,.07)}
.intro small{display:block;color:#777;font-size:12.5px;margin-top:6px}
.urgent{margin-top:10px;font-size:13px;color:#8a1f1f;background:#fdeeee;border-radius:10px;padding:9px 12px;line-height:1.55}
.list{margin-top:14px;display:flex;flex-direction:column;gap:10px}
.m{max-width:85%;padding:10px 13px;border-radius:16px;font-size:15.5px;line-height:1.55;white-space:pre-wrap;word-break:break-word}
.m.g{align-self:flex-end;background:#1f6feb;color:#fff;border-bottom-right-radius:4px}
.m.s{align-self:flex-start;background:#fff;border-bottom-left-radius:4px;box-shadow:0 1px 3px rgba(0,0,0,.08)}
.m .t{display:block;font-size:11px;opacity:.7;margin-top:4px}
.m.s .who{display:block;font-size:11.5px;color:#a0522d;font-weight:700;margin-bottom:3px}
.empty{text-align:center;color:#888;font-size:14px;padding:22px 0}
.bar{position:fixed;left:0;right:0;bottom:0;background:#fff;border-top:1px solid #e3ddd0;padding:10px 12px calc(10px + env(safe-area-inset-bottom))}
.bar .in{max-width:640px;margin:0 auto;display:flex;gap:8px;align-items:flex-end}
textarea{flex:1;resize:none;border:1px solid #cfc7b5;border-radius:12px;padding:10px 12px;font-size:16px;font-family:inherit;min-height:46px;max-height:140px}
.send{border:0;background:#1f2a44;color:#fff;border-radius:12px;padding:0 18px;height:46px;font-size:15px;font-weight:700}
.send:disabled{opacity:.5}
.err{max-width:520px;margin:60px auto;padding:20px;text-align:center;font-size:16px;line-height:1.7}
.toast{position:fixed;left:50%;top:16px;transform:translateX(-50%);background:#222;color:#fff;padding:9px 16px;border-radius:20px;font-size:14px;opacity:0;transition:opacity .2s;pointer-events:none;z-index:9}
.toast.on{opacity:.92}
.urgent{display:none}
.emb{display:block;width:100%;max-width:640px;margin:0 auto 8px;border:2px solid #c62828;background:#fff5f5;color:#b71c1c;border-radius:12px;padding:10px;font-size:15px;font-weight:800;letter-spacing:.04em}
.wrap{padding-bottom:200px}
#em{position:fixed;inset:0;z-index:20;background:#f6f3ec;overflow:auto;display:none;-webkit-overflow-scrolling:touch}
#em.on{display:block}
.em-in{max-width:640px;margin:0 auto;padding:16px 14px 40px}
.em-hd{display:flex;align-items:center;justify-content:space-between;position:sticky;top:0;background:#b71c1c;color:#fff;margin:-16px -14px 14px;padding:14px 16px}
.em-hd b{font-size:19px}
.em-hd button{border:1px solid rgba(255,255,255,.7);background:transparent;color:#fff;border-radius:10px;padding:6px 14px;font-size:14px}
.em-s{background:#fff;border-radius:12px;padding:12px 14px;margin-bottom:12px;box-shadow:0 1px 3px rgba(0,0,0,.07)}
.em-s.em-top{border-left:6px solid #c62828}
.em-s h3{margin:0 0 8px;font-size:16px;color:#1f2a44}
.em-s p{margin:6px 0;font-size:14.5px;line-height:1.6}
.em-tel{display:flex;align-items:center;gap:12px;text-decoration:none;color:#222;border:1px solid #e3ddd0;border-radius:10px;padding:10px 12px;margin:8px 0;background:#fffdf8}
.em-n{font-size:22px;font-weight:800;color:#b71c1c;white-space:nowrap}
.em-d{flex:1;font-size:13.5px;line-height:1.5;color:#444}
.em-call{font-size:20px;color:#2e7d32;margin-left:auto}
.qk{margin-top:14px}
.qk-h{font-size:13px;font-weight:700;color:#6b5a3a;margin:0 2px 8px;letter-spacing:.05em}
.qk-b{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.qk-b button{border:1px solid #d9cfba;background:#fff;color:#1f2a44;border-radius:12px;padding:11px 8px;font-size:14.5px;font-weight:700;line-height:1.3}
.qk-b button[data-i]{background:#f3efe4}
.qk-b button.qk-ab{grid-column:1/-1;background:#1f2a44;color:#fff;border-color:#1f2a44}
.em-hd.inf{background:#1f2a44}
.inf-a{display:inline-block;margin-top:6px;font-size:14px;font-weight:700;color:#1f6feb;text-decoration:none}
.inf-b{display:block;width:100%;margin-top:10px;border:1px solid #1f2a44;background:#fff;color:#1f2a44;border-radius:10px;padding:10px;font-size:14.5px;font-weight:700}
.inf-ask{background:#1f2a44;color:#fff;margin-top:4px}

.tx-l{display:block;font-size:13.5px;font-weight:700;color:#444;margin-top:10px}
.tx-l select,.tx-i{display:block;width:100%;margin-top:4px;border:1px solid #cfc7b5;border-radius:10px;padding:9px 10px;font-size:16px;background:#fff;font-family:inherit}
.tx-r{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.mh-map img{display:block;width:100%;border-radius:10px;margin-bottom:10px}.mh-ld{text-align:center;padding:30px;font-size:22px}

/* ===== Meihodo Guest Concierge design ===== */
:root{--washi:#f4efe4;--paper:#fffdf8;--sumi:#1a1d26;--ai:#1d2740;--ai2:#2a3656;--kin:#b08d57;--kin2:#d6bd8e;--line:#e4dccb;--shu:#a3362a;--mute:#7a7366}
body{background:var(--washi);color:var(--sumi);font-family:"Noto Sans JP","Hiragino Sans",-apple-system,BlinkMacSystemFont,"Noto Sans SC",sans-serif;letter-spacing:.01em}
body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:-1;background:radial-gradient(circle at 20% 10%,rgba(176,141,87,.06),transparent 40%),radial-gradient(circle at 80% 90%,rgba(29,39,64,.05),transparent 45%)}
.serif,.hd h1,.hd .brand,.qk-h,.em-hd b,.em-s h3,.ck-t,.ft-n{font-family:"Shippori Mincho","Noto Serif JP","Hiragino Mincho ProN","Yu Mincho",serif}
/* hero */
.hd.hdp{position:relative;padding:clamp(150px,24vw,300px) 18px clamp(46px,6vw,80px)}
.hd.hdp::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,12,18,.05) 0%,rgba(10,12,18,.15) 45%,rgba(10,12,18,.72) 100%);pointer-events:none}
.hd.hdp>*{position:relative;z-index:1}
.hd .brand{letter-spacing:.42em!important;font-weight:500;opacity:.92;font-size:clamp(12px,1.3vw,15px)!important}
.hd h1{font-weight:600!important;letter-spacing:.14em!important;font-size:clamp(34px,5.4vw,62px)!important;line-height:1.25}
.hd h1::after{content:"";display:block;width:56px;height:1px;background:var(--kin2);margin:16px auto 0}
.hd .sub{font-size:12px;letter-spacing:.32em;color:var(--kin2);margin-top:12px;text-transform:uppercase}
.langs{margin-top:18px;gap:8px}
.langs button,.hdp .langs button{border:1px solid rgba(255,255,255,.35)!important;background:rgba(255,255,255,.08)!important;color:#fff!important;border-radius:999px!important;padding:6px 15px!important;font-size:13px!important;letter-spacing:.06em;backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px)}
.langs button.on{background:#fff!important;color:var(--ai)!important;border-color:#fff!important;font-weight:700}
/* body */
.wrap{max-width:680px;padding:22px 16px 210px}
.intro{position:relative;background:var(--paper);border:1px solid var(--line);border-radius:18px;padding:22px 20px 18px;font-size:15.5px;line-height:1.8;box-shadow:0 10px 30px -18px rgba(26,29,38,.35);margin-top:-46px;z-index:2}
.intro small{color:var(--mute);font-size:12.5px;line-height:1.7;margin-top:8px}
.ck{display:flex;align-items:center;gap:10px;margin-bottom:10px}
.ck-m{width:34px;height:34px;border-radius:50%;border:1px solid var(--kin);display:flex;align-items:center;justify-content:center;color:var(--kin);flex:none}
.ck-m svg{width:18px;height:18px}
.ck-t{font-size:12px;letter-spacing:.3em;color:var(--kin);text-transform:uppercase;font-weight:600}
.ck-s{font-size:11px;color:var(--mute);letter-spacing:.08em}
.qk{margin-top:30px}
.qk-h{display:flex;align-items:center;gap:12px;font-size:16px!important;font-weight:600!important;color:var(--ai)!important;letter-spacing:.14em!important;margin:0 2px 14px!important}
.qk-h::before{content:"";width:7px;height:7px;background:var(--kin);transform:rotate(45deg);flex:none}
.qk-h::after{content:"";flex:1;height:1px;background:linear-gradient(90deg,var(--kin2),transparent)}
.qk-b{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:10px!important}
@media(min-width:560px){.qk-b{grid-template-columns:repeat(4,minmax(0,1fr))!important}}
.qk-b button{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:9px;min-height:104px;background:var(--paper)!important;border:1px solid var(--line)!important;color:var(--ai)!important;border-radius:16px!important;padding:16px 8px 14px!important;font-size:13.5px!important;font-weight:600!important;letter-spacing:.04em;box-shadow:0 1px 0 rgba(255,255,255,.8) inset,0 6px 16px -12px rgba(26,29,38,.4);transition:transform .15s,box-shadow .15s,border-color .15s;cursor:pointer;-webkit-tap-highlight-color:transparent}
.qk-b button:hover{border-color:var(--kin2)!important;transform:translateY(-1px)}
.qk-b button:active{transform:scale(.97)}
.qi{width:42px;height:42px;border-radius:50%;background:linear-gradient(145deg,#f7f1e3,#ece2cc);display:flex;align-items:center;justify-content:center;color:var(--ai)}
.qi svg{width:22px;height:22px}
.ql{line-height:1.35;text-align:center}
.qk-b button.qk-ab{grid-column:1/-1;flex-direction:row;justify-content:flex-start;gap:16px;min-height:86px;padding:18px 20px!important;text-align:left;background:var(--ai)!important;color:#fff!important;border:1px solid var(--ai)!important;overflow:hidden;position:relative;font-size:15.5px!important}
.qk-b button.qk-ab::before{content:"";position:absolute;right:-30px;top:-30px;width:160px;height:160px;border-radius:50%;background:repeating-radial-gradient(circle at 50% 100%,transparent 0 10px,rgba(214,189,142,.16) 10px 11px);pointer-events:none}
.qk-b button.qk-ab .qi{background:rgba(214,189,142,.14);color:var(--kin2);border:1px solid rgba(214,189,142,.45);flex:none}
.qk-b button.qk-ab .ql{text-align:left;font-family:"Shippori Mincho","Noto Serif JP",serif;letter-spacing:.1em}
.qk-b button.qk-ab .qa{margin-left:auto;color:var(--kin2);font-size:20px;opacity:.9}
.qk-b button.qk-ab+button.qk-ab{background:linear-gradient(120deg,#26304c,#1d2740)!important}
/* messages */
.list{margin-top:30px;gap:12px}
.list::before{content:attr(data-h);display:block;font-family:"Shippori Mincho","Noto Serif JP",serif;font-size:13px;letter-spacing:.2em;color:var(--mute);text-align:center;margin-bottom:4px}
.m{font-size:15px;line-height:1.7;padding:12px 15px;border-radius:18px}
.m.g{background:var(--ai)!important;color:#fff}
.m.s{background:var(--paper)!important;border:1px solid var(--line);box-shadow:0 6px 16px -12px rgba(26,29,38,.4)!important}
.m.s .who{color:var(--kin)!important;letter-spacing:.08em}
.empty{color:var(--mute);font-size:13.5px;letter-spacing:.06em}
/* bottom bar */
.bar{background:rgba(255,253,248,.92)!important;backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-top:1px solid var(--line)!important;padding-top:10px!important}
.emb{display:inline-flex!important;align-items:center;justify-content:center;gap:8px;width:auto!important;max-width:none!important;margin:0 auto 10px!important;border:1px solid rgba(163,54,42,.45)!important;background:#fff!important;color:var(--shu)!important;border-radius:999px!important;padding:8px 18px!important;font-size:13.5px!important;font-weight:700!important;letter-spacing:.06em}
.emb svg{width:17px;height:17px}
.bar{text-align:center}
.bar .in{text-align:left}
textarea{border:1px solid var(--line)!important;background:#fff;border-radius:16px!important;padding:12px 14px!important}
textarea:focus{outline:none;border-color:var(--kin)!important;box-shadow:0 0 0 3px rgba(176,141,87,.15)}
.send{background:var(--ai)!important;border-radius:16px!important;padding:0 20px!important;letter-spacing:.08em}
/* footer */
.ft{text-align:center;margin:44px 0 0;color:var(--mute)}
.ft-n{font-size:15px;letter-spacing:.3em;color:var(--ai)}
.ft-s{font-size:11px;letter-spacing:.18em;margin-top:6px}
.ft-l{width:28px;height:1px;background:var(--kin);margin:12px auto}
/* overlays */
#em{background:var(--washi)!important}
.em-in{max-width:680px!important;padding:16px 16px 50px!important}
.em-hd{background:var(--ai)!important;padding:16px 18px!important;box-shadow:0 8px 20px -14px rgba(0,0,0,.5)}
.em-hd:not(.inf){background:linear-gradient(120deg,#8f2b22,#a3362a)!important}
.em-hd b{font-size:18px!important;font-weight:600;letter-spacing:.1em}
.em-hd button{border-radius:999px!important;padding:6px 16px!important;letter-spacing:.06em}
.em-s{background:var(--paper)!important;border:1px solid var(--line);border-radius:16px!important;padding:16px 18px!important;box-shadow:0 8px 22px -18px rgba(26,29,38,.45)!important}
.em-s h3{font-size:16.5px!important;font-weight:600;color:var(--ai)!important;letter-spacing:.08em;display:flex;align-items:center;gap:10px}
.em-s h3::before{content:"";width:6px;height:6px;background:var(--kin);transform:rotate(45deg);flex:none}
.em-s p{line-height:1.85!important;color:#333}
.em-s.em-top{border-left:4px solid var(--shu)!important}
.em-tel{border-color:var(--line)!important;border-radius:12px!important;background:#fff!important}
.em-n{color:var(--shu)!important;letter-spacing:.02em}
.mh-map img{border:1px solid var(--line)}
.inf-b{border-radius:999px!important}
.tx-l select,.tx-i{border-radius:12px!important;border-color:var(--line)!important}

/* なめらか表示 */ *{-webkit-backdrop-filter:none!important;backdrop-filter:none!important} .bar{background:#fffdf8!important} html,body{-webkit-overflow-scrolling:touch}
/* v2 */
.qk-feat{margin-bottom:28px}
.st{display:flex;flex-direction:column;gap:8px;margin:12px 0 4px}
.st-row{display:flex;align-items:center;justify-content:space-between;gap:12px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:10px 12px 10px 16px;transition:border-color .15s,background .15s}
.st-row.on{border-color:var(--kin);background:#fffaf0}
.st-l{font-size:15px;font-weight:600;color:var(--ai)}
.st-l small{display:block;font-size:11.5px;color:var(--mute);font-weight:400}
.st-c{display:flex;align-items:center;gap:12px;flex:none}
.st-b{width:38px;height:38px;border-radius:50%;border:1px solid var(--line);background:var(--washi);color:var(--ai);font-size:20px;line-height:1;display:flex;align-items:center;justify-content:center;cursor:pointer}
.st-b:active{transform:scale(.92)}
.st-n{min-width:22px;text-align:center;font-size:17px;color:var(--ai)}
.f-note{min-height:64px;resize:vertical;font-family:inherit}
.tm{display:flex;align-items:center;gap:6px;margin-top:4px}.tm select{margin-top:0!important;flex:1}.tm span{font-weight:700;color:var(--ai)}
.ck-g{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:8px}
.ck-r{display:flex;align-items:center;gap:8px;background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 12px;font-size:13.5px;font-weight:500;color:var(--sumi);cursor:pointer}
.ck-r input{accent-color:#1d2740;width:18px;height:18px;flex:none}
.ck-r:has(input:checked){border-color:var(--kin);background:#fffaf0}
a.inf-b.lk{text-align:center;text-decoration:none;box-sizing:border-box}
.pl{background:var(--paper);border:1px solid var(--line);border-radius:16px;padding:16px 18px;margin-bottom:12px;box-shadow:0 8px 22px -18px rgba(26,29,38,.45)}
.pl-hd{display:flex;justify-content:space-between;gap:12px;align-items:flex-start}
.pl-hd b{font-family:"Shippori Mincho","Noto Serif JP",serif;font-size:17px;color:var(--ai);letter-spacing:.04em}
.pl-j{display:block;font-size:11.5px;color:var(--mute);margin-top:2px}
.pl-dist{flex:none;text-align:right;color:var(--kin);line-height:1.1}
.pl-dist b{font-family:"Shippori Mincho",serif;font-size:22px;color:var(--kin)!important}
.pl-dist span{font-size:11px;margin-left:3px}
.pl-dist small{display:block;font-size:11px;color:var(--mute);margin-top:3px}
.pl-m{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.pl-m span{font-size:11.5px;background:#f3ecdc;color:#6b5a3a;border-radius:999px;padding:3px 10px}
.pl p{font-size:14px;line-height:1.8;color:#333;margin:10px 0 12px}
.pl-a{display:flex;flex-wrap:wrap;gap:8px}
.pl-a a,.pl-a button{font-size:13px;font-weight:700;border-radius:999px;padding:8px 14px;text-decoration:none;border:1px solid var(--ai);color:var(--ai);background:#fff;cursor:pointer;font-family:inherit}
.pl-a button{background:var(--ai);color:#fff}
.ms-img{display:block;width:100%;border-radius:12px;border:1px solid var(--line);margin-top:8px}
.bar{display:none!important}
.wrap{padding-bottom:60px!important}
.msg-card{margin-top:18px;background:var(--paper);border:1px solid var(--line);border-radius:18px;overflow:hidden;box-shadow:0 10px 30px -18px rgba(26,29,38,.35)}
.mc-hd{display:flex;align-items:center;gap:10px;padding:14px 18px;border-bottom:1px solid var(--line)}
.mc-hd b{font-family:"Shippori Mincho","Noto Serif JP",serif;font-size:16px;letter-spacing:.12em;color:var(--ai);font-weight:600}
.mc-i{width:32px;height:32px;border-radius:50%;background:var(--ai);color:#fff;display:flex;align-items:center;justify-content:center}.mc-i svg{width:18px;height:18px}
.mc-bd{max-height:340px;overflow:auto;padding:14px 16px;background:var(--washi)}
.mc-bd .list{margin-top:0!important}.mc-bd .list::before{display:none}
.mc-bd .empty{padding:10px 0}
.mc-ft{padding:10px 12px;background:#fff;border-top:1px solid var(--line)}
.mc-ft .in{display:flex;gap:8px;align-items:flex-end}
.em-card{margin-top:12px}
.em-card .emb{display:flex!important;align-items:center;gap:14px;width:100%!important;margin:0!important;text-align:left;background:#fff!important;border:1px solid rgba(163,54,42,.35)!important;border-radius:16px!important;padding:14px 16px!important;color:var(--shu)!important;cursor:pointer;font-family:inherit}
.ec-i{width:36px;height:36px;border-radius:50%;background:#fbeeec;display:flex;align-items:center;justify-content:center;flex:none}.ec-i svg{width:19px;height:19px}
.ec-t{flex:1}.ec-t b{display:block;font-size:15px;letter-spacing:.06em}.ec-t small{display:block;font-size:11.5px;color:var(--mute);font-weight:500;margin-top:2px;letter-spacing:.02em}
.ec-a{font-size:20px;opacity:.7}
.qk{margin-top:30px}
.st-h{margin:16px 2px 4px;font-size:13px;color:#6b5a3a;letter-spacing:.12em;font-weight:700}
.rd{display:grid;grid-template-columns:1fr;gap:8px;margin-top:8px}
@media(min-width:520px){.rd{grid-template-columns:1fr 1fr}}
.ck-r:has(input[type=radio]:checked){border-color:var(--kin);background:#fffaf0}
.ck-r.gb{margin-top:14px}
.toast{z-index:60!important}
#em{z-index:40!important}
.mh-map img{cursor:zoom-in;margin-bottom:0!important}
.mh-hint{text-align:center;font-size:12px;color:var(--mute);margin-top:8px;letter-spacing:.08em}
#zv{position:fixed;inset:0;z-index:70;background:#0e1118;display:none;flex-direction:column}
#zv.on{display:flex}
.zv-bar{display:flex;justify-content:flex-end;gap:8px;padding:12px 14px calc(12px);background:rgba(14,17,24,.95)}
.zv-bar button{min-width:44px;height:40px;border-radius:999px;border:1px solid rgba(255,255,255,.4);background:transparent;color:#fff;font-size:20px;font-family:inherit}
.zv-bar .zv-x{font-size:14px;padding:0 16px;margin-left:6px}
.zv-sc{flex:1;overflow:auto;-webkit-overflow-scrolling:touch;display:flex;align-items:safe center;touch-action:pan-x pan-y}
.zv-sc img{display:block;width:100%;max-width:none;height:auto;margin:auto;border:0!important;border-radius:0}
.warn{margin-top:10px;background:#fbeeec;border:1px solid rgba(163,54,42,.4);color:#8f2b22;border-radius:12px;padding:10px 12px;font-size:13.5px;font-weight:700;line-height:1.6}
.ex-note{font-size:12.5px!important;color:var(--mute)!important;line-height:1.7!important;margin:12px 2px 0!important}
/* About Aso editorial */
#em.ab-mode{background:#07090f!important}
#em.ab-mode .em-in{padding:0 0 30px!important;max-width:820px!important}
#em.ab-mode .em-hd{margin:0!important;background:linear-gradient(180deg,rgba(7,9,15,.85),rgba(7,9,15,0))!important;box-shadow:none!important;position:sticky;border:0}
#em.ab-mode .em-hd b{font-size:13px!important;letter-spacing:.4em!important;color:rgba(255,255,255,.75);font-weight:500}
#em.ab-mode .em-hd button{border-color:rgba(214,189,142,.5)!important;color:#d6bd8e!important}
.ab-art{position:absolute;inset:0;width:100%;height:100%;display:block}
.ab-ph{position:absolute;inset:0;background-size:cover;background-position:center}
.ab-top{position:relative;height:min(88vh,640px);overflow:hidden;margin-top:-58px;background:linear-gradient(180deg,#070b18 0%,#141c36 70%,#1c2442 100%)}
.ab-top::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,9,15,0) 70%,rgba(7,9,15,.6) 100%);pointer-events:none}
.ab-vt-w{position:absolute;z-index:2;right:clamp(22px,7vw,60px);top:clamp(90px,14vh,130px);display:flex;align-items:flex-start;gap:14px}
.ab-vt{writing-mode:vertical-rl;margin:0;font-family:"Shippori Mincho","Noto Serif JP",serif;font-weight:600;font-size:clamp(72px,19vw,132px);line-height:1;letter-spacing:.12em;color:#f4ecdd;text-shadow:0 4px 30px rgba(0,0,0,.35)}
.ab-vs{writing-mode:vertical-rl;font-family:"Shippori Mincho",serif;font-size:13px;letter-spacing:.55em;color:#d6bd8e;padding-top:8px;border-left:1px solid rgba(214,189,142,.45);padding-left:8px}
.ab-top-t{position:absolute;z-index:2;left:clamp(22px,6vw,48px);top:clamp(110px,16vh,140px);color:#fff}
.ab-top-t small{display:block;margin-top:14px;font-size:10.5px;letter-spacing:.5em;color:#d6bd8e}
.ab-top-t p{margin:8px 0 0;font-family:"Shippori Mincho",serif;font-size:15px;letter-spacing:.3em;color:rgba(255,255,255,.82)}
.ab-rule{display:block;width:44px;height:1px;background:#d6bd8e}
.ab-sec{position:relative}
.ab-hero{position:relative;height:clamp(300px,52vw,420px);overflow:hidden}
.ab-hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(7,9,15,0) 45%,rgba(7,9,15,.62) 100%)}
.ab-kj{position:absolute;z-index:1;right:-0.06em;top:-0.12em;font-family:"Shippori Mincho","Noto Serif JP",serif;font-size:clamp(220px,52vw,360px);line-height:1;color:rgba(244,236,221,.045);pointer-events:none}
.ab-ht{position:absolute;z-index:2;left:clamp(22px,6vw,48px);right:22px;bottom:30px;color:#fff}
.ab-n{display:flex;align-items:baseline;gap:12px;font-family:"Shippori Mincho",serif;font-size:30px;color:#d6bd8e;line-height:1}
.ab-n em{font-style:normal;font-family:"Noto Sans JP",sans-serif;font-size:10px;letter-spacing:.45em;color:rgba(214,189,142,.8)}
.ab-ht h3{font-family:"Shippori Mincho","Noto Serif JP",serif;font-weight:600;font-size:clamp(26px,6.4vw,38px);letter-spacing:.2em;margin:14px 0 0;color:#f6efe2}
.ab-ht small{display:block;margin-top:8px;font-size:10.5px;letter-spacing:.42em;text-transform:uppercase;color:rgba(255,255,255,.6)}
.ab-body{position:relative;background:#f5f0e6;padding:40px clamp(24px,7vw,64px) 46px}
.ab-orn{display:block;width:28px;height:1px;background:#b08d57;margin-bottom:22px}
.ab-body p{margin:0;font-family:"Shippori Mincho","Noto Serif JP",serif;font-size:16px;line-height:2.15;color:#24211c;letter-spacing:.05em;text-align:justify}
.ab-end{text-align:center;color:#d6bd8e;font-family:"Shippori Mincho",serif;letter-spacing:.5em;font-size:18px;padding:54px 0 20px}
.ab-end .ab-rule{margin:0 auto 18px}
.ab-end small{display:block;font-family:"Noto Sans JP",sans-serif;font-size:10px;letter-spacing:.5em;color:rgba(214,189,142,.6);margin-top:10px}
.warn{margin-top:10px;background:#fbeeec;border:1px solid rgba(163,54,42,.4);color:#8f2b22;border-radius:12px;padding:10px 12px;font-size:13.5px;font-weight:700;line-height:1.6}
.ex-note{font-size:12.5px!important;color:var(--mute)!important;line-height:1.7!important;margin:12px 2px 0!important}
.gn-t{position:sticky;top:58px;z-index:2;display:flex;gap:8px;overflow-x:auto;padding:6px 2px 12px;margin:0 -2px;background:var(--washi);-webkit-overflow-scrolling:touch;scrollbar-width:none}.gn-t::-webkit-scrollbar{display:none}.gn-t button{flex:none;border:1px solid var(--line);background:#fff;color:var(--ai);border-radius:999px;padding:8px 14px;font-size:13px;font-weight:700;font-family:inherit;cursor:pointer}.gn-t button.on{background:var(--ai);color:#fff;border-color:var(--ai)}.gn-h{display:flex;align-items:center;gap:10px;font-family:"Shippori Mincho","Noto Serif JP",serif;font-size:17px;color:var(--ai);letter-spacing:.12em;margin:18px 2px 10px}.gn-h::before{content:"";width:6px;height:6px;background:var(--kin);transform:rotate(45deg)}.gn-h::after{content:"";flex:1;height:1px;background:linear-gradient(90deg,var(--kin2),transparent)}
.ab-sec.t1 .ab-hero::after{background:linear-gradient(180deg,rgba(0,0,0,0) 50%,rgba(14,18,10,.5) 100%)}.ab-sec.t1 .ab-kj{color:rgba(255,255,255,.07)}.ab-sec.t1 .ab-ht h3{text-shadow:0 2px 14px rgba(0,0,0,.45)}
/* About Aso: text-only, colour luxury */
.ab-top{background:radial-gradient(120% 80% at 80% 15%,#2a2f4a 0%,#12152a 45%,#07080f 100%)!important;height:min(78vh,560px)!important}
.ab-top::before{content:"";position:absolute;inset:18px;border:1px solid rgba(214,189,142,.28);pointer-events:none;z-index:1}
.ab-top::after{background:none!important}
.ab-hero{height:clamp(220px,40vw,300px)!important;background:#0d0f18}
.ab-hero::before{content:"";position:absolute;inset:14px;border:1px solid rgba(214,189,142,.22);pointer-events:none;z-index:1}
.ab-hero::after{background:none!important}
.ab-sec.t0 .ab-hero{background:radial-gradient(90% 120% at 85% 0%,#5a1f1a 0%,#2a0f12 45%,#0e0709 100%)}
.ab-sec.t1 .ab-hero{background:radial-gradient(90% 120% at 85% 0%,#3a4a2a 0%,#1a2414 45%,#0a0e08 100%)}
.ab-sec.t2 .ab-hero{background:radial-gradient(90% 120% at 85% 0%,#2c2a4e 0%,#151429 45%,#08080f 100%)}
.ab-sec.t3 .ab-hero{background:radial-gradient(90% 120% at 85% 0%,#4a3a22 0%,#221a10 45%,#0d0a06 100%)}
.ab-sec.t4 .ab-hero{background:radial-gradient(90% 120% at 85% 0%,#4e1f2c 0%,#241016 45%,#0e070a 100%)}
.ab-sec.t5 .ab-hero{background:radial-gradient(90% 120% at 85% 0%,#1f3a44 0%,#0f1d22 45%,#060b0d 100%)}
.ab-sec .ab-kj{color:rgba(214,189,142,.08)!important}
.ab-sec .ab-ht h3{text-shadow:none!important}
/* ===== meihodo.com style alignment ===== */
:root{--washi:#f8f6f1;--paper:#fff;--sumi:#2c2c2c;--ai:#1c1c1c;--ai2:#2c2c2c;--kin:#d4af37;--kin2:#d4af37;--line:#e8e4d9;--mute:#7a7366}
body,button,input,select,textarea,.serif,.hd h1,.hd .brand,.qk-h,.em-hd b,.em-s h3,.ck-t,.ft-n,.ab-body,.ab-body p,.ab-ht h3,.ab-top-t,.ab-vt{font-family:"Noto Serif JP","Hiragino Mincho ProN","Yu Mincho",serif!important}
body::before{display:none}
.send,.g{background:#d4af37!important;color:#fff!important;border-radius:20px!important;border:none!important}
.qk-b button:not(.qk-ab),.pl,.msg-card,.em-card,.ck-r,.mc{background:#fff!important;border:1px solid #e8e4d9!important;border-radius:16px!important;box-shadow:0 10px 30px rgba(139,115,85,.08)!important}
.qk-ab{background:#1c1c1c!important}
.on{background:#1c1c1c!important;border-color:#1c1c1c!important}
.ft{color:#2c2c2c}
body .qk-b button.qk-ab{border-color:#1c1c1c!important;background-size:cover!important;background-position:center!important;position:relative;overflow:hidden;min-height:110px!important}
body .qk-b button.qk-ab[data-x="mh"],body .qk-b button.qk-ab+button.qk-ab[data-x="mh"]{background-image:linear-gradient(90deg,rgba(20,20,20,.82) 0%,rgba(20,20,20,.45) 60%,rgba(20,20,20,.25) 100%),url("https://www.meihodo.com/images/guest/btn-top.webp")!important}
body .qk-b button.qk-ab[data-i="ab"],body .qk-b button.qk-ab+button.qk-ab[data-i="ab"]{background-image:linear-gradient(90deg,rgba(20,20,20,.82) 0%,rgba(20,20,20,.45) 60%,rgba(20,20,20,.25) 100%),url("https://www.meihodo.com/images/guest/btn-about.webp")!important;background-position:center 55%!important}
.qk-ab .ql{color:#fff!important;text-shadow:0 1px 8px rgba(0,0,0,.4)}
.qk-ab::after{display:none!important}
.mh-ph{height:200px;margin:-16px -18px 16px;border-radius:16px 16px 0 0;background-size:cover;background-position:center}
.ck-g{display:grid!important;grid-template-columns:repeat(2,1fr)!important;gap:10px!important}
.ck-r.ck-ph{flex-direction:column!important;align-items:stretch!important;padding:0!important;overflow:hidden;position:relative;gap:0!important}
.ck-r.ck-ph i{display:block;height:96px;background-size:cover;background-position:center}
.ck-r.ck-ph span{padding:9px 10px 10px 34px;font-size:13.5px}
.ck-r.ck-ph input{position:absolute;left:10px;bottom:11px;margin:0;accent-color:#d4af37}
.ck-r.ck-ph:has(input:checked){outline:2px solid #d4af37;outline-offset:-2px}
.inf-b.inf-ask,#f-go{background:#d4af37!important;color:#fff!important;border:none!important;border-radius:20px!important}
.ab-top .ab-ph{background-size:auto 150%!important;background-position:35% 20%!important;background-repeat:no-repeat}
.ab-top .ab-ph::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,10,10,.35) 0%,rgba(10,10,10,.15) 40%,rgba(10,10,10,.75) 100%)}
.em-s{overflow:hidden;border-color:#e8e4d9!important;box-shadow:0 10px 30px rgba(139,115,85,.08)!important}
body .qk-b button.qk-ab::before{display:none!important}
#em .em-hd{position:sticky!important;top:0!important;z-index:20!important}
#em #em-x{font-size:14px!important;letter-spacing:.08em;padding:8px 16px!important;border-radius:20px!important;border:1px solid rgba(255,255,255,.55)!important;color:#fff!important;background:rgba(0,0,0,.25)!important}
#em.ab-mode .em-hd{background:linear-gradient(180deg,rgba(7,9,15,.9),rgba(7,9,15,.55))!important}
#em.ab-mode .ab-top{margin-top:0!important}
.gn-c{position:static!important;margin-bottom:6px}.gn-c button{font-size:14px!important;padding:9px 16px!important}.gn-f button{font-size:12.5px!important}
.pl-dist b+span+b{margin-left:3px}
/* Guest Services header: centred, prominent */
#intro .ck{display:flex!important;flex-direction:column!important;align-items:center!important;text-align:center!important;gap:10px!important;margin:4px 0 18px!important;padding:6px 0 18px!important;border-bottom:1px solid #e8e4d9;position:relative}
#intro .ck::after{content:"";position:absolute;left:50%;bottom:-4px;width:7px;height:7px;background:#d4af37;transform:translateX(-50%) rotate(45deg)}
#intro .ck-m{width:58px!important;height:58px!important;border-radius:50%!important;border:1px solid #d4af37!important;background:#1c1c1c!important;color:#d4af37!important;display:flex!important;align-items:center;justify-content:center;margin:0!important}
#intro .ck-m svg{width:26px!important;height:26px!important}
#intro .ck-t{font-family:"Noto Serif JP",serif!important;font-size:clamp(20px,5vw,26px)!important;font-weight:500!important;letter-spacing:.32em!important;color:#1c1c1c!important;text-transform:uppercase;margin-right:-.32em;line-height:1.3}
#intro .ck-s{display:flex;align-items:center;justify-content:center;gap:12px;margin-top:6px;font-size:13px!important;letter-spacing:.4em!important;color:#b8962e!important}
#intro .ck-s::before,#intro .ck-s::after{content:"";width:28px;height:1px;background:#d4af37}
#intro>p,#intro .intro-t,#intro .sm{text-align:center}
#intro,#intro *{text-align:center}
#gal-bar{position:sticky;top:0;z-index:50;display:flex;align-items:center;gap:12px;background:#b71c1c;color:#fff;padding:12px 16px;cursor:pointer;box-shadow:0 4px 14px rgba(0,0,0,.25);animation:galp 2s ease-in-out infinite}
#gal-bar .gb-i{font-size:22px}#gal-bar .gb-t{flex:1;min-width:0}#gal-bar b{display:block;font-size:15px;letter-spacing:.05em}#gal-bar small{display:block;font-size:12.5px;opacity:.92;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#gal-bar .gb-a{font-size:22px}
@keyframes galp{0%,100%{background:#b71c1c}50%{background:#8e1212}}
#gal-md{position:fixed;inset:0;z-index:9999;background:rgba(60,0,0,.82);display:flex;align-items:center;justify-content:center;padding:18px}
#gal-md .gm-in{background:#fff;border-radius:18px;max-width:460px;width:100%;max-height:90vh;overflow:auto;padding:26px 22px 20px;text-align:center;border-top:8px solid #b71c1c}
#gal-md .gm-ic{width:64px;height:64px;margin:0 auto 10px;border-radius:50%;background:#b71c1c;color:#fff;font-size:34px;line-height:64px}
#gal-md .gm-k{font-size:12px;letter-spacing:.3em;color:#b71c1c;font-weight:700}
#gal-md h2{margin:8px 0 12px;font-size:22px;color:#1c1c1c}
#gal-md p{font-size:16px;line-height:1.8;color:#222;text-align:left;margin:0 0 12px}
#gal-md .gm-ja{font-size:13px;color:#666;border-top:1px solid #eee;padding-top:10px}
#gal-md .gm-by{font-size:12px;color:#888;margin-bottom:14px}
#gal-md button,#gal-md .gm-119{display:block;width:100%;box-sizing:border-box;padding:14px;border-radius:12px;font-size:16px;margin-top:8px;text-decoration:none;font-family:inherit}
#gal-md .gm-ok{background:#b71c1c;color:#fff;border:none;font-weight:700}
#gal-md .gm-msg{background:#fff;color:#1c1c1c;border:1px solid #ccc}
#gal-md .gm-119{color:#b71c1c;border:1px solid #b71c1c}

.rs-lead{text-align:center;font-size:14px;color:#6b6b6b;margin:6px 0 14px;letter-spacing:.06em}
.rs-mn{display:grid;gap:12px}
.rs-m{display:flex;align-items:center;gap:16px;width:100%;text-align:left;background:#fff;border:1px solid #e8e1d0;border-radius:16px;padding:18px 18px;font-family:inherit;color:#1c1c1c;cursor:pointer;box-shadow:0 2px 10px rgba(0,0,0,.04)}
.rs-m i{flex:none;width:48px;height:48px;border-radius:50%;background:#1c1c1c;color:#d4af37;display:flex;align-items:center;justify-content:center}
.rs-m i svg{width:24px;height:24px}
.rs-m span{flex:1;min-width:0}.rs-m b{display:block;font-size:17px;letter-spacing:.08em;font-weight:600}.rs-m small{display:block;font-size:12px;color:#7a7a7a;margin-top:4px}
.rs-m em{font-style:normal;font-size:26px;color:#d4af37;line-height:1}
.rs-note{font-size:13px;color:#6b6b6b;background:#fff;border-left:3px solid #d4af37;border-radius:0 10px 10px 0;padding:10px 14px;margin:4px 0 12px;line-height:1.7}
.rs-bk{display:block;margin:22px auto 8px;background:none;border:1px solid #1c1c1c;border-radius:999px;padding:10px 22px;font-family:inherit;font-size:14px;color:#1c1c1c;cursor:pointer}
body .qk-b button.qk-ab[data-i="vl"]{background-image:linear-gradient(90deg,rgba(20,20,20,.85) 0%,rgba(20,20,20,.55) 60%,rgba(20,20,20,.35) 100%),url("https://www.meihodo.com/images/guest/btn-villa.webp")!important}
.vl-lead{font-size:13px;color:#6b6b6b;line-height:1.8;margin:4px 2px 14px}
.vl-c{background:#fff;border:1px solid #e8e4d9;border-radius:16px;overflow:hidden;margin-bottom:14px;box-shadow:0 8px 24px rgba(139,115,85,.07)}
.vl-ph{height:190px;background:#eee center/cover no-repeat}
.vl-b{padding:14px 16px 16px}
.vl-b h4{display:flex;align-items:baseline;gap:10px;margin:0;font-size:17px;letter-spacing:.06em}
.vl-b h4 span{font-size:13px;color:#b8962e;font-family:"Cormorant Garamond",serif;letter-spacing:.1em}
.vl-m{font-size:11.5px;color:#8a8a8a;margin:4px 0 10px;letter-spacing:.04em}
.vl-b ol{margin:0;padding-left:20px}.vl-b li{font-size:14px;line-height:1.75;margin:0 0 8px}.vl-b li::marker{color:#b8962e;font-weight:700}
.vl-n{background:#fbf6ea;border-left:3px solid #b33a2e;border-radius:0 8px 8px 0;padding:8px 12px;font-size:13px;line-height:1.7;margin-top:6px}.vl-n b{display:block;font-size:11px;color:#b33a2e;letter-spacing:.1em}
.vl-a{display:inline-block;margin-top:10px;font-size:13px;color:#1c1c1c;border-bottom:1px solid #d4af37;text-decoration:none}

body{animation:mhIn .35s ease-out both}@keyframes mhIn{from{opacity:0}to{opacity:1}}
.m .t .rd{font-weight:700;opacity:1}
.m .og{display:block;font-size:12px;opacity:.65;margin-top:4px;white-space:pre-wrap}

/* ASO v2 (和紙×朱) */
#em:has(.a2){background:#f4efe4!important}
#em:has(.a2) .em-hd{background:rgba(244,239,228,.94)!important;color:#23201b!important;box-shadow:0 1px 0 #ddd3be!important;border:0!important;-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
#em:has(.a2) .em-hd b{font-size:13px!important;letter-spacing:.3em!important;font-weight:500!important;color:#23201b!important}
#em:has(.a2) #em-x{color:#23201b!important;border-color:#b9ad92!important;background:transparent!important}
.a2{margin:-14px -14px -40px;background:#f4efe4;color:#23201b;font-family:"Noto Serif JP","Hiragino Mincho ProN","Yu Mincho",serif;overflow:hidden}
.a2 *{box-sizing:border-box}
.a2-top{position:relative;height:min(66vh,480px);overflow:hidden;background:#1b2430}
.a2-img{position:absolute;inset:0;background-size:auto 135%;background-position:38% 30%;background-repeat:no-repeat}
.a2-sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.28) 0%,rgba(0,0,0,0) 35%,rgba(0,0,0,.55) 100%)}
.a2-in{position:absolute;left:26px;right:26px;bottom:26px}
.a2-eye{display:block;font-family:"Noto Sans JP",system-ui,sans-serif;font-size:10px;letter-spacing:.5em;font-weight:500;color:#9a7b3c}
.a2-top .a2-eye,.a2-top .a2-tag{color:#f0dcae}
.a2-top h2{margin:10px 0 0;font-weight:500;font-size:clamp(64px,24vw,92px);line-height:1;letter-spacing:.16em;color:#fff}
.a2-tag{margin-top:14px;font-size:14px;letter-spacing:.3em;line-height:1.6}
.a2[lang=ja] .a2-tag,.a2[lang^=zh] .a2-tag{letter-spacing:.5em}
.a2-st{display:flex;padding:0 26px}
.a2-st div{flex:1;padding:22px 0 4px 12px;border-left:1px solid #d8cdb6;min-width:0}
.a2-st div:first-child{border-left:0;padding-left:0}
.a2-st b,.a2-fact b{display:block;font-weight:400;font-size:25px;line-height:1.1;color:#23201b;white-space:nowrap}
.a2-st b i,.a2-fact b i{font-style:normal;font-size:12px;margin-left:3px}
.a2-st small{display:block;margin-top:6px;font-family:"Noto Sans JP",system-ui,sans-serif;font-size:10px;line-height:1.5;color:#9a7b3c}
.a2-idx{padding:34px 26px 10px}
.a2-idx .a2-eye{margin-bottom:8px}
.a2-idx button{display:flex;align-items:baseline;gap:14px;width:100%;padding:13px 0;border:0;border-bottom:1px solid #ddd3be;border-radius:0;background:transparent;font:inherit;font-size:16px;letter-spacing:.08em;color:#23201b;text-align:left;cursor:pointer}
.a2-idx button span{font-family:"Noto Sans JP",system-ui,sans-serif;font-size:12px;letter-spacing:.1em;width:22px;flex:none;color:#a5322a}
.a2-idx button em{margin-left:auto;font-style:normal;font-size:12px;color:#a5322a}
.a2-ch{padding:54px 26px 8px}
.a2-hd{display:flex;align-items:center;gap:14px}
.a2-no{font-size:54px;font-weight:300;line-height:1;color:#a5322a}
.a2-ln{flex:1;height:1px;background:#d2c6ac}
.a2-seal{width:34px;height:34px;display:flex;align-items:center;justify-content:center;font-size:19px;font-weight:500;border-radius:3px;color:#a5322a;border:1.5px solid #a5322a}
.a2-ch h3{margin:20px 0 0;font-size:25px;font-weight:500;letter-spacing:.12em;line-height:1.5;color:#23201b}
.a2[lang=ja] .a2-ch h3,.a2[lang^=zh] .a2-ch h3{letter-spacing:.2em}
.a2-en{margin-top:6px;font-family:"Noto Sans JP",system-ui,sans-serif;font-size:9.5px;letter-spacing:.42em;text-transform:uppercase;color:#9a7b3c}
.a2-ch p{margin:18px 0 0;font-size:15.5px;line-height:2.05;letter-spacing:.03em;color:#3a352d}
.a2-ch p.a2-lead{margin-top:24px;font-size:17px;line-height:1.8;color:#23201b;font-weight:500}
.a2-fact{margin-top:26px;padding:4px 0 4px 18px;border-left:2px solid #a5322a}
.a2-fact b{font-size:36px;line-height:1.15}
.a2-fact b i{font-size:15px;margin-left:4px}
.a2-fact small{display:block;margin-top:6px;font-family:"Noto Sans JP",system-ui,sans-serif;font-size:11.5px;letter-spacing:.06em;color:#7d7566}
.a2-sp{margin-top:20px}
.a2-sp>div{position:relative;padding:16px 0 16px 38px;border-bottom:1px solid #ddd3be}
.a2-sp>div>span{position:absolute;left:0;top:18px;width:24px;height:24px;border:1px solid #a5322a;border-radius:50%;color:#a5322a;font-family:"Noto Sans JP",system-ui,sans-serif;font-size:11px;display:flex;align-items:center;justify-content:center}
.a2-sp b{display:block;font-size:17px;font-weight:500;letter-spacing:.08em;color:#23201b}
.a2-sp p{margin:6px 0 0;font-size:14.5px;line-height:1.9}
.a2-ch p.a2-note{margin-top:20px;padding:12px 14px;background:#ebe3d1;border-radius:6px;font-family:"Noto Sans JP",system-ui,sans-serif;font-size:12.5px;line-height:1.8;color:#5a5345}
.a2-gl{margin:20px 0 0}
.a2-gl dt{margin-top:18px;font-size:16px;font-weight:500;letter-spacing:.06em;color:#a5322a}
.a2-gl dd{margin:4px 0 0;font-size:14.5px;line-height:1.9;color:#3a352d}
.a2-end{padding:56px 0 44px;text-align:center;letter-spacing:.5em;font-size:16px;color:#a5322a}
.a2-end i{display:block;width:40px;height:1px;background:#a5322a;margin:0 auto 18px}
.a2-end small{display:block;margin-top:10px;font-family:"Noto Sans JP",system-ui,sans-serif;font-size:9.5px;letter-spacing:.5em;color:#9a7b3c}

/* GUEST v3: 全体見直し(金のまま) */
#intro .ck{display:none!important}
#intro{padding-top:24px!important}
.qk-b button:not(.qk-ab) .qi{background:transparent!important;border:1px solid #d4af37!important;color:#b8962e!important}
.qk-b button:not(.qk-ab){word-break:keep-all;overflow-wrap:anywhere;text-wrap:balance}
#em:has(.mh-map){background:#f4efe4!important}
#em:has(.mh-map) .em-in{counter-reset:mh}
#em:has(.mh-map) .em-hd{background:rgba(244,239,228,.94)!important;color:#23201b!important;box-shadow:0 1px 0 #ddd3be!important;border:0!important;-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px)}
#em:has(.mh-map) .em-hd b{font-size:13px!important;letter-spacing:.3em!important;font-weight:500!important;color:#23201b!important}
#em:has(.mh-map) #em-x{color:#23201b!important;border-color:#b9ad92!important;background:transparent!important}
#em:has(.mh-map) .em-s.mh-map{background:#fbf8f1!important;border:1px solid #ddd3be!important;box-shadow:none!important;border-radius:8px!important;margin-bottom:8px!important}
#em:has(.mh-map) .em-s:not(.mh-map){counter-increment:mh;background:transparent!important;border:0!important;border-bottom:1px solid #d2c6ac!important;border-radius:0!important;box-shadow:none!important;padding:34px 8px 28px!important;margin:0!important;overflow:visible!important}
#em:has(.mh-map) .em-s:not(.mh-map) .mh-ph{margin:0 0 20px!important;border-radius:4px!important;height:clamp(190px,52vw,300px)!important}
#em:has(.mh-map) .em-s:not(.mh-map) h3{display:block!important;margin:0 0 12px!important;font-size:22px!important;font-weight:500!important;letter-spacing:.14em!important;line-height:1.5;color:#23201b!important}
#em:has(.mh-map) .em-s:not(.mh-map) h3::before{content:counter(mh,decimal-leading-zero)!important;display:block!important;width:auto!important;height:auto!important;background:none!important;transform:none!important;font-size:34px;font-weight:300;line-height:1;letter-spacing:0;color:#b8962e;margin-bottom:10px}
#em:has(.mh-map) .em-s:not(.mh-map) p{font-size:15px!important;line-height:2!important;letter-spacing:.03em;color:#3a352d!important}
#qk.g3on .qk-h{display:none!important}
#qk .g3-sec{display:flex;align-items:center;gap:10px;margin:26px 2px 10px;font-size:13px;letter-spacing:.22em;color:#8a6f2c;font-weight:500}
#qk .g3-sec::after{content:"";flex:1;height:1px;background:linear-gradient(90deg,#d8c38a,transparent)}
#qk .g3-card{display:block!important;background:#fff;border:1px solid #e9e2d0;border-radius:16px;box-shadow:0 6px 18px rgba(40,30,10,.06);overflow:hidden;margin:0!important;padding:0!important}
body #qk .g3-card button{display:flex!important;flex-direction:row!important;align-items:center!important;justify-content:flex-start!important;gap:14px!important;width:100%!important;min-height:0!important;height:auto!important;margin:0!important;padding:14px 14px 14px 16px!important;border:0!important;border-top:1px solid #f0eadb!important;border-radius:0!important;box-shadow:none!important;background:#fff!important;text-align:left!important;color:#1c1b19!important;white-space:normal!important}
body #qk .g3-card button:first-child{border-top:0!important}
body #qk .g3-card button:active{background:#fbf7ec!important}
body #qk .g3-card button .qi{flex:none!important;width:46px!important;height:46px!important;margin:0!important;border-radius:50%!important;border:1px solid #c9a85a!important;background:#fbf7ec!important;display:grid!important;place-items:center!important}
body #qk .g3-card button .qi svg{width:22px!important;height:22px!important}
#qk .g3-t{flex:1;min-width:0;display:block}
body #qk .g3-card button .ql{display:block!important;font-size:17px!important;font-weight:600!important;letter-spacing:.06em!important;line-height:1.45!important;margin:0!important;text-align:left!important}
#qk .g3-d{display:block;font:12px/1.6 -apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP",sans-serif!important;color:#7a7264;margin-top:2px;letter-spacing:.02em}
#qk .g3-c{flex:none;color:#c9a85a;font:18px Georgia,serif!important}
#em.g3p{background:#f6f3ec!important}
#em.g3p .em-hd.inf{display:flex!important;align-items:center!important;justify-content:flex-start!important;gap:14px!important;background:#141b2b!important;color:#f4ecd8!important;padding:14px 16px 16px!important;border:0!important;border-radius:0!important;box-shadow:0 6px 18px rgba(20,27,43,.18)!important}
#em.g3p .em-hd.inf #em-x{order:-1;flex:none;border:1px solid rgba(201,168,90,.7)!important;background:transparent!important;color:#f4ecd8!important;border-radius:99px!important;padding:7px 14px!important;font-size:13px!important}
#em.g3p .em-hd.inf b{display:block;font-size:20px!important;font-weight:500!important;letter-spacing:.18em!important;line-height:1.4;color:#f4ecd8!important}
#em.g3p .em-hd.inf b::before{content:"MEIHODO";display:block;font:10px Georgia,serif;letter-spacing:.5em;color:#c9a85a;margin-bottom:3px}
#em.g3p .em-s{background:#fff!important;border:1px solid #e9e2d0!important;border-radius:16px!important;box-shadow:0 6px 18px rgba(40,30,10,.06)!important;padding:18px 16px!important;margin-top:16px!important}
#em.g3p .em-s.g3-lead{background:transparent!important;border:0!important;box-shadow:none!important;padding:8px 6px 0!important;overflow:visible!important}
#em.g3p .em-s.g3-lead>p{font-size:15px!important;line-height:2!important;letter-spacing:.04em;margin:0!important;color:#1c1b19!important}
#em.g3p .em-s.g3-lead>p:first-child::after{content:"";display:block;width:44px;height:1px;background:#c9a85a;margin:14px 0 0}
#em.g3p .tx-r{display:grid!important;grid-template-columns:1fr 1fr!important;gap:12px 10px!important;margin:0 0 14px!important}
@media(max-width:420px){#em.g3p .tx-r{grid-template-columns:1fr!important}}
#em.g3p .tx-l{display:block!important;font:700 12px -apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP",sans-serif!important;color:#8a6f2c!important;letter-spacing:.14em!important;margin:0 0 14px!important}
#em.g3p .tx-r .tx-l{margin:0!important}
#em.g3p .tx-l select,#em.g3p .tx-l input:not([type=radio]):not([type=checkbox]),#em.g3p .tx-l textarea{display:block;width:100%!important;margin-top:7px!important;border:1px solid #ddd3b8!important;border-radius:12px!important;background-color:#fdfbf5!important;padding:12px 14px!important;font-size:17px!important;color:#1c1b19!important;letter-spacing:0!important;font-weight:400!important}
#em.g3p .tx-l .tm{display:flex;align-items:center;gap:8px;margin-top:7px}
#em.g3p .tx-l .tm select{margin-top:0!important}
#em.g3p .g3-chips{display:flex;gap:8px;margin-top:7px}
#em.g3p .g3-chips button{flex:1;border:1px solid #ddd3b8!important;border-radius:12px!important;background:#fdfbf5!important;padding:11px 0!important;font-size:16px!important;color:#1c1b19!important;font-weight:400!important;letter-spacing:0!important}
#em.g3p .g3-chips button.on{background:#141b2b!important;color:#f4ecd8!important;border-color:#141b2b!important}
#em.g3p #f-go,#em.g3p .inf-b.inf-ask{display:block!important;width:100%!important;margin-top:18px!important;background:#141b2b!important;color:#f4ecd8!important;border:0!important;border-radius:12px!important;padding:16px!important;font-size:16px!important;letter-spacing:.24em!important;box-shadow:inset 0 0 0 1px rgba(201,168,90,.6)!important}
#em.g3p .g3-nt{font:11px/1.8 -apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP",sans-serif!important;color:#7a7264;text-align:center;margin:12px 0 0}
#em.g3p .g3-map-w{background:#fbf8f1;border:1px solid #ddd3be;border-radius:14px;overflow:hidden;margin-top:16px}
#em.g3p .g3-map-h{display:flex;align-items:center;gap:8px;padding:10px 12px;border-bottom:1px solid #e9e2d0}
#em.g3p .g3-map-h b{flex:1;font-size:13px;font-weight:500;letter-spacing:.14em;color:#8a6f2c}
#em.g3p .g3-map-h button{border:1px solid #ddd3b8!important;background:#fff!important;color:#1c1b19!important;border-radius:99px!important;padding:6px 12px!important;font-size:12px!important}
#em.g3p .g3-map-h button.on{background:#141b2b!important;color:#f4ecd8!important;border-color:#141b2b!important}
#em.g3p .g3-map{height:400px;background:#e8e4d6;z-index:0}
#em.g3p .g3-map-n{font:11px/1.7 -apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP",sans-serif!important;color:#7a7264;padding:8px 12px;margin:0}
.g3-pin{width:26px;height:26px;border-radius:50%;background:#fbf7ec;border:1.5px solid #a8842c;color:#7a5f1c;font:13px/23px Georgia,serif;text-align:center;box-shadow:0 2px 6px rgba(0,0,0,.3)}
.g3-pin.h{width:34px;height:34px;background:#141b2b;border:2px solid #c9a85a;color:#f4ecd8;font:15px/30px "Noto Serif JP",serif}
.g3-pop b{display:block;font-size:14px;margin-bottom:2px}.g3-pop small{display:block;color:#7a7264;font-size:12px;margin-bottom:6px}
.g3-pop button{border:0;background:#141b2b;color:#f4ecd8;border-radius:99px;padding:7px 14px;font-size:12px}
#em.g3p .pl .g3-no{display:inline-block;width:26px;height:26px;margin-right:9px;border-radius:50%;border:1px solid #a8842c;background:#fbf7ec;color:#7a5f1c;font:14px/24px Georgia,serif!important;text-align:center;vertical-align:2px}
#em.g3p .pl.g3-hl{box-shadow:0 0 0 2px #c9a85a,0 10px 30px rgba(139,115,85,.2)!important;transition:box-shadow .3s}
#em.g3p .pl .g3-loc{background:#fff!important;color:#7a5f1c!important;border:1px solid #a8842c!important}
#em.g3p .pl .g3-gm{margin-top:12px;border:1px solid #ddd3be;border-radius:12px;overflow:hidden;height:260px;background:#e8e4d6}
#em.g3p .pl .g3-gm iframe{display:block;width:100%;height:100%;border:0}
#em.g3p .g3-pr{margin-top:14px}
#em.g3p .g3-pr h4{margin:16px 0 6px;font-size:14px;font-weight:600;letter-spacing:.12em;color:#1c1b19;display:flex;align-items:baseline;gap:8px}
#em.g3p .g3-pr h4 small{font:11px -apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP",sans-serif;color:#7a7264;letter-spacing:0;font-weight:400}
#em.g3p .g3-pr table{width:100%;border-collapse:collapse;background:#fff;border:1px solid #e9e2d0;border-radius:12px;overflow:hidden}
#em.g3p .g3-pr td{padding:9px 12px;border-top:1px solid #f0eadb;font-size:14px;vertical-align:baseline}
#em.g3p .g3-pr tr:first-child td{border-top:0}
#em.g3p .g3-pr td:first-child{white-space:nowrap;font-family:Georgia,serif;width:1%}
#em.g3p .g3-pr td:nth-child(2){font:12px/1.5 -apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP",sans-serif;color:#7a7264}
#em.g3p .g3-pr td:last-child{text-align:right;white-space:nowrap;font-family:Georgia,serif;color:#7a5f1c}
#em.g3p .g3-pr .g3-fn{font:12px/1.8 -apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP",sans-serif;color:#5d564a;margin:10px 2px 0;padding:0;list-style:none}
#em.g3p .g3-pr .g3-fn li{padding-left:1em;text-indent:-1em}
#em.g3p .g3-warn{background:#fbf6e6;border:1px solid #d8c38a;border-radius:12px;padding:12px 14px;margin:4px 0 16px;font:13px/1.85 -apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP",sans-serif;color:#3a352d}
#em.g3p .g3-warn b{display:block;font-size:13px;color:#7a5f1c;letter-spacing:.06em;margin-bottom:4px}

/* night mode: keep the page light so text stays readable */
:root{color-scheme:only light}
html,body{color-scheme:only light}

/* Instagram (small link above the footer) */
#qk .g3-ig{display:flex;align-items:center;justify-content:center;gap:7px;margin:26px auto 0;padding:8px 12px;width:max-content;max-width:100%;text-decoration:none;color:#8a6f2c;font-size:12.5px;letter-spacing:.14em;-webkit-tap-highlight-color:transparent}
#qk .g3-ig i{font-style:normal;letter-spacing:.06em;color:#8f8a7c}
#qk .g3-ig:active{opacity:.6}

#qk .g3 .em-card.g3-emc{margin:28px 0 0}
</style>
</head>
<body>
<? if (!ok) { ?>
<div class="err">このQRコードは無効です。<br>This QR code is not valid.<br>请联系工作人员。</div>
<? } else { ?>
<div class="hd<? if (ph) { ?> hdp<? } ?>">
  <div class="brand" style="font-size:clamp(14px,1.5vw,18px)">MEIHODO 鳴鳳堂</div>
  <h1 id="bn" style="font-size:clamp(38px,5.2vw,60px);letter-spacing:.12em;margin-top:8px"><?= nm ?></h1>
  <div class="langs" id="langs"></div>
</div>
<div class="wrap">
  <div class="intro" id="intro"></div>
  <div class="urgent" id="urgent"></div><div class="qk" id="qk"></div>
  <div class="list" id="list"></div>
</div>
<div class="bar"><button type="button" class="emb" id="emb"></button><div class="in">
  <textarea id="tx" rows="1"></textarea>
  <button class="send" id="send"></button>
</div></div>
<div class="toast" id="toast"></div>
<script>(function(){try{var si=window.setInterval,last=0;function mark(){last=Date.now();}document.addEventListener('scroll',mark,{capture:true,passive:true});window.addEventListener('touchmove',mark,{passive:true});window.addEventListener('wheel',mark,{passive:true});window.setInterval=function(fn,ms){if(typeof fn!=='function'||!(Number(ms)<5000))return si.apply(window,arguments);var a=Array.prototype.slice.call(arguments,2);return si(function(){if(document.hidden||Date.now()-last<350)return;fn.apply(window,a);},ms);};}catch(e){}})();

window.__IV=[];(function(){var si=window.setInterval;window.setInterval=function(f,ms){try{if(typeof f==="function")window.__IV.push({f:f,ms:+ms||0});}catch(e){}return si.apply(window,arguments);};})();window.__lgAll=function(){for(var r=0;r<2;r++)(window.__IV||[]).forEach(function(x){if(x.ms>0&&x.ms<=5000){try{x.f();}catch(e){}}});};
var PH=<?!= JSON.stringify(ph) ?>;if(PH){var hd0=document.querySelector(".hd");if(hd0)hd0.style.backgroundImage="linear-gradient(rgba(12,18,34,.35),rgba(12,18,34,.72)),url("+PH+")";}
var B=<?!= JSON.stringify(b) ?>,K=<?!= JSON.stringify(k) ?>,NM=<?!= JSON.stringify(nm) ?>,EN=<?!= JSON.stringify(en) ?>;
var L={
 ja:{lb:"日本語",intro:"ご滞在中のご用件やご質問を、こちらからスタッフへお送りいただけます。",sm:"スタッフが確認しだいお返事いたします。返信はこのページに表示されます(このページを開いたままにするか、後でもう一度QRコードを読み込んでください)。",urg:"火災・けが・急病など緊急の場合は、119番へ通報してください。",ph:"メッセージを入力",send:"送信",empty:"まだメッセージはありません。",staff:"鳴鳳堂スタッフ",sent:"送信しました",fail:"送信できませんでした。もう一度お試しください。",many:"送信が多すぎます。少し時間をおいてください。"},
 en:{lb:"English",intro:"Send a message to our staff about anything you need during your stay.",sm:"We will reply as soon as we see it. Replies appear on this page (keep it open, or scan the QR code again later).",urg:"In an emergency (fire, injury, sudden illness), call 119.",ph:"Type a message",send:"Send",empty:"No messages yet.",staff:"Meihodo staff",sent:"Sent",fail:"Could not send. Please try again.",many:"Too many messages. Please wait a little."},
 zh:{lb:"简体中文",intro:"住宿期间如有任何需要或问题,可以在这里给工作人员发送消息。",sm:"工作人员看到后会尽快回复。回复会显示在本页面(请保持页面打开,或稍后再次扫描二维码)。",urg:"如遇火灾、受伤、急病等紧急情况,请拨打119。",ph:"输入消息",send:"发送",empty:"还没有消息。",staff:"鸣凤堂工作人员",sent:"已发送",fail:"发送失败,请重试。",many:"发送过多,请稍后再试。"},
 "zh-TW":{lb:"繁體中文",intro:"住宿期間如有任何需要或問題,可以在這裡傳送訊息給工作人員。",sm:"工作人員看到後會盡快回覆。回覆會顯示在本頁面(請保持頁面開啟,或稍後再次掃描QR碼)。",urg:"如遇火災、受傷、急病等緊急情況,請撥打119。",ph:"輸入訊息",send:"傳送",empty:"還沒有訊息。",staff:"鳴鳳堂工作人員",sent:"已傳送",fail:"傳送失敗,請重試。",many:"傳送過多,請稍後再試。"},
 ko:{lb:"한국어",intro:"숙박 중 필요하신 사항이나 문의를 여기에서 직원에게 보내실 수 있습니다.",sm:"확인하는 대로 답장드리겠습니다. 답장은 이 페이지에 표시됩니다(페이지를 열어 두시거나 나중에 QR 코드를 다시 스캔해 주세요).",urg:"화재·부상·급병 등 긴급 상황에는 119에 신고해 주세요.",ph:"메시지 입력",send:"보내기",empty:"아직 메시지가 없습니다.",staff:"메이호도 직원",sent:"보냈습니다",fail:"보내지 못했습니다. 다시 시도해 주세요.",many:"메시지가 너무 많습니다. 잠시 후 다시 시도해 주세요."}
};
var ORD=["en","ja","zh","zh-TW","ko"];
function pickLang(){try{var s=localStorage.getItem("mh_lang");if(s&&L[s])return s;}catch(e){}var n=(navigator.language||"en").toLowerCase();if(n.indexOf("ja")===0)return "ja";if(n.indexOf("zh-tw")===0||n.indexOf("zh-hk")===0||n.indexOf("zh-hant")===0)return "zh-TW";if(n.indexOf("zh")===0)return "zh";if(n.indexOf("ko")===0)return "ko";return "en";}
var LG=pickLang(),MS=[],busy=false;
function $(i){return document.getElementById(i);}
function esc(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function T(k){return (L[LG]||L.en)[k];}
function toast(m){var t=$("toast");t.textContent=m;t.classList.add("on");clearTimeout(toast.h);toast.h=setTimeout(function(){t.classList.remove("on");},2200);}
function tm(ms){var d=new Date(ms);return (d.getMonth()+1)+"/"+d.getDate()+" "+("0"+d.getHours()).slice(-2)+":"+("0"+d.getMinutes()).slice(-2);}
function ui(){var _e;
  if(_e=$("bn"))_e.textContent=LG==="ja"?NM:(EN||NM);
  if(_e=$("langs"))_e.innerHTML=ORD.map(function(l){return '<button type="button" data-l="'+l+'" class="'+(l===LG?"on":"")+'">'+L[l].lb+"</button>";}).join("");
  if(_e=$("intro"))_e.innerHTML=esc(T("intro"))+"<small>"+esc(T("sm"))+"</small>";
  if(_e=$("urgent"))_e.textContent=T("urg");
  if(_e=$("tx"))_e.placeholder=T("ph");if(_e=$("send"))_e.textContent=T("send");
  document.documentElement.lang=LG;
  draw();
}
function draw(){
  var el=$("list");
  if(!MS.length){el.innerHTML='<div class="empty">'+esc(T("empty"))+"</div>";return;}
  el.innerHTML=MS.map(function(m){return '<div class="m '+m.d+'">'+(m.d==="s"?'<span class="who">'+esc(T("staff"))+"</span>":"")+esc(m.t)+'<span class="t">'+tm(m.at)+"</span></div>";}).join("");
}
function got(r,scroll){
  if(r&&r.err){if(r.err==="many")toast(T("many"));return;}
  var n=(r&&r.msgs)||[],grew=n.length!==MS.length;MS=n;draw();
  if((grew||scroll)&&n.length)setTimeout(function(){window.scrollTo(0,document.body.scrollHeight);},30);
}
function poll(sc){google.script.run.withSuccessHandler(function(r){got(r,sc);}).withFailureHandler(function(){}).guestPoll({b:B,k:K});}
function send(){
  var v=$("tx").value.trim();if(!v||busy)return;busy=true;$("send").disabled=true;
  google.script.run.withSuccessHandler(function(r){busy=false;$("send").disabled=false;if(r&&r.err){got(r);return;}$("tx").value="";fit();toast(T("sent"));got(r,true);})
   .withFailureHandler(function(){busy=false;$("send").disabled=false;toast(T("fail"));})
   .guestSend({b:B,k:K,text:v,lang:LG});
}
function fit(){var t=$("tx");t.style.height="auto";t.style.height=Math.min(140,t.scrollHeight)+"px";}
$("send").onclick=send;
$("tx").addEventListener("input",fit);
$("langs").addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;LG=b.getAttribute("data-l");try{localStorage.setItem("mh_lang",LG);}catch(x){}try{ui();}catch(er){try{console.error(er);}catch(z){}}try{window.__lgAll();}catch(x){}var L1=LG;[300,1200,3000].forEach(function(ms){setTimeout(function(){if(LG===L1){try{ui();window.__lgAll();}catch(x){}}},ms);});});
var EM={
ja:{b:"緊急時のご案内",t:"緊急時のご案内",c:"閉じる",s:[
["緊急電話(無料・24時間)",[{n:"119",d:"火事・救急車(急病・大けが)",tel:"119"},{n:"110",d:"警察(事件・事故・盗難)",tel:"110"},"電話では「鳴鳳堂(めいほうどう)に宿泊しています」とお伝えください。通報したら、鳴鳳堂スタッフにもご連絡ください。"]],
["鳴鳳堂 緊急連絡先",[{n:"0967-24-5090",tel:"0967245090"},{n:"080-9242-8136",tel:"08092428136"},"鳴鳳堂の住所:熊本県阿蘇市永草1943-28(119番・110番ではこの住所を伝えてください)"]],
["最寄りの病院",[{n:"阿蘇医療センター",d:"熊本県阿蘇市黒川1266(救急告示病院・災害拠点病院)",tel:"0967340311",tn:"0967-34-0311"},{n:"熊本赤十字病院",d:"熊本市東区長嶺南2-1-1(救命救急センター・車で約1時間)",tel:"0963842111",tn:"096-384-2111"},"夜間・休日は、受診の前に必ず病院へお電話ください。"]],
["相談窓口(24時間)",[{n:"#7119",d:"熊本県救急安心センター:救急車を呼ぶか・病院へ行くか迷ったとき(日本語)",tel:"#7119"},{n:"050-3816-2787",d:"Japan Visitor Hotline:英語・中国語・韓国語で病気や災害の相談ができます",tel:"05038162787"}]],
["地震のとき",["揺れている間は、机の下などで頭を守ってください。","慌てて外に飛び出さないでください。","揺れがおさまったら火の元を確認し、靴を履いて出口を確保してください。","割れたガラスや落ちた物に注意し、スタッフの案内に従ってください。"]],
["火事のとき",["大声で周りに知らせ、119番に通報してください。","煙を吸わないよう、ハンカチなどで口と鼻を覆い、姿勢を低くして外へ避難してください。","一度避難したら、建物には戻らないでください。","避難したら、鳴鳳堂スタッフにご連絡ください。"]],
["大雨・台風・阿蘇山の噴火",["大雨や台風のときは、不要な外出を控えてお部屋でお待ちください。","避難の指示が出た場合や阿蘇山の噴火情報が出た場合は、スタッフの案内に従ってください。","最新情報は NHK WORLD-JAPAN や、観光庁のアプリ「Safety tips」で確認できます。"]],
["停電・断水・その他",["停電や断水、設備の故障などは、このページのメッセージか上の緊急連絡先でスタッフにお知らせください。"]]]},
en:{b:"Emergency information",t:"Emergency information",c:"Close",s:[
["Emergency calls (free, 24 hours)",[{n:"119",d:"Fire / Ambulance (sudden illness, serious injury)",tel:"119"},{n:"110",d:"Police (crime, accident, theft)",tel:"110"},"Tell them: \"I am staying at Meihodo (May-hoe-doe).\" After calling, please also contact Meihodo staff."]],
["Meihodo emergency contact",[{n:"0967-24-5090",tel:"0967245090"},{n:"080-9242-8136",tel:"08092428136"},"Meihodo address: 1943-28 Nagakusa, Aso City, Kumamoto (tell this address when calling 119/110)"]],
["Nearest hospitals",[{n:"Aso Medical Center (阿蘇医療センター)",d:"1266 Kurokawa, Aso City (emergency hospital, disaster base hospital)",tel:"0967340311",tn:"0967-34-0311"},{n:"Japanese Red Cross Kumamoto Hospital (熊本赤十字病院)",d:"2-1-1 Nagaminemiami, Higashi-ku, Kumamoto City (critical care center, about 1 hour by car)",tel:"0963842111",tn:"096-384-2111"},"At night or on holidays, please call the hospital before going."]],
["Help lines (24 hours)",[{n:"050-3816-2787",d:"Japan Visitor Hotline: help in English, Chinese and Korean for illness, accidents and disasters",tel:"05038162787"},{n:"#7119",d:"Kumamoto medical advice line (Japanese): whether to call an ambulance or see a doctor",tel:"#7119"}]],
["Earthquake",["While shaking, protect your head under a table or desk.","Do not rush outside.","When the shaking stops, check for fire, put on shoes and secure your exit.","Watch out for broken glass and fallen objects, and follow staff instructions."]],
["Fire",["Shout to alert others and call 119.","Cover your nose and mouth, stay low to avoid smoke, and get outside.","Once outside, do not go back into the building.","Please contact Meihodo staff after evacuating."]],
["Heavy rain, typhoon, Mt. Aso eruption",["During heavy rain or a typhoon, avoid going out and stay in your room.","If an evacuation order or eruption alert is issued, follow staff instructions.","For the latest information: NHK WORLD-JAPAN, or the Japan Tourism Agency app \"Safety tips\"."]],
["Power or water outage, other problems",["Please tell staff through this message page or the emergency numbers above."]]]},
zh:{b:"紧急情况指南",t:"紧急情况指南",c:"关闭",s:[
["紧急电话(免费・24小时)",[{n:"119",d:"火灾・救护车(急病・重伤)",tel:"119"},{n:"110",d:"警察(案件・事故・失窃)",tel:"110"},"请告知对方:“我住在鸣凤堂(Meihodo)”。报警后也请联系鸣凤堂工作人员。"]],
["鸣凤堂紧急联系电话",[{n:"0967-24-5090",tel:"0967245090"},{n:"080-9242-8136",tel:"08092428136"},"鸣凤堂地址:熊本县阿苏市永草1943-28(拨打119・110时请告知此地址)"]],
["附近的医院",[{n:"阿苏医疗中心(阿蘇医療センター)",d:"熊本县阿苏市黑川1266(急救医院・灾害据点医院)",tel:"0967340311",tn:"0967-34-0311"},{n:"熊本红十字医院(熊本赤十字病院)",d:"熊本市东区长岭南2-1-1(急救中心・车程约1小时)",tel:"0963842111",tn:"096-384-2111"},"夜间和节假日就诊前,请务必先给医院打电话。"]],
["咨询热线(24小时)",[{n:"050-3816-2787",d:"Japan Visitor Hotline:可用中文、英语、韩语咨询疾病、事故和灾害",tel:"05038162787"},{n:"#7119",d:"熊本县急救咨询(日语):不确定是否需要叫救护车或去医院时",tel:"#7119"}]],
["发生地震时",["摇晃时请躲在桌子下等处保护头部。","不要慌忙跑到室外。","摇晃停止后检查火源,穿好鞋子,确保出口畅通。","注意碎玻璃和掉落物品,并听从工作人员的指示。"]],
["发生火灾时",["大声通知周围的人,并拨打119。","用手帕等捂住口鼻,压低身体以免吸入烟雾,撤离到室外。","撤离后请不要返回建筑物。","撤离后请联系鸣凤堂工作人员。"]],
["暴雨・台风・阿苏山喷发",["暴雨或台风时,请避免外出,在房间内等候。","发布避难指示或阿苏山喷发信息时,请听从工作人员的指示。","最新信息可通过 NHK WORLD-JAPAN 或观光厅应用“Safety tips”查看。"]],
["停电・停水・其他",["如遇停电、停水或设备故障,请通过本页面留言或拨打上方紧急电话联系工作人员。"]]]},
"zh-TW":{b:"緊急狀況指南",t:"緊急狀況指南",c:"關閉",s:[
["緊急電話(免費・24小時)",[{n:"119",d:"火災・救護車(急病・重傷)",tel:"119"},{n:"110",d:"警察(案件・事故・失竊)",tel:"110"},"請告知對方:「我住在鳴鳳堂(Meihodo)」。報案後也請聯絡鳴鳳堂工作人員。"]],
["鳴鳳堂緊急聯絡電話",[{n:"0967-24-5090",tel:"0967245090"},{n:"080-9242-8136",tel:"08092428136"},"鳴鳳堂地址:熊本縣阿蘇市永草1943-28(撥打119・110時請告知此地址)"]],
["附近的醫院",[{n:"阿蘇醫療中心(阿蘇医療センター)",d:"熊本縣阿蘇市黑川1266(急救醫院・災害據點醫院)",tel:"0967340311",tn:"0967-34-0311"},{n:"熊本紅十字醫院(熊本赤十字病院)",d:"熊本市東區長嶺南2-1-1(急救中心・車程約1小時)",tel:"0963842111",tn:"096-384-2111"},"夜間及假日就診前,請務必先打電話給醫院。"]],
["諮詢專線(24小時)",[{n:"050-3816-2787",d:"Japan Visitor Hotline:可用中文、英文、韓文諮詢疾病、事故與災害",tel:"05038162787"},{n:"#7119",d:"熊本縣急救諮詢(日語):不確定是否要叫救護車或就醫時",tel:"#7119"}]],
["發生地震時",["搖晃時請躲在桌子下等處保護頭部。","不要慌忙跑到室外。","搖晃停止後檢查火源,穿好鞋子,確保出口暢通。","注意碎玻璃與掉落物品,並聽從工作人員的指示。"]],
["發生火災時",["大聲通知周圍的人,並撥打119。","用手帕等摀住口鼻,壓低身體以免吸入煙霧,撤離到室外。","撤離後請不要返回建築物。","撤離後請聯絡鳴鳳堂工作人員。"]],
["豪雨・颱風・阿蘇山噴發",["豪雨或颱風時,請避免外出,在房間內等候。","發布避難指示或阿蘇山噴發資訊時,請聽從工作人員的指示。","最新資訊可透過 NHK WORLD-JAPAN 或觀光廳應用程式「Safety tips」查看。"]],
["停電・停水・其他",["如遇停電、停水或設備故障,請透過本頁面留言或撥打上方緊急電話聯絡工作人員。"]]]},
ko:{b:"긴급 시 안내",t:"긴급 시 안내",c:"닫기",s:[
["긴급 전화(무료・24시간)",[{n:"119",d:"화재・구급차(급병・중상)",tel:"119"},{n:"110",d:"경찰(사건・사고・도난)",tel:"110"},"\"메이호도(Meihodo)에 숙박하고 있습니다\"라고 말씀해 주세요. 신고 후 메이호도 직원에게도 연락해 주세요."]],
["메이호도 긴급 연락처",[{n:"0967-24-5090",tel:"0967245090"},{n:"080-9242-8136",tel:"08092428136"},"메이호도 주소: 구마모토현 아소시 나가쿠사 1943-28(119・110에 이 주소를 알려 주세요)"]],
["가까운 병원",[{n:"아소 의료센터(阿蘇医療センター)",d:"구마모토현 아소시 구로카와 1266(응급 지정 병원・재해 거점 병원)",tel:"0967340311",tn:"0967-34-0311"},{n:"구마모토 적십자병원(熊本赤十字病院)",d:"구마모토시 히가시구 나가미네미나미 2-1-1(구명구급센터・차로 약 1시간)",tel:"0963842111",tn:"096-384-2111"},"야간・휴일에는 진료 전에 반드시 병원에 전화해 주세요."]],
["상담 창구(24시간)",[{n:"050-3816-2787",d:"Japan Visitor Hotline: 한국어・영어・중국어로 질병・사고・재해 상담 가능",tel:"05038162787"},{n:"#7119",d:"구마모토현 구급 상담(일본어): 구급차를 부를지, 병원에 갈지 망설여질 때",tel:"#7119"}]],
["지진이 났을 때",["흔들리는 동안에는 책상 아래 등에서 머리를 보호하세요.","서둘러 밖으로 뛰어나가지 마세요.","흔들림이 멈추면 불씨를 확인하고 신발을 신은 뒤 출구를 확보하세요.","깨진 유리나 떨어진 물건에 주의하고 직원의 안내에 따르세요."]],
["화재가 났을 때",["큰 소리로 주변에 알리고 119에 신고하세요.","손수건 등으로 코와 입을 막고 자세를 낮춰 연기를 피하며 밖으로 대피하세요.","대피한 후에는 건물로 돌아가지 마세요.","대피 후 메이호도 직원에게 연락해 주세요."]],
["폭우・태풍・아소산 분화",["폭우나 태풍 때는 외출을 삼가고 객실에서 기다려 주세요.","대피 지시나 아소산 분화 정보가 나오면 직원의 안내에 따르세요.","최신 정보는 NHK WORLD-JAPAN 또는 관광청 앱 \"Safety tips\"에서 확인할 수 있습니다."]],
["정전・단수・기타",["정전, 단수, 설비 고장 등은 이 페이지의 메시지나 위의 긴급 연락처로 직원에게 알려 주세요."]]]}
};
function emH(){var E=EM[LG]||EM.en;return '<div class="em-in em-emg"><div class="em-hd"><b>'+esc(E.t)+'</b><button type="button" id="em-x">'+esc(E.c)+'</button></div>'+E.s.map(function(s,i){return '<div class="em-s'+(i<2?" em-top":"")+'"><h3>'+esc(s[0])+'</h3>'+s[1].map(function(it){if(typeof it==="string")return '<p>'+esc(it)+'</p>';var tel=it.tel.replace("#","%23");return '<a class="em-tel" href="tel:'+tel+'"><span class="em-n">'+esc(it.tn||it.n)+'</span>'+(it.tn?'<span class="em-d"><b>'+esc(it.n)+'</b><br>'+esc(it.d||"")+'</span>':(it.d?'<span class="em-d">'+esc(it.d)+'</span>':''))+'<span class="em-call">☎</span></a>';}).join("")+'</div>';}).join("")+'</div>';}
function emOpen(){var w=$("em");if(!w){w=document.createElement("div");w.id="em";document.body.appendChild(w);}w.innerHTML=emH();w.classList.add("on");w.scrollTop=0;$("em-x").onclick=function(){w.classList.remove("on");};}
$("emb").onclick=emOpen;
(function(){var PS={"top/seirensya.webp":"https://www.meihodo.com/images/guest/ryotei-chef.webp","top/koro.webp":"https://www.meihodo.com/images/guest/koro2.webp","top/odaiko.webp":"https://www.meihodo.com/images/guest/odaiko-g3.webp","experience/06.webp":"https://www.meihodo.com/images/guest/iaido-g.webp","experience/kyudo.webp":"https://www.meihodo.com/images/guest/kyudo-g.webp"};function fx(im){try{var bg=im.style&&im.style.backgroundImage||"";if(bg){for(var kk in PS){if(bg.indexOf("images/"+kk)>=0){im.style.backgroundImage="url('"+PS[kk]+"')";}}}var s=im.getAttribute("src")||"";for(var k in PS){if(s.indexOf("images/"+k)>=0){im.setAttribute("src",PS[k]);if(im.getAttribute("srcset"))im.removeAttribute("srcset");}}}catch(x){}}function sc(r){try{if(r.tagName==="IMG")fx(r);if(r.querySelectorAll)[].forEach.call(r.querySelectorAll("img,[style*=background]"),fx);}catch(x){}}try{new MutationObserver(function(ms){ms.forEach(function(mu){if(mu.type==="attributes")fx(mu.target);else [].forEach.call(mu.addedNodes,function(nd){if(nd.nodeType===1)sc(nd);});});}).observe(document.documentElement,{childList:true,subtree:true,attributes:true,attributeFilter:["src","style"]});}catch(x){}sc(document.body);})();(function(){var U="https://www.meihodo.com/images/guest/rokkakudo.webp";function go(){try{if(typeof MH==="undefined")return;var w=document.getElementById("em");if(!w||!w.classList.contains("on"))return;var J=(MH.ja||MH[LG])[1],ss=w.querySelectorAll(".em-s:not(.mh-map)");for(var i=0;i<ss.length;i++){var t=J[i]&&J[i][0];var U2={"六角堂":U,"三昧堂":"https://www.meihodo.com/images/guest/sanmaido.webp","枯山水庭園":"https://www.meihodo.com/images/guest/btn-map3.webp"};if(U2[t]&&!ss[i].querySelector(".mh-ph")){var d=document.createElement("div");d.className="mh-ph";d.style.backgroundImage="url('"+U2[t]+"')";ss[i].insertBefore(d,ss[i].firstChild);}}}catch(x){}}try{new MutationObserver(go).observe(document.body,{childList:true,subtree:true});}catch(x){}})(); (function(){var MU="https://www.meihodo.com/images/guest/map2.webp",MM="https://www.meihodo.com/images/guest/map4.webp";window.__MAP=MM;function MML(){var l=(typeof LG!=="undefined"&&{ja:1,en:1,zh:1,"zh-TW":1,ko:1,th:1}[LG])?LG:"en";return "https://www.meihodo.com/images/guest/map5-"+l+".webp";} var T={ja:["館内図","名前を押すと、場所と案内が表示されます。ピンチ・ダブルタップで拡大、ドラッグで移動。","トイレ","地図で見る","案内を読む","お泊まりの棟","施設名を押すと、地図の下に案内が表示されます。"],en:["Facility Map","Tap a name to see its location and guide. Pinch or double-tap to zoom, drag to move.","Restrooms","Show on map","Read more","Your stay","Tap a name to see its guide below the map."],zh:["馆内地图","点击名称,即可查看位置与介绍。双指或双击放大,拖动移动。","洗手间","在地图上查看","查看介绍","您入住的馆","点击名称,地图下方会显示介绍。"],"zh-TW":["館內地圖","點選名稱,即可查看位置與介紹。雙指或雙擊放大,拖曳移動。","洗手間","在地圖上查看","查看介紹","您入住的館","點選名稱,地圖下方會顯示介紹。"],ko:["시설 안내도","이름을 누르면 위치와 안내가 표시됩니다. 두 손가락 또는 두 번 탭하여 확대, 끌어서 이동.","화장실","지도에서 보기","안내 보기","숙박하시는 동","이름을 누르면 지도 아래에 안내가 표시됩니다."],th:["แผนที่ภายใน","แตะชื่อเพื่อดูตำแหน่งและคำแนะนำ ใช้สองนิ้วหรือแตะสองครั้งเพื่อซูม ลากเพื่อเลื่อน","ห้องน้ำ","ดูบนแผนที่","อ่านรายละเอียด","ที่พักของคุณ","แตะชื่อเพื่อดูคำแนะนำใต้แผนที่"]}; var H=[["1","フロント","Front Desk",[[954,1496]],1],["14","迎賓館","Geihinkan",[[864,128]],1],["15","鴻臚館","Korokan",[[1220,1054]],1],["16","文心館","Bunshinkan",[[448,610]],1],["17","清静舎","Seiseisya",[[272,1012]],1],["18","江戸館","Edokan",[[836,1716]],1],["19","檜の間","Hinokinoma",[[866,1622]],1],["20","水響","Suikyo",[[386,968]],1],["21","清禅","Seizen",[[474,942]],1],["食","料亭","Ryotei",[[916,1062]],2],["食 ","山水家","Sansuiya (Restaurant)",[[954,1496]],2],["2","弓道場","Kyudo Hall",[[1238,1374]]],["3","大太鼓","Great Taiko Drum",[[1822,984]]],["4","武道場","Budo Hall",[[858,898]]],["5","青蓮舎","Seirensha",[[780,1044]]],["6","枯山水庭","Rock Garden",[[560,1180]]],["7","三昧堂","Sanmaido",[[418,1336]]],["8","柔術堂","Jujutsu Hall",[[326,1208]]],["9","六角堂","Hexagonal Hall",[[80,1030]]],["10","お滝場","Waterfall Training",[[480,1030]]],["11","鼓楼","Drum Tower",[[602,922]]],["12","犬舎","Dog Kennel",[[1450,1648]]],["13","Forest camp","Forest Camp",[[1266,130]]],["WC","","",[[1034,966],[1050,1406]],3]]; function t(){return T[LG]||T.en;}var NL={"en":{"1":"Front Desk"},"ja":{"13":"フォレストキャンプ"},"zh":{"1":"前台","2":"弓道场","3":"大太鼓","4":"武道场","5":"青莲舍","6":"枯山水庭园","7":"三昧堂","8":"柔术堂","9":"六角堂","10":"瀑布修行场","11":"鼓楼","12":"犬舍","13":"森林露营地","14":"迎宾馆","15":"鸿胪馆","16":"文心馆","17":"清静舍","18":"江户馆","19":"桧之间","20":"水响","21":"清禅","食":"料亭","食 ":"山水家(餐厅)"},"zh-TW":{"1":"櫃檯","2":"弓道場","3":"大太鼓","4":"武道場","5":"青蓮舍","6":"枯山水庭園","7":"三昧堂","8":"柔術堂","9":"六角堂","10":"瀑布修行場","11":"鼓樓","12":"犬舍","13":"森林露營地","14":"迎賓館","15":"鴻臚館","16":"文心館","17":"清靜舍","18":"江戶館","19":"檜之間","20":"水響","21":"清禪","食":"料亭","食 ":"山水家(餐廳)"},"ko":{"1":"프런트","2":"궁도장","3":"대형 다이코","4":"무도장","5":"세이렌샤","6":"가레산스이 정원","7":"산마이도","8":"유술당","9":"육각당","10":"폭포 수행장","11":"고루(북 누각)","12":"견사","13":"포레스트 캠프","14":"게이힌칸","15":"고로칸","16":"분신칸","17":"세이세이샤","18":"에도칸","19":"히노키노마","20":"스이쿄","21":"세이젠","食":"요정(일식 레스토랑)","食 ":"산스이야(식당)"},"th":{"1":"แผนกต้อนรับ","2":"สนามคิวโด","3":"กลองไทโกะยักษ์","4":"โรงฝึกบูโด","5":"เซเรนชะ","6":"สวนหินคาเรซันซุย","7":"ซันไมโด","8":"โรงฝึกยูจุตสึ","9":"ศาลาหกเหลี่ยม","10":"ลานน้ำตก","11":"หอกลอง","12":"คอกสุนัข","13":"ฟอเรสต์แคมป์","14":"เกฮินคัง","15":"โครอคัง","16":"บุนชินคัง","17":"เซเซชะ","18":"เอโดะคัง","19":"ฮิโนกิโนะมะ","20":"ซุยเคียว","21":"เซเซ็น","食":"เรียวเท (ร้านอาหารญี่ปุ่น)","食 ":"ซันซุยยะ (ร้านอาหาร)"}};function nm(h){if(h[4]===3)return t()[2];var d=NL[LG];if(d&&d[h[0]])return d[h[0]];return LG==="ja"?h[1]:h[2];} var css="#mpv{position:fixed;inset:0;z-index:99999;background:#f4f1e8;display:none;flex-direction:column}#mpv.on{display:flex}.mpv-hd{display:flex;align-items:center;gap:10px;padding:12px 14px;background:#1b2238;color:#fff}.mpv-hd b{flex:1;font-family:var(--mincho),serif;font-weight:600;letter-spacing:.1em;font-size:17px}.mpv-hd button{border:1px solid rgba(255,255,255,.55);background:transparent;color:#fff;border-radius:999px;padding:6px 14px;font-size:14px;font-family:inherit}.mpv-tip{font-size:12px;color:#6b5a3a;padding:7px 14px;background:#fbf9f3;border-bottom:1px solid #e8e4d9;line-height:1.5}.mpv-st{flex:1;position:relative;overflow:hidden;touch-action:none;cursor:grab;background:#efe9da}.mpv-st.dr{cursor:grabbing}.mpv-st img{position:absolute;left:0;top:0;transform-origin:0 0;user-select:none;-webkit-user-select:none;-webkit-user-drag:none;max-width:none;pointer-events:none}.mpv-st img.an{transition:transform .35s ease}.mpv-zb{position:absolute;right:12px;bottom:12px;display:flex;flex-direction:column;gap:8px;z-index:3}.mpv-zb button{width:46px;height:46px;border-radius:50%;border:1px solid #cfc7b5;background:rgba(255,255,255,.95);font-size:22px;line-height:1;color:#1b2238;box-shadow:0 4px 14px rgba(0,0,0,.15);font-family:inherit}.mpv-zb button[data-z=f]{font-size:20px}.mpv-ch{display:flex;gap:7px;overflow-x:auto;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:#fff;border-top:1px solid #e8e4d9;-webkit-overflow-scrolling:touch;scrollbar-width:none}.mpv-ch::-webkit-scrollbar{display:none}.mpv-ch button{flex:0 0 auto;border:1px solid #d9cfba;background:#fff;border-radius:999px;padding:6px 13px 6px 6px;font-size:13.5px;color:#1b2238;white-space:nowrap;font-family:inherit;display:flex;align-items:center}.mpv-ch button.on{background:#1b2238;color:#fff;border-color:#1b2238}.mpv-ch i{font-style:normal;display:inline-block;min-width:22px;height:22px;line-height:22px;padding:0 4px;box-sizing:border-box;border-radius:11px;background:#1b2238;color:#fff;font-size:11px;font-weight:700;margin-right:7px;text-align:center}.mpv-ch .k1 i{background:#b8902f}.mpv-ch .k2 i{background:#8b1e1e}.mpv-ch .k3 i{background:#fff;color:#1b2238;border:1px solid #1b2238}.mpv-ch button.on i{box-shadow:0 0 0 2px #fff}.mpv-pin{position:absolute;width:58px;height:58px;margin:-29px 0 0 -29px;border-radius:50%;border:4px solid #c0392b;box-shadow:0 0 0 3px #fff,0 4px 16px rgba(0,0,0,.35);background:rgba(192,57,43,.10);pointer-events:none;z-index:2;display:none;animation:mpp .7s ease-in-out infinite alternate}#mpv.on{display:grid;grid-template-columns:clamp(128px,33vw,250px) minmax(0,1fr);grid-template-rows:auto auto minmax(0,1fr)}.mpv-hd,.mpv-tip{grid-column:1/-1}#mpv .mpv-ch{grid-column:1;grid-row:3;flex-direction:column;overflow-y:auto;overflow-x:hidden;border-top:0;border-right:1px solid #e8e4d9;padding:8px 7px calc(10px + env(safe-area-inset-bottom));gap:6px}#mpv .mpv-ch button{width:100%;white-space:normal;text-align:left;border-radius:12px;padding:6px 8px 6px 6px;font-size:13px;line-height:1.3}#mpv .mpv-ch i{flex:0 0 auto}#mpv .mpv-st{grid-column:2;grid-row:3;min-width:0}#mpv .mpv-zb{top:10px;bottom:auto;right:10px}#mpv .mpv-zb button{width:42px;height:42px}.mpv-inf{position:absolute;left:8px;right:8px;bottom:calc(8px + env(safe-area-inset-bottom));max-height:46%;background:#fff;border:1px solid #e8e4d9;border-radius:14px;box-shadow:0 8px 28px rgba(0,0,0,.25);z-index:4;display:none;overflow:hidden}.mpv-inf.on{display:flex}.mpv-inf .ph{flex:0 0 32%;max-width:170px;background-size:cover;background-position:center}.mpv-inf .bd{flex:1;min-width:0;padding:10px 12px 12px;overflow-y:auto}.mpv-inf h4{margin:0 28px 5px 0;font-family:var(--mincho),serif;font-weight:600;letter-spacing:.06em;font-size:16px;color:#1b2238}.mpv-inf p{margin:0 0 9px;font-size:13px;line-height:1.7;color:#4a4436}.mpv-inf .mr{border:1px solid #1b2238;background:#1b2238;color:#fff;border-radius:999px;padding:6px 14px;font-size:13px;font-family:inherit}.mpv-inf .cx{position:absolute;top:2px;right:4px;border:0;background:transparent;font-size:22px;line-height:1;color:#6b5a3a;padding:6px 9px;font-family:inherit}.mp-see{display:inline-flex;align-items:center;gap:6px;margin-top:12px;border:1px solid #b8902f;background:#fff;color:#6b5a3a;border-radius:999px;padding:7px 15px;font-size:13.5px;font-family:inherit}.mp-see::before{content:\"\";width:8px;height:8px;border-radius:50%;background:#c0392b;display:inline-block}.mpv-own{position:absolute;transform:translate(-50%,-100%);margin-top:-26px;background:#c0392b;color:#fff;font-size:12.5px;font-weight:700;padding:5px 12px;border-radius:999px;white-space:nowrap;box-shadow:0 3px 10px rgba(0,0,0,.35);pointer-events:none;z-index:3}.mpv-own::after{content:'';position:absolute;left:50%;top:100%;margin-left:-6px;border:6px solid transparent;border-top-color:#c0392b}.mpv-ownr{position:absolute;width:72px;height:72px;margin:-36px 0 0 -36px;border-radius:50%;border:4px solid #c0392b;box-shadow:0 0 0 3px #fff,0 3px 12px rgba(0,0,0,.3);pointer-events:none;z-index:2}#mpv .mpv-ch button.own{border:2px solid #c0392b;background:#fff5f3}#mpv .mpv-ch button.own.on{background:#1b2238}#mpv .mpv-ch button.own i{background:#c0392b!important;color:#fff!important;border-color:#c0392b!important;box-shadow:0 0 0 2px #fff,0 0 0 3px #c0392b!important}#mpv .mpv-ch button.own small{display:block;font-size:10.5px;color:#c0392b;font-weight:700;line-height:1.2}#mpv .mpv-inf{background:#fffdf8!important}#mpv .mpv-inf .bd{background:#fffdf8!important}#mpv .mpv-inf h4{color:#1b2238!important}#mpv .mpv-inf p{color:#4a4436!important}#mpv .mpv-inf .cx{color:#6b5a3a!important}#em.mh-intro .mh-map,#em.mh-intro .em-s:not(.mh-first){display:none!important}#em.mp-pg .em-s,#em.mp-pg .mh-map,#em.mp-pg .mh-vd{display:none!important}#em.mp-pg .em-s.mp-sel{display:block!important}#em.mp-pg .em-s.mp-sel .mh-ph{height:260px!important}.mp-host{margin:0 0 14px}.mp-host #mpv{position:relative;inset:auto;z-index:1;height:62vh;max-height:640px;min-height:380px;border-radius:14px;overflow:hidden;border:1px solid #e8e4d9}.mp-host #mpv .mpv-hd,.mp-host #mpv .mpv-inf{display:none!important}.mp-det{background:#fff;border:1px dashed #cdbf98;border-radius:14px;padding:18px;text-align:center;color:#6b5a3a;font-size:14px;line-height:1.7;margin:0 0 14px}.mp-det b{display:block;font-family:var(--mincho),serif;font-weight:600;letter-spacing:.08em;font-size:19px;color:#1b2238;margin-bottom:4px}.mp-see{display:none!important}.mpv-ownn{position:absolute;width:34px;height:34px;margin:-17px 0 0 -17px;border-radius:50%;background:#c0392b;color:#fff;border:3px solid #fff;box-shadow:0 0 0 2px #c0392b,0 3px 12px rgba(0,0,0,.35);font:700 14px/28px Georgia,serif;text-align:center;pointer-events:none;z-index:3;box-sizing:border-box;animation:mpo 1.1s ease-in-out infinite alternate}@keyframes mpo{0%{transform:scale(1)}100%{transform:scale(1.18)}}@media (max-width:720px){.mp-host #mpv{height:auto!important;max-height:none!important;min-height:0!important;grid-template-columns:1fr!important;grid-template-rows:auto auto auto!important}.mp-host #mpv .mpv-st{grid-column:1!important;grid-row:2!important;height:min(92vw,560px);min-height:320px}.mp-host #mpv .mpv-ch{grid-column:1!important;grid-row:3!important;display:grid!important;grid-template-columns:1fr 1fr;overflow:visible!important;border-right:0!important;border-top:1px solid #e8e4d9!important}}@keyframes mpp{0%{transform:scale(.8)}100%{transform:scale(1.15)}}"; function sec(h){try{var w=document.getElementById("em");if(!w||!w.classList.contains("on")||!w.querySelector(".mh-map")||!h[1])return null;var J=(MH.ja||MH[LG])[1],ss=w.querySelectorAll(".em-s:not(.mh-map)");for(var i=0;i<ss.length;i++){var tt=J[i]&&J[i][0];if(tt&&String(tt).indexOf(h[1])>=0)return ss[i];}}catch(x){}return null;} function own(){try{var s=(document.getElementById("bn")||{}).textContent||"";var l=s.toLowerCase();for(var i=0;i<H.length;i++){var h=H[i];if(h[4]===1&&h[0]!=="1"&&(s.indexOf(h[1])>=0||l.indexOf(h[2].toLowerCase())>=0))return h;}}catch(x){}return null;} function stl(){if(document.getElementById("mpv-css"))return;var st=document.createElement("style");st.id="mpv-css";st.textContent=css;document.head.appendChild(st);} function build(){var z=document.getElementById("mpv");if(z)return z;stl();z=document.createElement("div");z.id="mpv";z.innerHTML='<div class="mpv-hd"><b></b><button type="button" class="mpv-x"></button></div><div class="mpv-tip"></div><div class="mpv-st"><img alt="map" draggable="false"><div class="mpv-zb"><button type="button" data-z="+">+</button><button type="button" data-z="-">−</button><button type="button" data-z="f">⤢</button></div><div class="mpv-inf"><div class="ph"></div><div class="bd"><h4></h4><div class="tx"></div><button type="button" class="mr"></button></div><button type="button" class="cx">×</button></div></div><div class="mpv-ch"></div>';document.body.appendChild(z); var sc=z.querySelector(".mpv-st"),im=z.querySelector("img"),S=1,X=0,Y=0,F=1,W=0,Hh=0,IW=2192,IH=1854,pins=[],ow=null,owh=null,P={},pd=null,lt=0,lp=null,cur=null; function dims(){var r=sc.getBoundingClientRect();W=r.width;Hh=r.height;IW=im.naturalWidth||IW;IH=im.naturalHeight||IH;F=Math.min(W/IW,Hh/IH);} function mx(){return Math.max(F*6,2.5);} function cl(){var w=IW*S,h=IH*S;X=w<=W?(W-w)/2:Math.min(0,Math.max(W-w,X));Y=h<=Hh?(Hh-h)/2:Math.min(0,Math.max(Hh-h,Y));} function ap(){cl();im.style.transform="translate("+X+"px,"+Y+"px) scale("+S+")";pins.forEach(function(p){p.el.style.left=(X+p.x*S)+"px";p.el.style.top=(Y+p.y*S)+"px";});if(ow&&owh){ow.forEach(function(e){e.style.left=(X+owh[3][0][0]*S)+"px";e.style.top=(Y+owh[3][0][1]*S)+"px";});}} function za(ns,cx,cy){ns=Math.max(F,Math.min(mx(),ns));X=cx-(cx-X)*ns/S;Y=cy-(cy-Y)*ns/S;S=ns;ap();} function an(){im.classList.add("an");pins.forEach(function(p){p.el.style.transition="left .35s ease,top .35s ease";});setTimeout(function(){im.classList.remove("an");pins.forEach(function(p){p.el.style.transition="";});},380);} function fit(a){dims();if(a)an();S=F;X=0;Y=0;ap();} function clrPins(){pins.forEach(function(p){p.el.remove();});pins=[];} var inf=z.querySelector(".mpv-inf"),infEl=null;inf.addEventListener("pointerdown",function(e){e.stopPropagation();});inf.addEventListener("wheel",function(e){e.stopPropagation();},{passive:true});inf.querySelector(".cx").onclick=function(){inf.classList.remove("on");};inf.querySelector(".mr").onclick=function(){var el=infEl;z.classList.remove("on");document.body.style.overflow="";if(el){try{el.scrollIntoView({behavior:"smooth",block:"start"});}catch(x){el.scrollIntoView();}}}; function info(h){var el=sec(h);infEl=el;if(!el){inf.classList.remove("on");return 0;}var ph=el.querySelector(".mh-ph"),h3=el.querySelector("h3"),tx=inf.querySelector(".tx");inf.querySelector(".ph").style.backgroundImage=ph?ph.style.backgroundImage:"";inf.querySelector(".ph").style.display=ph?"":"none";inf.querySelector("h4").textContent=h3?h3.textContent:nm(h);tx.innerHTML="";var ps=el.querySelectorAll("p");[].forEach.call(ps,function(p){if(!p.textContent.trim())return;var q=document.createElement("p");q.textContent=p.textContent;tx.appendChild(q);});inf.querySelector(".mr").textContent=t()[4];inf.querySelector(".bd").scrollTop=0;inf.classList.add("on");return inf.getBoundingClientRect().height||0;} z._close=function(){z.classList.remove("on");document.body.style.overflow="";};z._go=function(h){dims();go(h,h._b||null);if(h._b){try{h._b.scrollIntoView({block:"nearest"});}catch(x){}}}; function go(h,b){clrPins();[].forEach.call(z.querySelectorAll(".mpv-ch button"),function(x){x.classList.toggle("on",x===b);});cur=h;var pts=h[3];pts.forEach(function(q){var e=document.createElement("div");e.className="mpv-pin";e.style.display="block";sc.appendChild(e);pins.push({el:e,x:q[0],y:q[1]});});var cx=0,cy=0;pts.forEach(function(q){cx+=q[0];cy+=q[1];});cx/=pts.length;cy/=pts.length;var ns=pts.length>1?Math.max(F,Math.min(mx(),F*2.2)):Math.max(F*3,Math.min(mx(),Math.max(S,F*3)));var ih=(z.parentNode&&z.parentNode.className==="mp-host")?(det(h),0):info(h);an();S=F;X=0;Y=0;ap();} z.querySelector(".mpv-x").onclick=function(){z.classList.remove("on");document.body.style.overflow="";}; z.querySelector(".mpv-zb").onclick=function(e){var b=e.target.closest("button");if(!b)return;e.stopPropagation();var k=b.getAttribute("data-z");if(k==="f"){inf.classList.remove("on");clrPins();[].forEach.call(z.querySelectorAll(".mpv-ch button.on"),function(x){x.classList.remove("on");});fit(1);return;}an();za(S*(k==="+"?1.6:1/1.6),W/2,Hh/2);}; z.querySelector(".mpv-zb").addEventListener("pointerdown",function(e){e.stopPropagation();}); sc.addEventListener("pointerdown",function(e){sc.setPointerCapture&&sc.setPointerCapture(e.pointerId);P[e.pointerId]={x:e.clientX,y:e.clientY};var k=Object.keys(P);if(k.length===2){var a=P[k[0]],b=P[k[1]];pd={d:Math.hypot(a.x-b.x,a.y-b.y),s:S};}else{var n=Date.now(),r=sc.getBoundingClientRect();if(n-lt<320&&lp&&Math.hypot(e.clientX-lp.x,e.clientY-lp.y)<30){an();if(S>F*1.8)za(F,W/2,Hh/2);else za(S*2.5,e.clientX-r.left,e.clientY-r.top);lt=0;}else{lt=n;lp={x:e.clientX,y:e.clientY};}sc.classList.add("dr");}}); sc.addEventListener("pointermove",function(e){var o=P[e.pointerId];if(!o)return;var k=Object.keys(P),r=sc.getBoundingClientRect();if(k.length>=2){P[e.pointerId]={x:e.clientX,y:e.clientY};var a=P[k[0]],b=P[k[1]];var d=Math.hypot(a.x-b.x,a.y-b.y);if(pd&&pd.d>0){var cx=(a.x+b.x)/2-r.left,cy=(a.y+b.y)/2-r.top;za(pd.s*d/pd.d,cx,cy);var ocx=((o.x+(o===a?b.x:a.x))/2),ocy=((o.y+(o===a?b.y:a.y))/2);}}else{X+=e.clientX-o.x;Y+=e.clientY-o.y;P[e.pointerId]={x:e.clientX,y:e.clientY};ap();}}); function up(e){delete P[e.pointerId];var k=Object.keys(P);if(k.length<2)pd=null;if(!k.length)sc.classList.remove("dr");} sc.addEventListener("pointerup",up);sc.addEventListener("pointercancel",up); sc.addEventListener("wheel",function(e){e.preventDefault();var r=sc.getBoundingClientRect();za(S*(e.deltaY<0?1.15:1/1.15),e.clientX-r.left,e.clientY-r.top);},{passive:false}); window.addEventListener("resize",function(){if(!z.classList.contains("on"))return;var o=S/F;dims();S=Math.max(F,Math.min(mx(),F*o));ap();}); z._fill=function(){z._lg=LG;var tt=t();z.querySelector(".mpv-hd b").textContent=tt[0];z.querySelector(".mpv-x").textContent=(typeof NT==="function"?NT("close"):"Close");z.querySelector(".mpv-tip").textContent=tt[1];var ch=z.querySelector(".mpv-ch");ch.innerHTML="";var oh=own();owh=oh;if(ow){ow.forEach(function(e){e.remove();});ow=null;}if(oh){var o1=document.createElement("div");o1.className="mpv-ownn";o1.textContent=oh[0];var o2=document.createElement("div");o2.className="mpv-own";o2.textContent=tt[5];sc.appendChild(o1);ow=[o1];}(oh?[oh]:[]).concat(H.filter(function(x){return x!==oh&&!(x[4]===1&&x[0]!=="1");})).forEach(function(h){var b=document.createElement("button");b.type="button";b.className=(h[4]?"k"+h[4]:"")+(h===oh?" own":"");b.innerHTML='<i></i><span></span>';b.querySelector("i").textContent=h[4]===3?"🚻":h[0];b.querySelector("span").textContent=nm(h);if(h===oh){var sm=document.createElement("small");sm.textContent=tt[5];b.querySelector("span").appendChild(sm);}h._b=b;b.onclick=function(){go(h,b);};ch.appendChild(b);});}; z._open=function(h){z._fill();clrPins();inf.classList.remove("on");z.classList.add("on");document.body.style.overflow="hidden";var dn=0;function st(){fit(0);if(h&&!dn){dn=1;setTimeout(function(){z._go(h);},60);}}var MMx=MML();if(im.getAttribute("src")!==MMx){im.onload=st;im.src=MMx;}requestAnimationFrame(st);}; return z;} window.mpOpen=function(h){build()._open(h||null);}; function vd(){try{stl();lay();var w=document.getElementById("em");if(!w||!w.classList.contains("on"))return;[].forEach.call(w.querySelectorAll(".mh-ph"),function(d){if((d.style.backgroundImage||"").indexOf("odaiko-g2")>=0){d.style.setProperty("height","auto","important");d.style.setProperty("aspect-ratio","6/5","important");d.style.setProperty("background-position","center","important");}});try{if(w.querySelector(".mh-map")){H.forEach(function(h){var el=sec(h);if(!el)return;var b=el.querySelector(".mp-see");if(!b){b=document.createElement("button");b.type="button";b.className="mp-see";b.onclick=function(e){e.preventDefault();e.stopPropagation();window.mpOpen(h);};el.appendChild(b);}if(b.textContent!==t()[3])b.textContent=t()[3];});}}catch(x){}var s=w.querySelector(".em-s:not(.mh-map)");try{if(!document.getElementById("mh1-css")){var cs=document.createElement("style");cs.id="mh1-css";cs.textContent="#em:has(.mh-map) .em-s.mh-first:not(.mh-map) h3::before,#em.mp-pg:has(.mh-map) .em-s:not(.mh-map) h3::before{display:none!important;content:none!important}";document.head.appendChild(cs);}var h3=s&&s.querySelector("h3");if(h3&&h3.textContent==="鳴鳳堂とは")h3.textContent="鳴鳳堂";}catch(x){}try{if(s)[].forEach.call(s.querySelectorAll("*"),function(e){if(!e.children.length&&/^\s*0?1\s*$/.test(e.textContent)&&!e.closest(".mh-vd"))e.style.setProperty("display","none","important");});}catch(x){}if(!s||w.querySelector(".mh-vd"))return;var t0=s.querySelector(".mh-ph");if(!t0)return;var v=document.createElement("div");v.className="mh-vd";v.style.cssText="position:relative;width:100%;aspect-ratio:16/9;border-radius:10px;overflow:hidden;background:#000;margin:0 0 14px";v.style.cursor="pointer";v.style.margin="18px 0 8px";v.style.cursor="";v.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/1aWg4ha-9w0?rel=0&playsinline=1&iv_load_policy=3&enablejsapi=1" title="Meihodo" style="position:absolute;inset:0;width:100%;height:100%;border:0" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe><div class="vp-ov" style="position:absolute;inset:0;pointer-events:none;transition:opacity .4s"><div style="position:absolute;inset:0;background:#111 url(https://www.meihodo.com/images/guest/vid-poster.webp) center/cover no-repeat"></div><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 40%,rgba(0,0,0,.5))"></div><div style="position:absolute;left:50%;top:50%;width:66px;height:66px;margin:-33px 0 0 -33px;border-radius:50%;border:1.5px solid rgba(214,182,110,.95);background:rgba(20,16,10,.4)"><div style="position:absolute;left:26px;top:20px;width:0;height:0;border-style:solid;border-width:13px 0 13px 21px;border-color:transparent transparent transparent #d6b66e"></div></div></div>';(function(){var ov=v.querySelector(".vp-ov"),fr=v.querySelector("iframe");function hd(){ov.style.opacity="0";setTimeout(function(){ov.style.display="none";},400);}fr.addEventListener("load",function(){try{fr.contentWindow.postMessage(JSON.stringify({event:"listening",id:1}),"*");}catch(x){}});window.addEventListener("message",function(ev){if(ev.source!==fr.contentWindow)return;try{var d=typeof ev.data==="string"?JSON.parse(ev.data):ev.data;if(d&&d.info&&d.info.playerState===1)hd();}catch(x){}});window.addEventListener("blur",function(){setTimeout(function(){if(document.activeElement===fr)hd();},0);});})();s.appendChild(v);try{var SN={ja:["鳴鳳堂の日々の様子は、公式アカウントでもご覧いただけます。","公式Instagram","公式YouTubeチャンネル"],en:["See more of Meihodo on our official accounts.","Official Instagram","Official YouTube channel"],zh:["欢迎关注鸣凤堂官方账号,了解日常点滴。","官方Instagram","官方YouTube频道"],ko:["메이호도의 일상은 공식 계정에서도 보실 수 있습니다.","공식 인스타그램","공식 유튜브 채널"]};SN["zh-TW"]=["歡迎追蹤鳴鳳堂官方帳號,了解日常點滴。","官方Instagram","官方YouTube頻道"];SN.th=["ติดตามบรรยากาศประจำวันของเมโฮโดได้ที่บัญชีทางการ","Instagram ทางการ","ช่อง YouTube ทางการ"];var sn=SN[typeof LG!=="undefined"&&SN[LG]?LG:"en"];var d2=document.createElement("div");d2.className="mh-sns";d2.style.cssText="margin:14px 0 6px";d2.innerHTML='<p style="margin:0 0 10px;font-size:13.5px;color:#6b5a3a;letter-spacing:.04em"></p><div style="display:flex;gap:10px;flex-wrap:wrap"><a target="_blank" rel="noopener" href="https://www.instagram.com/meihodo_manor/" style="flex:1 1 150px;display:flex;align-items:center;justify-content:center;gap:8px;padding:12px 10px;border:1px solid #b9ad92;border-radius:10px;color:#23201b;text-decoration:none;font-size:14px;letter-spacing:.06em;background:#fbf8f1"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#8a6f2c" stroke-width="1.8"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="#8a6f2c" stroke="none"/></svg><span></span></a><a target="_blank" rel="noopener" href="https://www.youtube.com/@meihodo" style="flex:1 1 150px;display:flex;align-items:center;justify-content:center;gap:8px;padding:12px 10px;border:1px solid #b9ad92;border-radius:10px;color:#23201b;text-decoration:none;font-size:14px;letter-spacing:.06em;background:#fbf8f1"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#8a6f2c" stroke-width="1.8"><rect x="2.5" y="5" width="19" height="14" rx="4"/><path d="M10 9l5 3-5 3z" fill="#8a6f2c" stroke="none"/></svg><span></span></a></div>';d2.querySelector("p").textContent=sn[0];var sp=d2.querySelectorAll("span");sp[0].textContent=sn[1];sp[1].textContent=sn[2];s.appendChild(d2);}catch(x){};}catch(x){}} function det(h){try{var w=document.getElementById("em");if(!w)return;var d=w.querySelector(".mp-det");[].forEach.call(w.querySelectorAll(".em-s.mp-sel"),function(x){x.classList.remove("mp-sel");});var el=sec(h);if(el){el.classList.add("mp-sel");try{var h3n=el.querySelector("h3");if(h3n)h3n.setAttribute("data-n",h[0]);if(!document.getElementById("mpn")){var stn=document.createElement("style");stn.id="mpn";stn.textContent="#em.mp-pg .em-s.em-s.em-s h3[data-n]::before{content:attr(data-n)!important;display:inline-block!important;font-size:1em!important;line-height:inherit!important;margin:0 .45em 0 0!important;vertical-align:baseline!important}";document.head.appendChild(stn);}}catch(x){}if(d)d.style.display="none";}else if(d){d.style.display="block";d.innerHTML="<b></b><span></span>";d.querySelector("b").textContent=nm(h);d.querySelector("span").textContent=(h===own()?t()[5]:"");}}catch(x){}} function pgSetup(w){var hb=w.querySelector(".em-hd b");if(hb&&hb.textContent!==t()[0])hb.textContent=t()[0];var host=w.querySelector(".mp-host");if(!host){var ref=w.querySelector(".mh-map")||w.querySelector(".em-s");if(!ref)return;host=document.createElement("div");host.className="mp-host";var d=document.createElement("div");d.className="mp-det";d.textContent=t()[6];ref.parentNode.insertBefore(host,ref);ref.parentNode.insertBefore(d,ref);}var z=build();if(z.parentNode!==host){host.appendChild(z);z._open(null);document.body.style.overflow="";}} function lay(){try{var w=document.getElementById("em");if(!w)return;var on=w.classList.contains("on"),ab=!!w.querySelector(".mh-map");if(!on)window.__mpMode=0;if(!on||!ab){w.classList.remove("mp-pg");w.classList.remove("mh-intro");return;}var f=w.querySelector(".em-s:not(.mh-map)");if(f)f.classList.add("mh-first");if(window.__mpMode){w.classList.add("mp-pg");w.classList.remove("mh-intro");pgSetup(w);}else{w.classList.add("mh-intro");w.classList.remove("mp-pg");}}catch(x){}} function mpCard(){var qk=document.getElementById("qk");if(!qk)return;var ab=qk.querySelector('button.qk-ab[data-i="ab"]');if(!ab)return;var mhb=qk.querySelector('button.qk-ab:not([data-i="ab"]):not(.mp-card)');if(mhb){mhb.style.setProperty("background-image",'linear-gradient(90deg,rgba(20,20,20,.80) 0%,rgba(20,20,20,.42) 60%,rgba(20,20,20,.20) 100%),url("https://www.meihodo.com/images/guest/btn-about3.webp")',"important");mhb.style.setProperty("background-size","cover","important");mhb.style.setProperty("background-position","center 82%","important");}var c=qk.querySelector("button.mp-card");if(!c){c=ab.cloneNode(true);c.removeAttribute("data-i");c.removeAttribute("data-x");c.removeAttribute("id");c.classList.add("mp-card");c.style.setProperty("background-image",'linear-gradient(90deg,rgba(20,20,20,.80) 0%,rgba(20,20,20,.42) 60%,rgba(20,20,20,.20) 100%),url("https://www.meihodo.com/images/guest/btn-map4.webp")',"important");c.style.setProperty("background-position","center 66%","important");c.style.setProperty("background-size","cover","important");var sv=c.querySelector("svg");if(sv){sv.setAttribute("viewBox","0 0 24 24");sv.innerHTML='<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2z" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/><path d="M9 4v14M15 6v14" fill="none" stroke="currentColor" stroke-width="1.4"/>';}c.addEventListener("click",function(e){e.preventDefault();e.stopPropagation();window.mpPage();},true);}if(ab.nextElementSibling!==c)ab.parentNode.insertBefore(c,ab.nextSibling);var l=c.querySelector(".ql");if(l){var tn=null;for(var i=0;i<l.childNodes.length;i++){if(l.childNodes[i].nodeType===3&&l.childNodes[i].textContent.trim())tn=l.childNodes[i];}if(tn){if(tn.textContent!==t()[0])tn.textContent=t()[0];}else if(l.textContent!==t()[0])l.textContent=t()[0];}} window.mpPage=function(){window.__mpMode=1;try{mhOpen();}catch(x){}lay();setTimeout(lay,60);setTimeout(lay,400);}; function mhT(){try{if(typeof MH==="undefined")return;for(var k in MH){var a=MH[k];if(a&&typeof a[0]==="string"){var nn=a[0].split(/\s*[・·&＆\/]\s*/)[0];if(nn&&nn!==a[0]){var old=a[0];a[0]=nn;[document.getElementById("qk"),document.querySelector("#em .em-hd")].forEach(function(r){if(!r)return;var tw=document.createTreeWalker(r,4,null,false),x;while((x=tw.nextNode())){if(x.nodeValue.indexOf(old)>=0)x.nodeValue=x.nodeValue.split(old).join(nn);}});}}}}catch(x){}} function card(){try{vd();if(window.zvOpen&&!window.zvOpen._mp){var zo=window.zvOpen;window.zvOpen=function(s){if(s&&String(s).indexOf("guest/map")>=0)return window.mpOpen();return zo.apply(this,arguments);};window.zvOpen._mp=1;} mpCard();mhT();try{if(window.__MHTH&&MH.th!==window.__MHTH)MH.th=window.__MHTH;}catch(x){}try{if(typeof LG!=="undefined"&&LG==="th"){var TH=window.__THM||(window.__THM={"Your room": "ห้องพักของท่าน", "Reservations": "การจอง", "Around Meihodo": "แนะนำบริเวณโดยรอบ", "Tell us when you would like cleaning": "แจ้งเวลาที่ต้องการให้ทำความสะอาด", "No cleaning today, or while you rest": "ไม่ต้องทำความสะอาดวันนี้ หรือขณะพักผ่อน", "Choose the items and how many": "เลือกของที่ต้องการและจำนวน", "Kyudo, kendo, tea ceremony, taiko and more": "คิวโด เคนโด้ พิธีชงชา ไทโกะ และอื่นๆ", "Available in your room": "รับบริการได้ในห้องพัก", "Choose the destination, date and time": "เลือกจุดหมาย วันและเวลา", "Dining, shopping, pharmacy, hot springs": "ร้านอาหาร ช้อปปิ้ง ร้านขายยา ออนเซ็น", "Places to see in Aso": "สถานที่น่าเที่ยวในอาโซะ", "Our staff will check and reply in the messages on this page.": "พนักงานจะตรวจสอบและตอบกลับในข้อความบนหน้านี้", "Where it is from Meihodo": "ระยะทางจากเมโฮโด", "Aso area": "บริเวณอาโซะ", "Wider view": "มุมมองกว้าง", "The dark pin is Meihodo. Tap a number to jump to that place. Use two fingers to move the map.": "หมุดสีเข้มคือเมโฮโด แตะหมายเลขเพื่อไปยังสถานที่นั้น ใช้สองนิ้วเพื่อเลื่อนแผนที่", "See details": "ดูรายละเอียด", "Show the route from Meihodo": "แสดงเส้นทางจากเมโฮโด", "Hide map": "ซ่อนแผนที่", "A therapist from our outside partner, COCORIRACU, gives the treatment in your room. Tell us the date, time and course you would like, and Meihodo will make the booking for you.": "นักบำบัดจากพันธมิตรภายนอก COCORIRACU จะมาให้บริการในห้องพักของท่าน โปรดแจ้งวัน เวลา และคอร์สที่ต้องการ แล้วเมโฮโดจะดำเนินการจองให้", "[Massage request (COCORIRACU)]": "[ขอรับบริการนวด (COCORIRACU)]", "Courses & prices": "คอร์สและราคา", "Bodywork": "นวดตัว", "Oil lymphatic": "นวดน้ำมันลิมฟาติก", "Dry head": "นวดศีรษะแบบแห้ง", "Foot care": "ดูแลเท้า", "Full body + areas of concern": "ทั้งตัว + จุดที่ต้องการ", "For stiffness and fatigue": "สำหรับอาการตึงและเมื่อยล้า", "Back only": "เฉพาะหลัง", "Full body + focus areas": "ทั้งตัว + เน้นบางจุด", "Full body, unhurried": "ทั้งตัว แบบไม่เร่งรีบ", "Please advise": "ขอคำแนะนำ", "Extensions are +¥1,000 per 10 minutes.": "ต่อเวลาได้ 10 นาที เพิ่ม ¥1,000", "Oil lymphatic uses jojoba oil. Aroma add-on is +¥1,000.": "นวดน้ำมันลิมฟาติกใช้น้ำมันโจโจบา เพิ่มอโรมา ¥1,000", "Open 10:00–26:00; requests are accepted until 23:00.": "เปิด 10:00–26:00 รับคำขอถึง 23:00", "Payment is by cash or credit card.": "ชำระเงินด้วยเงินสดหรือบัตรเครดิต", "Guests who are pregnant can be treated only in the stable period and when we are told in advance.": "ผู้ที่ตั้งครรภ์รับบริการได้เฉพาะช่วงที่ครรภ์คงที่และต้องแจ้งล่วงหน้า", "This is not a confirmed booking": "นี่ยังไม่ใช่การจองที่ยืนยันแล้ว", "The service is provided by an outside business, so this form is a request. When they are busy, we may not be able to get the date and time you asked for. It can also take about one hour from booking to treatment. We will tell you the result in the messages on this page.": "บริการนี้ให้โดยผู้ประกอบการภายนอก แบบฟอร์มนี้จึงเป็นคำขอ ในช่วงที่มีผู้ใช้บริการมาก อาจไม่สามารถจองวันและเวลาที่ท่านต้องการได้ และอาจใช้เวลาประมาณหนึ่งชั่วโมงจากการจองถึงการรับบริการ เราจะแจ้งผลในข้อความบนหน้านี้", "Send this request": "ส่งคำขอนี้", "We will let you know in the messages on this page whether the booking was made.": "เราจะแจ้งในข้อความบนหน้านี้ว่าการจองสำเร็จหรือไม่", "Iaido swordsmanship (1 hr)": "อิไอโด ศิลปะการชักดาบ (1 ชม.)", "Set meals & diners": "ชุดอาหารและร้านอาหาร"});var tw=document.createTreeWalker(document.body,4,null,false),x;while((x=tw.nextNode())){var t=x.nodeValue.trim();if(t&&TH[t])x.nodeValue=x.nodeValue.replace(t,TH[t]);}}}catch(x){}var qk=null;if(!qk)return;var ab=qk.querySelector('button.qk-ab[data-i="ab"]');if(!ab)return;var c=qk.querySelector("button.mp-card");if(!c){c=ab.cloneNode(true);c.removeAttribute("data-i");c.removeAttribute("data-x");c.removeAttribute("id");c.classList.add("mp-card");c.setAttribute("data-mp","1");c.style.setProperty("background-image",'linear-gradient(90deg,rgba(20,20,20,.80) 0%,rgba(20,20,20,.42) 60%,rgba(20,20,20,.20) 100%),url("'+MM+'")',"important");c.style.setProperty("background-position","center 40%","important");var sv=c.querySelector("svg");if(sv){sv.setAttribute("viewBox","0 0 24 24");sv.innerHTML='<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2z" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/><path d="M9 4v14M15 6v14" fill="none" stroke="currentColor" stroke-width="1.4"/>';}c.addEventListener("click",function(e){e.preventDefault();e.stopPropagation();window.mpOpen();},true);} if(c.previousElementSibling!==ab)ab.parentNode.insertBefore(c,ab.nextSibling);var l=c.querySelector(".ql");if(l){var tn=null;for(var i=0;i<l.childNodes.length;i++){if(l.childNodes[i].nodeType===3&&l.childNodes[i].textContent.trim()){tn=l.childNodes[i];}}if(tn)tn.textContent=t()[0];else l.textContent=t()[0];}var z=document.getElementById("mpv");if(z&&z.classList.contains("on")&&z._lg!==LG)z._fill();}catch(x){}} var uiM=ui;ui=function(){uiM.apply(this,arguments);card();};document.addEventListener("click",function(){try{vd();}catch(x){}});setInterval(card,1500);setInterval(vd,500);})();var ui0=ui;ui=function(){try{var KP={en:1,ja:1,zh:1,"zh-TW":1,ko:1,th:1};for(var oi=ORD.length-1;oi>=0;oi--){if(!KP[ORD[oi]])ORD.splice(oi,1);}if(!KP[LG]){LG="en";try{localStorage.setItem("mh_lang","en");}catch(x){}}}catch(x){}if(!$("emb")){try{var ec=document.createElement("section");ec.className="em-card";var nb=document.createElement("button");nb.type="button";nb.id="emb";nb.className="emb";nb.onclick=emOpen;ec.appendChild(nb);var mc=document.querySelector(".msg-card");if(mc&&mc.parentNode)mc.parentNode.insertBefore(ec,mc.nextSibling);else document.body.appendChild(ec);}catch(x){}}ui0();if(!$("emb")){try{var ec=document.createElement("section");ec.className="em-card";var nb=document.createElement("button");nb.type="button";nb.id="emb";nb.className="emb";nb.onclick=emOpen;ec.appendChild(nb);var mc=document.querySelector(".msg-card");if(mc&&mc.parentNode)mc.parentNode.insertBefore(ec,mc.nextSibling);else document.body.appendChild(ec);}catch(x){}}if($("emb"))$("emb").textContent="⚠ "+(EM[LG]||EM.en).b;var w=$("em");if(w&&w.classList.contains("on")&&w.querySelector(".em-emg"))emOpen();};setInterval(function(){var need=!$("emb");try{var hb=document.querySelector(".mc-hd b");if(hb&&typeof NT==="function"&&hb.textContent!==NT("msgT"))need=true;}catch(x){}if(need){try{ui();}catch(x){}}},1500);

var QK={
ja:{h:"よくあるご用件",am:["アメニティ補充","アメニティの補充をお願いします。"],bd:["寝具の追加","寝具(布団・枕・毛布)を追加していただけますか?"],tw:["タオル補充","タオルの補充をお願いします。"],ex:["体験の予約","体験(弓道・剣道・茶道・太鼓など)の予約について相談したいです。希望日時:"],rs:"近くのレストラン",ss:"観光案内",fill:"文章を入れました。内容を確認して送信してください。"},
en:{h:"Common requests",am:["Amenities","Could you please refill the amenities?"],bd:["Extra bedding","Could we have extra bedding (futon, pillow, blanket)?"],tw:["Towels","Could we have more towels, please?"],ex:["Book an experience","I'd like to book a cultural experience (kyudo, kendo, tea ceremony, taiko, etc.). Preferred date/time: "],rs:"Restaurants nearby",ss:"Sightseeing",fill:"Message added. Please check it and tap Send."},
zh:{h:"常见需求",am:["补充用品","请帮忙补充洗漱用品。"],bd:["加寝具","可以加一套寝具(被褥・枕头・毛毯)吗?"],tw:["补充毛巾","请帮忙补充毛巾。"],ex:["预约体验","想咨询文化体验(弓道・剑道・茶道・太鼓等)的预约。希望日期时间:"],rs:"附近餐厅",ss:"观光指南",fill:"已填入内容,请确认后点击发送。"},
"zh-TW":{h:"常見需求",am:["補充備品","請幫忙補充備品。"],bd:["加寢具","可以加一套寢具(被褥・枕頭・毛毯)嗎?"],tw:["補充毛巾","請幫忙補充毛巾。"],ex:["預約體驗","想諮詢文化體驗(弓道・劍道・茶道・太鼓等)的預約。希望日期時間:"],rs:"附近餐廳",ss:"觀光指南",fill:"已填入內容,請確認後點擊傳送。"},
ko:{h:"자주 하는 요청",am:["어메니티","어메니티를 보충해 주세요."],bd:["침구 추가","침구(이불・베개・담요)를 추가해 주실 수 있나요?"],tw:["수건","수건을 더 받을 수 있을까요?"],ex:["체험 예약","문화 체험(궁도・검도・다도・다이코 등) 예약을 상담하고 싶습니다. 희망 일시: "],rs:"근처 식당",ss:"관광 안내",fill:"내용을 넣었습니다. 확인 후 보내기를 눌러 주세요."}};
function gmap(q){return "https://www.google.com/maps/search/?api=1&query="+encodeURIComponent(q);}
var INFO={
ja:{rs:{t:"近くのレストラン",items:[["鳴鳳堂の料亭","敷地内の料亭でお食事いただけます(要予約)。","料亭の予約をしたいです。希望日時と人数:"],["周辺のお店を地図で探す","阿蘇駅・内牧温泉の周辺にお店があります。営業時間は事前にご確認ください。",null,gmap("レストラン 阿蘇市")]],ask:["スタッフにおすすめを聞く","近くでおすすめのレストランを教えてください。人数・希望:"]},
ss:{t:"観光案内(阿蘇市周辺)",items:[["阿蘇神社","阿蘇の総社として知られる古社。門前町の散策も楽しめます。",null,gmap("阿蘇神社")],["大観峰","外輪山の展望所。阿蘇五岳とカルデラを一望できます。",null,gmap("大観峰 阿蘇")],["西湯浦園地展望所","ミルクロード沿いの外輪山の展望所。北山展望所とも呼ばれ、阿蘇五岳とカルデラを見渡せます。",null,gmap("西湯浦園地展望所")],["草千里ヶ浜","草原と池が広がる阿蘇を代表する景勝地。",null,gmap("草千里ヶ浜")],["阿蘇山 中岳火口","火山活動により見学が規制される日があります。出発前に最新情報をご確認ください。",null,gmap("阿蘇山 中岳火口")],["米塚","お椀をふせたような形の小さな火山。車窓から見られます。",null,gmap("米塚 阿蘇")],["内牧温泉","阿蘇駅近くの温泉街。日帰り入浴ができる施設もあります。",null,gmap("内牧温泉")],["道の駅阿蘇","阿蘇駅前の道の駅。地元の野菜やお土産がそろいます。",null,gmap("道の駅阿蘇")]],ask:["スタッフにおすすめを聞く","おすすめの観光スポットを教えてください。"]},c:"閉じる",map:"地図",book:"この内容で連絡"},
en:{rs:{t:"Restaurants nearby",items:[["Meihodo Ryotei","Dine at our Japanese restaurant on the estate (reservation required).","I'd like to book the Ryotei restaurant. Date/time and number of people:"],["Find restaurants on the map","There are restaurants around Aso Station and Uchinomaki Onsen. Please check opening hours in advance.",null,gmap("restaurants Aso Kumamoto")]],ask:["Ask staff for recommendations","Could you recommend a restaurant nearby? Number of people / preferences:"]},
ss:{t:"Sightseeing around Aso",items:[["Aso Shrine","An ancient shrine at the heart of Aso, with a charming shopping street.",null,gmap("Aso Shrine")],["Daikanbo","Lookout on the outer caldera rim with views of the five peaks of Aso.",null,gmap("Daikanbo Aso")],["Kusasenri","Grassland and ponds — one of Aso's most famous views.",null,gmap("Kusasenri Aso")],["Mt. Aso Nakadake Crater","Access may be closed due to volcanic activity. Please check the latest information before going.",null,gmap("Mt Aso Nakadake Crater")],["Komezuka","A small, bowl-shaped volcanic cone, visible from the road.",null,gmap("Komezuka Aso")],["Uchinomaki Onsen","Hot-spring town near Aso Station; some places offer day bathing.",null,gmap("Uchinomaki Onsen")],["Michi-no-eki Aso","Roadside station by Aso Station with local produce and souvenirs.",null,gmap("Michi-no-eki Aso")]],ask:["Ask staff for recommendations","Could you recommend sightseeing spots?"]},c:"Close",map:"Map",book:"Send this request"},
zh:{rs:{t:"附近餐厅",items:[["鸣凤堂料亭","可在园区内的料亭用餐(需预约)。","我想预约料亭。希望日期时间和人数:"],["在地图上查找餐厅","阿苏站和内牧温泉周边有餐厅。请提前确认营业时间。",null,gmap("restaurants Aso Kumamoto")]],ask:["请工作人员推荐","请推荐附近的餐厅。人数・要求:"]},
ss:{t:"阿苏周边观光",items:[["阿苏神社","阿苏的古老神社,周边的门前町也值得一逛。",null,gmap("阿蘇神社")],["大观峰","外轮山上的观景台,可一览阿苏五岳和火山口盆地。",null,gmap("大観峰 阿蘇")],["西汤浦园地观景台","牛奶之路(Milk Road)沿线的外轮山观景台,又称北山观景台,可眺望阿苏五岳和火山口盆地。",null,gmap("西湯浦園地展望所")],["草千里滨","草原与水池相映,是阿苏代表性景点。",null,gmap("草千里ヶ浜")],["阿苏山中岳火山口","因火山活动有时禁止参观,出发前请确认最新信息。",null,gmap("阿蘇山 中岳火口")],["米冢","形似倒扣饭碗的小火山,可在车上观赏。",null,gmap("米塚 阿蘇")],["内牧温泉","阿苏站附近的温泉街,部分设施提供当日入浴。",null,gmap("内牧温泉")],["道之驿阿苏","阿苏站前的公路休息站,有当地蔬菜和特产。",null,gmap("道の駅阿蘇")]],ask:["请工作人员推荐","请推荐观光景点。"]},c:"关闭",map:"地图",book:"发送此请求"},
"zh-TW":{rs:{t:"附近餐廳",items:[["鳴鳳堂料亭","可在園區內的料亭用餐(需預約)。","我想預約料亭。希望日期時間與人數:"],["在地圖上尋找餐廳","阿蘇站與內牧溫泉周邊有餐廳。請事先確認營業時間。",null,gmap("restaurants Aso Kumamoto")]],ask:["請工作人員推薦","請推薦附近的餐廳。人數・需求:"]},
ss:{t:"阿蘇周邊觀光",items:[["阿蘇神社","阿蘇的古老神社,周邊的門前町也值得一逛。",null,gmap("阿蘇神社")],["大觀峰","外輪山上的觀景台,可一覽阿蘇五岳與火山口盆地。",null,gmap("大観峰 阿蘇")],["西湯浦園地觀景台","牛奶之路(Milk Road)沿線的外輪山觀景台,又稱北山觀景台,可眺望阿蘇五岳與火山口盆地。",null,gmap("西湯浦園地展望所")],["草千里濱","草原與水池相映,是阿蘇代表性景點。",null,gmap("草千里ヶ浜")],["阿蘇山中岳火山口","因火山活動有時禁止參觀,出發前請確認最新資訊。",null,gmap("阿蘇山 中岳火口")],["米塚","形似倒扣飯碗的小火山,可在車上觀賞。",null,gmap("米塚 阿蘇")],["內牧溫泉","阿蘇站附近的溫泉街,部分設施提供當日入浴。",null,gmap("内牧温泉")],["道之驛阿蘇","阿蘇站前的公路休息站,有當地蔬菜與伴手禮。",null,gmap("道の駅阿蘇")]],ask:["請工作人員推薦","請推薦觀光景點。"]},c:"關閉",map:"地圖",book:"傳送此需求"},
ko:{rs:{t:"근처 식당",items:[["메이호도 료테이","부지 내 료테이(일본 요리점)에서 식사하실 수 있습니다(예약 필요).","료테이를 예약하고 싶습니다. 희망 일시와 인원:"],["지도에서 식당 찾기","아소역과 우치노마키 온천 주변에 식당이 있습니다. 영업시간을 미리 확인해 주세요.",null,gmap("restaurants Aso Kumamoto")]],ask:["직원에게 추천 받기","근처 식당을 추천해 주세요. 인원・희망 사항:"]},
ss:{t:"아소 주변 관광",items:[["아소 신사","아소를 대표하는 오래된 신사. 주변 상점가 산책도 즐거워요.",null,gmap("阿蘇神社")],["다이칸보","외륜산 전망대. 아소 오악과 칼데라를 한눈에 볼 수 있습니다.",null,gmap("大観峰 阿蘇")],["니시유노우라 전망대","밀크로드 변의 외륜산 전망대. 기타야마 전망대라고도 불리며, 아소 오악과 칼데라를 바라볼 수 있습니다.",null,gmap("西湯浦園地展望所")],["구사센리","초원과 연못이 펼쳐진 아소의 대표 명소.",null,gmap("草千里ヶ浜")],["아소산 나카다케 분화구","화산 활동으로 견학이 제한되는 날이 있습니다. 출발 전 최신 정보를 확인해 주세요.",null,gmap("阿蘇山 中岳火口")],["고메즈카","밥그릇을 엎어 놓은 듯한 작은 화산. 차창으로 볼 수 있습니다.",null,gmap("米塚 阿蘇")],["우치노마키 온천","아소역 근처의 온천 마을. 당일 입욕이 가능한 시설도 있습니다.",null,gmap("内牧温泉")],["미치노에키 아소","아소역 앞 휴게소. 지역 채소와 기념품이 있습니다.",null,gmap("道の駅阿蘇")]],ask:["직원에게 추천 받기","관광지를 추천해 주세요."]},c:"닫기",map:"지도",book:"이 내용으로 연락"}};
function qkFill(s){var t=$("tx");t.value=s;fit();t.focus();toast((QK[LG]||QK.en).fill);}
function qkH(){var q=QK[LG]||QK.en;return '<div class="qk-h">'+esc(q.h)+'</div><div class="qk-b">'+["am","bd","tw","ex"].map(function(k){return '<button type="button" data-q="'+k+'">'+esc(q[k][0])+'</button>';}).join("")+'<button type="button" data-i="rs">'+esc(q.rs)+'</button><button type="button" data-i="ss">'+esc(q.ss)+'</button></div>';}
function infoOpen(k){var I=INFO[LG]||INFO.en,D=I[k],w=$("em");if(!w){w=document.createElement("div");w.id="em";document.body.appendChild(w);}
  w.innerHTML='<div class="em-in"><div class="em-hd inf"><b>'+esc(D.t)+'</b><button type="button" id="em-x">'+esc(I.c)+'</button></div>'+D.items.map(function(it,i){return '<div class="em-s"><h3>'+esc(it[0])+'</h3><p>'+esc(it[1])+'</p>'+(it[3]?'<a class="inf-a" href="'+it[3]+'" target="_blank" rel="noopener">📍 '+esc(I.map)+'</a>':'')+(it[2]?'<button type="button" class="inf-b" data-f="'+i+'">'+esc(I.book)+'</button>':'')+'</div>';}).join("")+'<button type="button" class="inf-b inf-ask" data-f="ask">'+esc(D.ask[0])+'</button></div>';
  w.classList.add("on");w.scrollTop=0;$("em-x").onclick=function(){w.classList.remove("on");};
  [].forEach.call(w.querySelectorAll("[data-f]"),function(b){b.onclick=function(){var f=b.getAttribute("data-f"),s=f==="ask"?D.ask[1]:D.items[+f][2];w.classList.remove("on");qkFill(s);};});}
$("qk").addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var q=b.getAttribute("data-q"),i=b.getAttribute("data-i");if(q)qkFill((QK[LG]||QK.en)[q][1]);else if(i&&i!=="ab")infoOpen(i);});
var ui1=ui;ui=function(){ui1();$("qk").innerHTML=qkH();};

var AB={
ja:{b:"阿蘇について",t:"阿蘇について",s:[
["特徴と魅力","阿蘇カルデラは東西約18km・南北約25km、面積約380km²という世界最大級のカルデラです。約27万年前から9万年前にかけて繰り返された巨大噴火でつくられ、中央には中岳を含む阿蘇五岳がそびえ、中岳は今も噴煙を上げています。カルデラの中には約5万人が暮らし、火山と人が共に生きる珍しい土地です。2014年にユネスコ世界ジオパークに認定されました。"],
["草原と暮らし","阿蘇には日本最大級の草原が広がります。野焼き・採草・放牧によって約千年にわたり人の手で守られてきた草原と農業は、2013年に「世界農業遺産」に認定されました。赤牛(あか牛)の放牧や湧水、四季ごとに姿を変える草原の景色も阿蘇ならではの魅力です。"],
["神話","阿蘇の開拓神・健磐龍命(たけいわたつのみこと)は、神武天皇の孫と伝えられます。昔、阿蘇のカルデラは大きな湖でしたが、健磐龍命が外輪山を蹴破って水を流し、田畑に変えたという「蹴破り伝説」が残っています。命を祀る阿蘇神社は全国約500の阿蘇神社の総本社で、阿蘇山の火口そのものを神として仰ぐ火山信仰とも結びついています。"],
["歴史","阿蘇では弥生時代から人が暮らした跡が見つかっています。7世紀の中国の歴史書『隋書』にも阿蘇山の噴火についての記述があり、古くから大陸にも知られた山でした。阿蘇神社の大宮司を世襲してきた阿蘇氏は、中世には九州有数の武家としても力を持ち、その子孫は今も宮司を務めています。阿蘇神社の楼門は2016年の熊本地震で倒壊しましたが、2023年12月に再建されました。"],
["人々の暮らしと祭り(民族史)","阿蘇の人々は、火山灰の土地を草原・水田・畑として巧みに使い分け、農耕の神事を大切に受け継いできました。阿蘇神社の御田祭(おんだまつり)や、火の輪がいくつも重なって見える火振り神事などは、今も地域の人々によって続けられています。"],
["九州の中心として(地政学)","阿蘇は九州のほぼ中央に位置し、外輪山に降った雨や湧水は白川などの川となって九州各地を潤すことから「九州の水がめ」とも呼ばれます。江戸時代には熊本と大分を結ぶ豊後街道が通り、熊本藩の参勤交代にも使われた交通の要所でした。今も熊本・大分・宮崎を結ぶ道路の結節点です。"]]},
en:{b:"About Aso",t:"About Aso",s:[
["Highlights","The Aso Caldera measures about 18 km east–west and 25 km north–south (about 380 km²), one of the largest in the world. It was formed by huge eruptions between about 270,000 and 90,000 years ago. At its center rise the five peaks of Aso, including Nakadake, which still releases volcanic gas. About 50,000 people live inside the caldera. Aso became a UNESCO Global Geopark in 2014."],
["Grasslands and farming","Aso has one of Japan's largest grasslands, kept for about 1,000 years by controlled burning, mowing and grazing. This way of farming was recognized as a Globally Important Agricultural Heritage System (GIAHS) in 2013. Grazing red cattle (akaushi), spring water and seasonal grassland views are part of Aso's charm."],
["Mythology","Aso's founding deity, Takeiwatatsu-no-Mikoto, is said to be a grandson of Emperor Jimmu. Legend says the caldera was once a great lake, until he kicked open the outer rim to drain it and create farmland. Aso Shrine, dedicated to him, is the head shrine of about 500 Aso shrines across Japan, and is linked to the worship of the volcano's crater itself."],
["History","People have lived in Aso since the Yayoi period. The 7th-century Chinese chronicle Book of Sui mentions Mt. Aso's fire, showing it was known even on the continent. The Aso clan, hereditary high priests of Aso Shrine, also became a powerful samurai family in medieval Kyushu, and their descendants still serve as chief priests. The shrine's great gate, which collapsed in the 2016 Kumamoto earthquake, was rebuilt in December 2023."],
["People, rituals and festivals","The people of Aso have long used the volcanic land wisely as grassland, rice paddies and fields, and carefully kept their farming rituals. Festivals such as the Onda Matsuri rice-planting procession and the Hifuri fire-swinging ritual, with circles of fire overlapping in the night, are still carried on by the community."],
["At the heart of Kyushu","Aso sits near the center of Kyushu. Rain and spring water from the caldera feed rivers such as the Shirakawa, so Aso is called the 'water jar of Kyushu'. In the Edo period the Bungo Kaido road linking Kumamoto and Oita passed through here, used by the Kumamoto lords on their journeys to Edo. Aso is still a crossroads linking Kumamoto, Oita and Miyazaki."]]},
zh:{b:"关于阿苏",t:"关于阿苏",s:[
["特色与魅力","阿苏破火山口东西约18公里、南北约25公里,面积约380平方公里,是世界最大级别的破火山口之一。它由约27万年前至9万年前反复发生的巨大喷发形成,中央耸立着包括中岳在内的阿苏五岳,中岳至今仍在冒烟。破火山口内约有5万人居住,是火山与人共生的罕见之地。2014年被认定为联合国教科文组织世界地质公园。"],
["草原与生活","阿苏拥有日本规模最大的草原之一。约一千年来,人们通过烧野、割草和放牧守护着草原与农业,2013年被认定为“全球重要农业文化遗产”。放牧的赤牛、涌泉以及四季变化的草原景色都是阿苏独有的魅力。"],
["神话","阿苏的开拓之神健磐龙命相传是神武天皇之孙。传说阿苏破火山口曾是一片大湖,健磐龙命踢破外轮山将湖水排出,化为良田。供奉他的阿苏神社是日本约500座阿苏神社的总本社,并与将火山口本身视为神明的火山信仰相结合。"],
["历史","阿苏自弥生时代起就有人类居住的痕迹。7世纪的中国史书《隋书》中也记载了阿苏山的火,说明它早已为大陆所知。世代担任阿苏神社大宫司的阿苏氏,在中世纪也是九州有名的武士家族,其后代至今仍担任宫司。阿苏神社的楼门在2016年熊本地震中倒塌,2023年12月重建完成。"],
["人们的生活与祭典","阿苏的人们巧妙地将火山灰土地用作草原、水田和旱田,并珍视传承农耕祭祀。阿苏神社的御田祭、以及火圈层层交叠的火振神事等,至今仍由当地人传承。"],
["九州的中心","阿苏位于九州中央,外轮山的雨水和涌泉汇成白川等河流滋润九州各地,因此被称为“九州的水瓮”。江户时代,连接熊本与大分的丰后街道经过这里,熊本藩主参勤交代时也走这条路。如今这里仍是连接熊本、大分、宫崎的交通要冲。"]]},
"zh-TW":{b:"關於阿蘇",t:"關於阿蘇",s:[
["特色與魅力","阿蘇破火山口東西約18公里、南北約25公里,面積約380平方公里,是世界最大級別的破火山口之一。它由約27萬年前至9萬年前反覆發生的巨大噴發形成,中央聳立著包括中岳在內的阿蘇五岳,中岳至今仍在冒煙。破火山口內約有5萬人居住,是火山與人共生的罕見之地。2014年被認定為聯合國教科文組織世界地質公園。"],
["草原與生活","阿蘇擁有日本規模最大的草原之一。約一千年來,人們透過燒野、割草與放牧守護著草原與農業,2013年被認定為「全球重要農業文化遺產」。放牧的赤牛、湧泉以及四季變化的草原景色都是阿蘇獨有的魅力。"],
["神話","阿蘇的開拓之神健磐龍命相傳是神武天皇之孫。傳說阿蘇破火山口曾是一片大湖,健磐龍命踢破外輪山將湖水排出,化為良田。供奉他的阿蘇神社是日本約500座阿蘇神社的總本社,並與將火山口本身視為神明的火山信仰相結合。"],
["歷史","阿蘇自彌生時代起就有人類居住的痕跡。7世紀的中國史書《隋書》中也記載了阿蘇山的火,說明它早已為大陸所知。世代擔任阿蘇神社大宮司的阿蘇氏,在中世紀也是九州有名的武士家族,其後代至今仍擔任宮司。阿蘇神社的樓門在2016年熊本地震中倒塌,2023年12月重建完成。"],
["人們的生活與祭典","阿蘇的人們巧妙地將火山灰土地用作草原、水田與旱田,並珍視傳承農耕祭祀。阿蘇神社的御田祭、以及火圈層層交疊的火振神事等,至今仍由當地人傳承。"],
["九州的中心","阿蘇位於九州中央,外輪山的雨水與湧泉匯成白川等河流滋潤九州各地,因此被稱為「九州的水甕」。江戶時代,連接熊本與大分的豐後街道經過這裡,熊本藩主參勤交代時也走這條路。如今這裡仍是連接熊本、大分、宮崎的交通要衝。"]]},
ko:{b:"아소에 대하여",t:"아소에 대하여",s:[
["특징과 매력","아소 칼데라는 동서 약 18km, 남북 약 25km, 면적 약 380km²로 세계 최대급 칼데라입니다. 약 27만 년 전부터 9만 년 전 사이에 반복된 거대 분화로 만들어졌으며, 중앙에는 나카다케를 포함한 아소 오악이 솟아 있고 나카다케는 지금도 연기를 내뿜고 있습니다. 칼데라 안에는 약 5만 명이 살고 있어 화산과 사람이 함께 사는 드문 땅입니다. 2014년 유네스코 세계지질공원으로 인정되었습니다."],
["초원과 생활","아소에는 일본 최대급 초원이 펼쳐져 있습니다. 약 천 년 동안 들불 놓기, 풀베기, 방목으로 사람의 손으로 지켜온 초원과 농업은 2013년 '세계농업유산'으로 인정되었습니다. 방목하는 아카우시(붉은 소), 용천수, 사계절 변하는 초원 풍경도 아소만의 매력입니다."],
["신화","아소의 개척신 다케이와타쓰노미코토는 진무 천황의 손자로 전해집니다. 옛날 아소 칼데라는 큰 호수였는데, 그가 외륜산을 발로 차 무너뜨려 물을 흘려보내고 논밭으로 바꾸었다는 전설이 남아 있습니다. 그를 모시는 아소 신사는 전국 약 500개 아소 신사의 총본사이며, 화구 자체를 신으로 섬기는 화산 신앙과도 이어져 있습니다."],
["역사","아소에서는 야요이 시대부터 사람이 살았던 흔적이 발견됩니다. 7세기 중국 역사서 『수서』에도 아소산의 불에 대한 기록이 있어 일찍부터 대륙에도 알려진 산이었습니다. 아소 신사의 대궁사를 세습해 온 아소 씨는 중세에 규슈의 유력 무가로도 힘을 가졌으며, 그 후손이 지금도 궁사를 맡고 있습니다. 2016년 구마모토 지진으로 무너진 아소 신사의 누문은 2023년 12월에 재건되었습니다."],
["사람들의 생활과 축제","아소 사람들은 화산재 땅을 초원, 논, 밭으로 지혜롭게 나누어 쓰며 농경 의례를 소중히 이어 왔습니다. 아소 신사의 오다마쓰리(모내기 축제)와 불의 고리가 겹겹이 보이는 히후리 신사 등은 지금도 지역 사람들이 이어가고 있습니다."],
["규슈의 중심","아소는 규슈의 거의 중앙에 있으며, 외륜산에 내린 비와 용천수가 시라카와 등의 강이 되어 규슈 각지를 적시기 때문에 '규슈의 물항아리'로도 불립니다. 에도 시대에는 구마모토와 오이타를 잇는 분고 가도가 지나 구마모토 번주의 참근교대에도 쓰인 교통의 요지였습니다. 지금도 구마모토, 오이타, 미야자키를 잇는 길의 결절점입니다."]]}};
function abOpen(){var A=AB[LG]||AB.en,I=INFO[LG]||INFO.en,w=$("em");if(!w){w=document.createElement("div");w.id="em";document.body.appendChild(w);}
  w.innerHTML='<div class="em-in"><div class="em-hd inf"><b>'+esc(A.t)+'</b><button type="button" id="em-x">'+esc(I.c)+'</button></div>'+A.s.map(function(s){return '<div class="em-s"><h3>'+esc(s[0])+'</h3><p>'+esc(s[1])+'</p></div>';}).join("")+'</div>';
  w.classList.add("on");w.scrollTop=0;$("em-x").onclick=function(){w.classList.remove("on");};}
$("qk").addEventListener("click",function(e){var b=e.target.closest("button");if(b&&b.getAttribute("data-i")==="ab")abOpen();});
var ui2=ui;ui=function(){ui2();var bx=$("qk").querySelector(".qk-b");if(bx){var x=document.createElement("button");x.type="button";x.setAttribute("data-i","ab");x.className="qk-ab";x.textContent=(AB[LG]||AB.en).b;bx.appendChild(x);}};

var TX={
ja:{ms:["マッサージ","マッサージを希望します。希望日時・人数:"],tx:"タクシーの予約",mh:"鳴鳳堂について",t:"タクシーの予約",note:"内容を選んで「依頼文を作る」を押すと、メッセージ欄に入ります。送信するとフロントがタクシーを手配し、このページでお知らせします。",dest:"行き先",other:"その他(下に入力)",otherPh:"行き先を入力",day:"日にち",today:"今日",tmr:"明日",time:"出発時間",ppl:"人数",bag:"大きな荷物",bags:["なし","1〜2個","3個以上"],memo:"その他のご要望",memoPh:"例:車いすがある、帰りも予約したい",make:"依頼文を作る",
 msg:function(o){return "タクシーの予約をお願いします。\n行き先:"+o.d+"\n日にち:"+o.day+"\n出発時間:"+o.t+"\n人数:"+o.p+"名\n大きな荷物:"+o.b+(o.m?"\nご要望:"+o.m:"");},
 dests:["JR阿蘇駅","阿蘇くまもと空港","JR熊本駅","熊本市内","阿蘇神社","大観峰","草千里ヶ浜","内牧温泉"]},
en:{ms:["Massage","I'd like to request a massage. Preferred date/time and number of people:"],tx:"Book a taxi",mh:"About Meihodo",t:"Book a taxi",note:"Choose the details and tap \"Create request\" to put it in the message box. After you send it, our front desk will arrange the taxi and reply on this page.",dest:"Destination",other:"Other (type below)",otherPh:"Enter destination",day:"Date",today:"Today",tmr:"Tomorrow",time:"Departure time",ppl:"People",bag:"Large luggage",bags:["None","1–2 pieces","3 or more"],memo:"Other requests",memoPh:"e.g. wheelchair, return trip too",make:"Create request",
 msg:function(o){return "I'd like to book a taxi.\nDestination: "+o.d+"\nDate: "+o.day+"\nDeparture time: "+o.t+"\nPeople: "+o.p+"\nLarge luggage: "+o.b+(o.m?"\nRequests: "+o.m:"");},
 dests:["JR Aso Station","Aso Kumamoto Airport","JR Kumamoto Station","Kumamoto city","Aso Shrine","Daikanbo","Kusasenri","Uchinomaki Onsen"]},
zh:{ms:["按摩","我想预约按摩。希望日期时间・人数:"],tx:"预约出租车",mh:"关于鸣凤堂",t:"预约出租车",note:"选择内容后点击“生成请求”,内容会填入留言栏。发送后前台会为您安排出租车,并在本页面回复。",dest:"目的地",other:"其他(在下方输入)",otherPh:"输入目的地",day:"日期",today:"今天",tmr:"明天",time:"出发时间",ppl:"人数",bag:"大件行李",bags:["无","1〜2件","3件以上"],memo:"其他要求",memoPh:"例:有轮椅、也想预约回程",make:"生成请求",
 msg:function(o){return "请帮我预约出租车。\n目的地:"+o.d+"\n日期:"+o.day+"\n出发时间:"+o.t+"\n人数:"+o.p+"人\n大件行李:"+o.b+(o.m?"\n要求:"+o.m:"");},
 dests:["JR阿苏站","阿苏熊本机场","JR熊本站","熊本市区","阿苏神社","大观峰","草千里滨","内牧温泉"]},
"zh-TW":{ms:["按摩","我想預約按摩。希望日期時間・人數:"],tx:"預約計程車",mh:"關於鳴鳳堂",t:"預約計程車",note:"選擇內容後點擊「產生需求」,內容會填入留言欄。傳送後櫃台會為您安排計程車,並在本頁面回覆。",dest:"目的地",other:"其他(在下方輸入)",otherPh:"輸入目的地",day:"日期",today:"今天",tmr:"明天",time:"出發時間",ppl:"人數",bag:"大件行李",bags:["無","1〜2件","3件以上"],memo:"其他需求",memoPh:"例:有輪椅、也想預約回程",make:"產生需求",
 msg:function(o){return "請幫我預約計程車。\n目的地:"+o.d+"\n日期:"+o.day+"\n出發時間:"+o.t+"\n人數:"+o.p+"人\n大件行李:"+o.b+(o.m?"\n需求:"+o.m:"");},
 dests:["JR阿蘇站","阿蘇熊本機場","JR熊本站","熊本市區","阿蘇神社","大觀峰","草千里濱","內牧溫泉"]},
ko:{ms:["마사지","마사지를 예약하고 싶습니다. 희망 일시・인원:"],tx:"택시 예약",mh:"메이호도 소개",t:"택시 예약",note:"내용을 선택하고 '요청문 만들기'를 누르면 메시지 칸에 들어갑니다. 보내시면 프런트에서 택시를 준비하고 이 페이지로 알려 드립니다.",dest:"목적지",other:"기타(아래에 입력)",otherPh:"목적지 입력",day:"날짜",today:"오늘",tmr:"내일",time:"출발 시간",ppl:"인원",bag:"큰 짐",bags:["없음","1〜2개","3개 이상"],memo:"기타 요청",memoPh:"예: 휠체어가 있음, 돌아오는 편도 예약",make:"요청문 만들기",
 msg:function(o){return "택시 예약을 부탁드립니다.\n목적지: "+o.d+"\n날짜: "+o.day+"\n출발 시간: "+o.t+"\n인원: "+o.p+"명\n큰 짐: "+o.b+(o.m?"\n요청: "+o.m:"");},
 dests:["JR 아소역","아소 구마모토 공항","JR 구마모토역","구마모토 시내","아소 신사","다이칸보","구사센리","우치노마키 온천"]}};
var MH={
"ja":["鳴鳳堂について・施設案内",[["鳴鳳堂とは","阿蘇の山並みに抱かれた約5万6千㎡の敷地に、41棟の日本建築が点在しています。鳴鳳堂(めいほうどう)は、江戸時代中期の中級武士の暮らしを手本に、およそ40年の歳月をかけて一棟一棟を築いてきた場所です。森に囲まれた静かな和の空間では、何もせずにゆっくりと過ごす時間そのものをお楽しみいただけます。また、熊本の「時習館」や会津の「日新館」といった藩校(武士の学び舎)にならい、弓道・居合道・茶道・太鼓・盆石、そして滝行まで、日本文化の体験をひとつの敷地の中で、講師とともに日本語または英語でお楽しみいただけます。静かに過ごす時間も、体験に打ち込む時間も、お好みに合わせてお選びいただき、思い思いのひとときをお過ごしください。"],["大太鼓","打面の直径約2.09m(6尺9寸)、重さ約4トンという日本最大級の長胴太鼓。1609年創業の石川県・浅野太鼓が400周年記念として製作しました。"],["弓道場","射位から的まで28m、四人立ちの正式な道場。「正射必中」――正しい心と所作で射れば自然と的に中たる、という弓道の精神を体感できます。"],["武道場","畳敷きで、居合道・剣道・空手道・柔術・柔道などあらゆる武道に対応。舞台には江戸から明治にかけての甲冑を展示しています。"],["青蓮舎(料亭 鳴鳳堂)","「文」を象徴する建物。茶道・華道・盆石・詩吟などの稽古が行われ、夜は完全予約制の料亭として本格和食を提供します。44年以上日本料理の道一筋に歩み続けてきた料理長が、一皿一皿に愛情を込め、心に残る味わいをお届けしています。大・中・小の三つの円の庭が特徴です。"],["鼓楼","鳴鳳堂でもっとも眺めの良い建物。格天井の下から阿蘇の自然と田園を一望でき、かつては時を告げる太鼓が置かれていました。"],["枯山水庭園","水を使わず砂と石で山水を表す禅の庭。上段の「文」から中段の枯山水を渡り、下段の「禅」へ――心の旅路を表しています。"],["お滝場","阿蘇の溶岩流の地形を生かした滝場。水温約15度の天然湧水が「父滝・母滝・子滝」の三筋に流れ、滝行を体験できます。"],["洞窟・音楽堂","瞑想と内省のための空間。壁にはネパール密教の神格バジュラバイラバが描かれ、岩に響く音の中で静けさを感じられます。"],["柔術堂","第二武道場。折り上げ格天井と龍の壁画が特徴で、柔術や空手のほか盆石・禅の学び、講演会にも使われます。前庭の苔庭と桜も見どころです。"],["六角堂","鳴鳳堂で一番最初に建てられた、祈りをささげる場所です。"],["三昧堂","四方の扉が開き、鳴鳳堂でのひとときを過ごしていただける空間です。"]]],
"en":["About Meihodo & facilities",[["Meihodo","Set in the foothills of Mt. Aso, Meihodo is a group of 41 Japanese buildings spread across a 56,000 m² site. Modeled on the life of mid-ranking samurai in the mid-Edo period, it has been built one building at a time over some 40 years. Surrounded by forest, its quiet Japanese spaces invite you simply to slow down and spend unhurried time. Following the example of domain schools such as Jishukan in Kumamoto and Nisshinkan in Aizu, you can also try Kyudo (Japanese archery), Iaido, tea ceremony, Taiko, Bonseki and even waterfall meditation (Takigyo), all on one site, with instructors guiding you in Japanese or English. Choose quiet time, an experience, or both, and spend your time here in your own way."],["Great Taiko Drum","One of the largest nagado taiko in Japan: about 2.09 m across and about 4 tons. Made by Asano Taiko of Ishikawa (founded 1609) for its 400th anniversary."],["Kyudo Hall","An official four-archer range with targets 28 m away. Feel the spirit of 'seisha hitchu': shoot with a true heart and form, and the arrow finds its mark."],["Budo Hall","A tatami-floored hall for iaido, kendo, karate, jujutsu, judo and more. Armor from the Edo to Meiji periods is displayed on the stage."],["Seirensha (Ryotei Meihodo)","The building of 'bun' (culture): tea ceremony, flower arranging, bonseki and shigin are practiced here. At night it is a reservation-only ryotei serving Japanese cuisine. Our head chef, who has devoted more than 44 years to Japanese cuisine, prepares every dish with care. Its garden is laid out as three circles, large, medium and small."],["Koro Drum Tower","The building with the best view, open on all sides under a coffered ceiling, overlooking Aso's nature and farmland. A drum once struck here told the time."],["Karesansui Garden","A Zen garden of sand and stone with no water. Walk from the upper level of 'learning', across the dry garden, to the lower level of 'Zen' — a journey of the mind."],["Waterfall (Otakiba)","Built on Aso lava rock. Natural spring water at about 15°C falls in three streams — 'father', 'mother' and 'child' — for waterfall meditation."],["Cave & Music Hall","A space for meditation. The wall painting of Vajrabhairava from Nepalese esoteric Buddhism and the echo of sound on rock bring deep stillness."],["Jujutsu Hall","The second martial arts hall, with a raised coffered ceiling and dragon murals, also used for bonseki, Zen study and lectures. Its moss garden and cherry trees are also worth seeing."],["Rokkakudo (Hexagonal Hall)","The first building constructed at Meihodo, a place for prayer."],["Sanmaido","A hall whose doors open on all four sides, a space to spend a quiet moment at Meihodo."]]],
"zh":["关于鸣凤堂・设施介绍",[["鸣凤堂","鸣凤堂坐落于阿苏山麓,在约56,000平方米的土地上散布着41栋日式建筑。它以江户时代中期中级武士的生活为蓝本,历经约40年逐栋建成。在森林环绕的宁静和风空间里,您可以什么都不做,只是悠闲地度过时光。此外,鸣凤堂效仿熊本“时习馆”、会津“日新馆”等藩校(武士学堂),弓道、居合道、茶道、太鼓、盆石乃至瀑布修行(泷行)等日本文化体验,都能在同一处由讲师以日语或英语指导完成。静享时光或投入体验,皆可随心选择,愿您在此度过属于自己的时光。"],["大太鼓","鼓面直径约2.09米、重约4吨,是日本最大级别的长胴太鼓。由创业于1609年的石川县浅野太鼓为纪念400周年制作。"],["弓道场","射位到靶约28米、可四人同时射箭的正式道场。可体会“正射必中”——以正心正姿射箭,自然命中——的弓道精神。"],["武道场","铺设榻榻米,适用于居合道、剑道、空手道、柔术、柔道等各种武道。舞台上展示着江户至明治时代的铠甲。"],["青莲舍(料亭 鸣凤堂)","象征“文”的建筑。这里举办茶道、花道、盆石、诗吟等课程,晚间作为完全预约制料亭提供正宗日本料理。料理长在日本料理之路上潜心钻研44年以上，用心烹制每一道菜。大中小三个圆形庭院颇具特色。"],["鼓楼","鸣凤堂视野最好的建筑。四面开敞,在格天井下可一览阿苏的自然与田园风光,昔日曾在此击鼓报时。"],["枯山水庭园","不用水、以砂石表现山水的禅庭。从上段的“文”经中段枯山水走向下段的“禅”,象征心灵之旅。"],["瀑布修行场","利用阿苏熔岩地形建造。水温约15度的天然涌泉分为“父瀑、母瀑、子瀑”三股流下,可体验瀑布修行。"],["洞窟·音乐堂","用于冥想与内省的空间。墙上绘有尼泊尔密教神格金刚怖畏,在岩壁回响的声音中感受宁静。"],["柔术堂","第二武道场,有折上格天井和龙纹壁画,除柔术、空手道外也用于盆石、禅学和讲座。门前的苔庭与樱花也很美。"],["六角堂","鸣凤堂最早建造的建筑，是祈祷的场所。"],["三昧堂","四面门扉皆可打开，是在鸣凤堂度过闲适时光的空间。"]]],
"zh-TW":["關於鳴鳳堂・設施介紹",[["鳴鳳堂","鳴鳳堂坐落於阿蘇山麓,在約56,000平方公尺的土地上散布著41棟日式建築。它以江戶時代中期中級武士的生活為藍本,歷經約40年逐棟建成。在森林環繞的寧靜和風空間裡,您可以什麼都不做,只是悠閒地度過時光。此外,鳴鳳堂效仿熊本「時習館」、會津「日新館」等藩校(武士學堂),弓道、居合道、茶道、太鼓、盆石乃至瀑布修行(瀧行)等日本文化體驗,都能在同一處由講師以日語或英語指導完成。靜享時光或投入體驗,皆可隨心選擇,願您在此度過屬於自己的時光。"],["大太鼓","鼓面直徑約2.09公尺、重約4噸,是日本最大級的長胴太鼓。由創業於1609年的石川縣淺野太鼓為紀念400週年製作。"],["弓道場","射位到靶約28公尺、可四人同時射箭的正式道場。可體會「正射必中」——以正心正姿射箭,自然命中——的弓道精神。"],["武道場","鋪設榻榻米,適用於居合道、劍道、空手道、柔術、柔道等各種武道。舞台上展示著江戶至明治時代的鎧甲。"],["青蓮舍(料亭 鳴鳳堂)","象徵「文」的建築。這裡舉辦茶道、花道、盆石、詩吟等課程,晚間作為完全預約制料亭提供正宗日本料理。料理長在日本料理之路上潛心鑽研44年以上，用心烹製每一道菜。大中小三個圓形庭院頗具特色。"],["鼓樓","鳴鳳堂視野最好的建築。四面開敞,在格天井下可一覽阿蘇的自然與田園風光,昔日曾在此擊鼓報時。"],["枯山水庭園","不用水、以砂石表現山水的禪庭。從上段的「文」經中段枯山水走向下段的「禪」,象徵心靈之旅。"],["瀑布修行場","利用阿蘇熔岩地形建造。水溫約15度的天然湧泉分為「父瀑、母瀑、子瀑」三股流下,可體驗瀑布修行。"],["洞窟·音樂堂","用於冥想與內省的空間。牆上繪有尼泊爾密教神格金剛怖畏,在岩壁迴響的聲音中感受寧靜。"],["柔術堂","第二武道場,有折上格天井與龍紋壁畫,除柔術、空手道外也用於盆石、禪學與講座。門前的苔庭與櫻花也很美。"],["六角堂","鳴鳳堂最早建造的建築，是祈禱的場所。"],["三昧堂","四面門扉皆可打開，是在鳴鳳堂度過閒適時光的空間。"]]],
"ko":["메이호도 소개・시설 안내",[["메이호도","메이호도는 아소산 기슭, 약 56,000㎡의 부지에 41동의 일본 건축이 자리한 곳입니다. 에도 시대 중기 중급 무사의 생활을 본보기로 약 40년에 걸쳐 한 동 한 동 지어 왔습니다. 숲에 둘러싸인 조용한 일본식 공간에서 아무것도 하지 않고 느긋하게 보내는 시간 자체를 즐기실 수 있습니다. 또한 구마모토의 '지슈칸', 아이즈의 '닛신칸' 등 번교(무사의 학당)를 본받아, 궁도, 이아이도, 다도, 다이코, 본세키, 그리고 폭포 수행(다키교)까지 일본 문화 체험을 한곳에서 강사의 일본어 또는 영어 안내로 즐기실 수 있습니다. 조용히 쉬시는 시간도, 체험에 몰두하시는 시간도 취향에 맞게 고르시어, 뜻하시는 대로 편안한 시간을 보내시기 바랍니다."],["대태고","북면 지름 약 2.09m, 무게 약 4톤으로 일본 최대급 나가도 다이코입니다. 1609년 창업한 이시카와현 아사노 다이코가 400주년 기념으로 제작했습니다."],["궁도장","사위에서 과녁까지 28m, 네 명이 함께 쏠 수 있는 정식 도장입니다. 바른 마음과 자세로 쏘면 자연히 맞는다는 '정사필중'의 정신을 느낄 수 있습니다."],["무도장","다다미가 깔려 있어 이아이도, 검도, 가라테, 유술, 유도 등 모든 무도에 대응합니다. 무대에는 에도~메이지 시대의 갑옷이 전시되어 있습니다."],["세이렌샤(료테이 메이호도)","'문'을 상징하는 건물로 다도, 화도, 분세키, 시긴 등의 수업이 열리며, 밤에는 완전 예약제 료테이로 정통 일본 요리를 제공합니다. 44년 이상 일본 요리의 길을 걸어온 요리장이 한 접시 한 접시 정성을 담아 요리합니다. 크고 작은 세 개의 원형 정원이 특징입니다."],["고로(북루)","메이호도에서 전망이 가장 좋은 건물입니다. 사방이 트인 격천장 아래에서 아소의 자연과 전원을 한눈에 볼 수 있으며, 예전에는 시간을 알리는 북이 놓여 있었습니다."],["가레산스이 정원","물 없이 모래와 돌로 산수를 표현한 선(禪)의 정원입니다. 위의 '문'에서 가운데 가레산스이를 지나 아래의 '선'으로 향하는 마음의 여정을 나타냅니다."],["폭포 수행장","아소의 용암 지형을 살린 폭포입니다. 수온 약 15도의 천연 용천수가 '아버지, 어머니, 아이' 세 줄기로 떨어지며 폭포 수행을 체험할 수 있습니다."],["동굴·음악당","명상과 성찰을 위한 공간입니다. 벽에는 네팔 밀교의 신격 바즈라바이라바가 그려져 있으며, 바위에 울리는 소리 속에서 고요함을 느낄 수 있습니다."],["유술당","제2 무도장으로 오리아게 격천장과 용 벽화가 특징이며, 유술, 가라테 외에 분세키, 선 공부, 강연회에도 쓰입니다. 앞뜰의 이끼 정원과 벚꽃도 볼거리입니다."],["육각당(롯카쿠도)","메이호도에서 가장 먼저 지어진 건물로, 기도를 드리는 곳입니다."],["산마이도(삼매당)","사방의 문이 열리는 건물로, 메이호도에서의 시간을 보낼 수 있는 공간입니다."]]],
"th":["เกี่ยวกับเมโฮโด・สิ่งอำนวยความสะดวก",[["เมโฮโด","เมโฮโดตั้งอยู่เชิงเขาอาโซะ มีอาคารสถาปัตยกรรมญี่ปุ่น 41 หลังกระจายอยู่บนพื้นที่ราว 56,000 ตารางเมตร สร้างขึ้นโดยใช้วิถีชีวิตของซามูไรชั้นกลางในสมัยเอโดะตอนกลางเป็นแบบอย่าง และค่อยๆ สร้างทีละหลังตลอดเวลากว่า 40 ปี ท่ามกลางป่าและความเงียบสงบของพื้นที่แบบญี่ปุ่น ท่านสามารถใช้เวลาพักผ่อนอย่างไม่เร่งรีบได้ตามสบาย นอกจากนี้ ตามแบบอย่างของโรงเรียนประจำแคว้น เช่น จิชูกังในคุมาโมโตะ และนิชชินกังในไอซุ ที่นี่ยังมีกิจกรรมวัฒนธรรมญี่ปุ่น เช่น คิวโด (ยิงธนูญี่ปุ่น) อิไอโด พิธีชงชา ไทโกะ บงเซกิ และการฝึกใต้น้ำตก (ทากิเกียว) ให้ลองได้ภายในพื้นที่เดียว โดยมีผู้สอนแนะนำเป็นภาษาญี่ปุ่นหรือภาษาอังกฤษ จะพักผ่อนอย่างเงียบสงบหรือร่วมกิจกรรมก็เลือกได้ตามความชอบ ขอให้ท่านใช้เวลาที่นี่ในแบบของท่านเอง"],["กลองไทโกะยักษ์","กลองนากาโดะไทโกะขนาดใหญ่ที่สุดแห่งหนึ่งของญี่ปุ่น หน้ากลองกว้างประมาณ 2.09 เมตร หนักประมาณ 4 ตัน สร้างโดยอาซาโนะไทโกะแห่งจังหวัดอิชิกาวะ (ก่อตั้งปี 1609) เนื่องในโอกาสครบรอบ 400 ปี"],["สนามคิวโด","สนามยิงธนูมาตรฐานสำหรับผู้ยิงสี่คน ระยะถึงเป้า 28 เมตร สัมผัสจิตวิญญาณของ 'เซชะ ฮิตชู' เมื่อยิงด้วยใจและท่าทางที่ถูกต้อง ลูกธนูจะเข้าเป้าเอง"],["โรงฝึกบูโด","โรงฝึกพื้นเสื่อทาทามิ ใช้ฝึกอิไอโด เคนโด้ คาราเต้ ยูจุตสึ ยูโด และศิลปะการต่อสู้อื่นๆ บนเวทีจัดแสดงชุดเกราะตั้งแต่สมัยเอโดะถึงเมจิ"],["เซเรนชะ (เรียวเท เมโฮโด)","อาคารที่เป็นสัญลักษณ์ของ 'บุน' (วัฒนธรรม) ใช้ฝึกพิธีชงชา การจัดดอกไม้ บงเซกิ และชิกิน ในช่วงค่ำเป็นร้านอาหารญี่ปุ่นแบบเรียวเทที่ต้องจองล่วงหน้า หัวหน้าเชฟผู้อุทิศตนให้กับอาหารญี่ปุ่นมากว่า 44 ปี ปรุงทุกจานด้วยความใส่ใจ สวนที่มีวงกลมสามวงเป็นจุดเด่นของที่นี่"],["หอกลอง (โครอ)","อาคารที่มองเห็นทิวทัศน์ได้กว้างที่สุดในเมโฮโด ใต้เพดานไม้แบบตาราง มองเห็นธรรมชาติและทุ่งนาของอาโซะ ในอดีตเคยมีกลองสำหรับตีบอกเวลา"],["สวนหินคาเรซันซุย","สวนเซนที่ใช้ทรายและหินแทนภูเขาและสายน้ำโดยไม่ใช้น้ำจริง เดินจากชั้นบนของ 'บุน' ผ่านสวนหิน ลงสู่ชั้นล่างของ 'เซน' เปรียบเสมือนการเดินทางของจิตใจ"],["ลานน้ำตก (โอทากิบะ)","ลานน้ำตกที่ใช้ภูมิประเทศจากลาวาของอาโซะ น้ำพุธรรมชาติอุณหภูมิราว 15 องศา ไหลเป็นสามสาย คือ น้ำตกพ่อ น้ำตกแม่ และน้ำตกลูก สามารถลองฝึกใต้น้ำตก (ทากิเกียว) ได้"],["ถ้ำและหอดนตรี","พื้นที่สำหรับการทำสมาธิ ผนังวาดภาพวัชรไภรวะจากพุทธศาสนาตันตระของเนปาล เสียงที่สะท้อนกับหินช่วยให้รู้สึกถึงความสงบ"],["โรงฝึกยูจุตสึ","โรงฝึกศิลปะการต่อสู้แห่งที่สอง มีเพดานยกสูงแบบตารางและภาพวาดมังกร ใช้สำหรับบงเซกิ การศึกษาเซน และการบรรยายด้วย มีสวนมอสและต้นซากุระ"],["ร็อกกาคุโด (หอหกเหลี่ยม)","อาคารหลังแรกที่สร้างขึ้นในเมโฮโด เป็นสถานที่สำหรับสวดภาวนา"],["ซันไมโด","อาคารที่เปิดประตูได้ทั้งสี่ด้าน เป็นพื้นที่สำหรับใช้เวลาอย่างสงบในเมโฮโด"]]]};window.__MHTH=MH.th;
function txOpen(){var X=TX[LG]||TX.en,I=INFO[LG]||INFO.en,w=$("em");if(!w){w=document.createElement("div");w.id="em";document.body.appendChild(w);}
  var tms=[];for(var h=5;h<=23;h++){tms.push(("0"+h).slice(-2)+":00");tms.push(("0"+h).slice(-2)+":30");}
  var d=new Date(),ds=[];for(var i=0;i<7;i++){var x=new Date(d.getFullYear(),d.getMonth(),d.getDate()+i);ds.push((i===0?X.today+" ":i===1?X.tmr+" ":"")+(x.getMonth()+1)+"/"+x.getDate());}
  function sel(id,arr,v){return '<select id="'+id+'">'+arr.map(function(a){return '<option'+(a===v?' selected':'')+'>'+esc(a)+'</option>';}).join("")+'</select>';}
  w.innerHTML='<div class="em-in"><div class="em-hd inf"><b>🚕 '+esc(X.t)+'</b><button type="button" id="em-x">'+esc(I.c)+'</button></div><div class="em-s"><p>'+esc(X.note)+'</p>'+
  '<label class="tx-l">'+esc(X.dest)+sel("tx-d",X.dests.concat([X.other]),X.dests[0])+'</label><input id="tx-do" class="tx-i" placeholder="'+esc(X.otherPh)+'" style="display:none">'+
  '<div class="tx-r"><label class="tx-l">'+esc(X.day)+sel("tx-day",ds,ds[0])+'</label><label class="tx-l">'+esc(X.time)+sel("tx-t",tms,"10:00")+'</label></div>'+
  '<div class="tx-r"><label class="tx-l">'+esc(X.ppl)+sel("tx-p",["1","2","3","4","5","6","7","8","9"],"2")+'</label><label class="tx-l">'+esc(X.bag)+sel("tx-b",X.bags,X.bags[0])+'</label></div>'+
  '<label class="tx-l">'+esc(X.memo)+'<input id="tx-m" class="tx-i" placeholder="'+esc(X.memoPh)+'"></label><button type="button" class="inf-b inf-ask" id="tx-go">'+esc(X.make)+'</button></div></div>';
  w.classList.add("on");w.scrollTop=0;$("em-x").onclick=function(){w.classList.remove("on");};
  $("tx-d").onchange=function(){$("tx-do").style.display=this.value===X.other?"block":"none";};
  $("tx-go").onclick=function(){var dv=$("tx-d").value;if(dv===X.other)dv=$("tx-do").value.trim()||"-";w.classList.remove("on");qkFill(X.msg({d:dv,day:$("tx-day").value,t:$("tx-t").value,p:$("tx-p").value,b:$("tx-b").value,m:$("tx-m").value.trim()}));};}
function mhOpen(){var M=MH[LG]||MH.en,I=INFO[LG]||INFO.en,w=$("em");if(!w){w=document.createElement("div");w.id="em";document.body.appendChild(w);}
  w.innerHTML='<div class="em-in"><div class="em-hd inf"><b>'+esc(M[0])+'</b><button type="button" id="em-x">'+esc(I.c)+'</button></div>'+M[1].map(function(s){return '<div class="em-s"><h3>'+esc(s[0])+'</h3><p>'+esc(s[1])+'</p></div>';}).join("")+'</div>';
  w.classList.add("on");w.scrollTop=0;$("em-x").onclick=function(){w.classList.remove("on");};}
$("qk").addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;var k=b.getAttribute("data-x");if(k==="ms")qkFill((TX[LG]||TX.en).ms[1]);else if(k==="tx")txOpen();else if(k==="mh")mhOpen();});
var ui3=ui;ui=function(){ui3();var bx=$("qk").querySelector(".qk-b"),X=TX[LG]||TX.en;if(!bx)return;var ab=bx.querySelector(".qk-ab");
  function mk(k,t,c){var x=document.createElement("button");x.type="button";x.setAttribute("data-x",k);if(c)x.className=c;x.textContent=t;bx.insertBefore(x,ab);}
  mk("ms",X.ms[0]);mk("tx","🚕 "+X.tx);mk("mh",X.mh,"qk-ab");};

var mhO=mhOpen;mhOpen=function(){mhO();var w=$("em").querySelector(".em-in"),I=INFO[LG]||INFO.en;var d=document.createElement("div");d.className="em-s mh-map";d.innerHTML='<div class="mh-ld">⏳</div>';w.insertBefore(d,w.children[1]);var a=document.createElement("a");a.className="inf-b";a.href=gmap("鳴鳳堂 阿蘇");a.target="_blank";a.rel="noopener";a.textContent="📍 Google Maps";d.appendChild(a);
 function put(x){var l=d.querySelector(".mh-ld");if(!x){if(l)l.remove();return;}var im=new Image();im.src=x;im.alt="Map";if(l)l.replaceWith(im);}
 if(window.__MAP)put(window.__MAP);else google.script.run.withSuccessHandler(function(x){window.__MAP=x;put(x);}).withFailureHandler(function(){put("");}).guestMapImg();};
var ui4=ui;ui=function(){ui4();var b=$("qk").querySelector('[data-x="mh"]');if(b)b.textContent="🗺 "+(MH[LG]||MH.en)[0];};


(function(){var l=document.createElement("link");l.rel="stylesheet";l.href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@500;600&family=Noto+Sans+JP:wght@400;500;700&display=swap";document.head.appendChild(l);})();
var DS={ja:["Guest Services","ゲストサービス","メッセージ","日本文化体験施設 ・ 熊本県阿蘇市"],en:["Guest Services","Concierge","Messages","Japanese culture experience · Aso, Kumamoto"],zh:["Guest Services","宾客服务","留言","日本文化体验设施 ・ 熊本县阿苏市"],"zh-TW":["Guest Services","賓客服務","留言","日本文化體驗設施 ・ 熊本縣阿蘇市"],ko:["Guest Services","게스트 서비스","메시지","일본 문화 체험 시설 ・ 구마모토현 아소시"]};
var DI={
am:'<path d="M9.5 3h5M10.5 3v3.2L8.6 8.4c-.4.4-.6.9-.6 1.4V19a2 2 0 002 2h4a2 2 0 002-2V9.8c0-.5-.2-1-.6-1.4l-1.9-2.2V3"/><path d="M8 13h8"/>',
bd:'<path d="M3 19v-7.5A2.5 2.5 0 015.5 9h13a2.5 2.5 0 012.5 2.5V19M3 15h18"/><rect x="5.5" y="5" width="5.5" height="4" rx="1.2"/><rect x="13" y="5" width="5.5" height="4" rx="1.2"/>',
tw:'<rect x="5" y="3.5" width="14" height="17" rx="2"/><path d="M5 8h14M9 13h6M9 16.5h6"/>',
ex:'<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.4"/>',
rs:'<path d="M3.5 12h17a8.5 8.5 0 01-17 0z"/><path d="M9 21h6M14.5 3l-3 8M20 4.5l-5.5 6.5"/>',
ss:'<path d="M2.5 19.5l6.5-10 4 5.5 3-4 5.5 8.5z"/><circle cx="17" cy="5.5" r="1.8"/>',
ms:'<path d="M12 20.5c-4.5 0-7.6-3-8.5-6.6 3.4-.2 6.4 1.2 8.5 4.4 2.1-3.2 5.1-4.6 8.5-4.4-.9 3.6-4 6.6-8.5 6.6z"/><path d="M12 18.3c-2.2-3.4-2.2-8 0-12.3 2.2 4.3 2.2 8.9 0 12.3z"/>',
tx:'<path d="M5 16.5V12l2.2-5h9.6L19 12v4.5"/><path d="M3 12h18v4.5H3z"/><circle cx="7.5" cy="18.5" r="1.6"/><circle cx="16.5" cy="18.5" r="1.6"/><path d="M10 4.5h4"/>',
mh:'<path d="M2.5 6.5h19M4.5 4h15M7 6.5V21M17 6.5V21M5.5 10.5h13"/>',
ab:'<path d="M2 20l6.5-10.5 3 4 2.5-3.5L22 20z"/><path d="M11.5 7c.2-1.8 1.2-3 3-3.5M14 7.5c.8-1 1.8-1.4 3-1.3"/>',
em:'<path d="M12 3.5L2.5 20h19z"/><path d="M12 10v4.5"/><circle cx="12" cy="17.3" r=".6"/>',
ck:'<path d="M4 17h16M6 17a6 6 0 0112 0M12 8V6.5M10.5 6.5h3"/>'};
function dSvg(k){return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">'+(DI[k]||DI.ck)+'</svg>';}
function dStrip(s){return String(s||"").replace(/^[^0-9A-Za-z぀-ヿ㐀-鿿가-힯]+/,"").trim();}
var uiD=ui;ui=function(){uiD();var D=DS[LG]||DS.en;
  var hd=document.querySelector(".hd");if(hd&&!hd.querySelector(".sub")){var s=document.createElement("div");s.className="sub";var h1=hd.querySelector("h1");if(h1)h1.insertAdjacentElement("afterend",s);}
  var sb=hd&&hd.querySelector(".sub");if(sb)sb.textContent=D[0];
  var it=$("intro");if(it&&!it.querySelector(".ck")){var c=document.createElement("div");c.className="ck";c.innerHTML='<span class="ck-m">'+dSvg("ck")+'</span><span><div class="ck-t">'+esc(D[0])+'</div><div class="ck-s">'+esc(D[1])+'</div></span>';it.insertBefore(c,it.firstChild);}
  $("qk").querySelectorAll(".qk-b button").forEach(function(b){if(b.getAttribute("data-dz")===LG)return;var k=b.getAttribute("data-q")||b.getAttribute("data-i")||b.getAttribute("data-x");var t=dStrip(b.textContent);b.innerHTML='<span class="qi">'+dSvg(k)+'</span><span class="ql">'+esc(t)+'</span>'+(b.classList.contains("qk-ab")?'<span class="qa">›</span>':"");b.setAttribute("data-dz",LG);});
  var e=$("emb");if(e){var et=dStrip(e.textContent);e.innerHTML=dSvg("em")+'<span>'+esc(et)+'</span>';}
  var li=$("list");if(li)li.setAttribute("data-h","— "+D[2]+" —");
  var w=document.querySelector(".wrap");if(w){var f=w.querySelector(".ft");if(!f){f=document.createElement("div");f.className="ft";w.appendChild(f);}f.innerHTML='<div class="ft-l"></div><div class="ft-n">鳴鳳堂 MEIHODO</div>';}
};

(function(){var HL={ja:["公式ホームページを見る",""],en:["Official website","en/"],zh:["官方网站","zh-cn/"],"zh-TW":["官方網站","zh-tw/"],ko:["공식 홈페이지","ko/"],de:["Offizielle Website","en/"],es:["Sitio web oficial","en/"],fr:["Site officiel","en/"],pt:["Site oficial","en/"],th:["เว็บไซต์ทางการ","en/"],mn:["Албан ёсны вэбсайт","en/"]};function add(){try{var w=document.getElementById("em");if(!w||!w.classList.contains("on")||!w.querySelector(".mh-map")||w.querySelector(".mh-hp"))return;var ss=w.querySelectorAll(".em-s");if(!ss.length)return;var l=HL[LG]||HL.en,a=document.createElement("a");a.className="mh-hp";a.href="https://www.meihodo.com/"+l[1];a.target="_blank";a.rel="noopener";a.textContent=l[0]+" ›";a.style.cssText="display:block;margin:16px 0 10px;padding:14px;text-align:center;border:1px solid #b89b5e;border-radius:12px;color:#6b5320;font-size:15px;font-weight:700;text-decoration:none;background:#fffdf7";var last=ss[ss.length-1];last.parentNode.insertBefore(a,last.nextSibling);}catch(x){}}try{new MutationObserver(add).observe(document.documentElement,{childList:true,subtree:true,attributes:true,attributeFilter:["class"]});}catch(x){}})();
var HPU={"久木野庵":"https://www.kuginoan.com/","和み食堂":"https://nagomisyokudou.foodre.jp/","創作料理 いちの川":"https://www.aso-ichinokawa.com/","日本料理 さか本":"https://nihonryorisakamoto.com/ja/","あそ路":"https://asoji.com/","阿蘇料理 ひめ路":"https://aso-himeji.jimdofree.com/","高森田楽保存会":"https://dengaku-hozonkai.com/","高森田楽の里":"https://www.dengakunosato.com/","よかよか亭 あか牛館 宮地店":"https://www.yokayoka-miyazi.com/","よかよか亭 坂梨本店":"https://www.yokayoka-sakanashi.com/","レストラン 藤屋":"https://fujiyakankou.wixsite.com/restaurantfujiya","あか牛の館":"https://www.aso-kugino.jp/akaushi.html","スーパーセンター トライアル 阿蘇店":"https://www.trial-net.co.jp/shops/828/","ホームワイド 阿蘇店":"https://tenpo.aeon-kyushu.info/homewide/detail/hw-aso/","スーパーマーケット みやはら 内牧店":"https://s-miyahara.com/","ダイレックス 阿蘇店":"https://www.ds-direx.co.jp/list/detail/7108","道の駅 阿蘇":"https://www.aso-denku.jp/","道の駅阿蘇":"https://www.aso-denku.jp/","阿蘇ファームランド":"https://asofarmland.co.jp/","ドラッグストアコスモス 内牧店":"https://www.cosmospc.co.jp/shop/kyushu/kumamoto/55604.html","ドラッグストアコスモス 阿蘇一の宮店":"https://www.cosmospc.co.jp/shop/kyushu/kumamoto/18524.html","ドラッグストアモリ 阿蘇一の宮店":"https://www.doramori.co.jp/store/8014.html","阿蘇坊中温泉 夢の湯":"https://aso-yumenoyu.com/","コスギリゾート 湯ら癒ら":"https://www.kosugiresort.com/spa/","阿蘇内牧温泉 湯巡追荘":"https://yumeoisou.com/","内牧温泉":"https://aso-onsen.net/","らーめん ぎゃん。":"https://www.instagram.com/ramen_gyan.gyan.gyaaan/","大阿蘇ラーメン 火の国":"https://www.instagram.com/ooaso.ra_men.hinokuni/","尺間ラーメン":"https://www.instagram.com/shakuma.ramen.aso/","文吾うどん":"https://www.instagram.com/bungo_udon/","田子山":"https://www.instagram.com/tangoyama_restaurant/","阿蘇神社":"https://asojinja.or.jp/","大観峰":"https://www.asocity-kanko.jp/spot/daikanbou/","米塚":"https://www.asocity-kanko.jp/spot/komeduka/","草千里ヶ浜":"https://www.asocity-kanko.jp/spot/kusasenri/","阿蘇山 中岳火口":"https://www.aso-volcano.jp/","白川水源":"https://www.vill.minamiaso.lg.jp/kiji0031111/index.html","押戸石の丘":"https://oshitoishi.net/","黒川温泉":"https://www.kurokawaonsen.or.jp/","鍋ヶ滝公園":"https://ogunitown.info/nabegataki/","熊本城":"https://castle.kumamoto-guide.jp/","湯布院":"https://yufuin.gr.jp/","高千穂峡":"https://takachiho-kanko.info/","別府":"https://www.beppu-jigoku.com/"};var HPLB={"ja":"公式サイト","en":"Official website","zh":"官方网站","zh-TW":"官方網站","ko":"공식 사이트","th":"เว็บไซต์ทางการ","fr":"Site officiel","es":"Sitio web oficial","de":"Offizielle Website","pt":"Site oficial","mn":"Албан ёсны вэбсайт"};function HPA(o){var u=HPU[o.n];return u?'<a class="pl-hp" href="'+u+'" target="_blank" rel="noopener">'+esc(u.indexOf("instagram.com")>=0?"Instagram":(HPLB[LG]||HPLB.en))+'</a>':"";}
var VOLT={"ja": ["阿蘇山 火口規制情報(ただいまの状況)", "読み込み中…", "最新の規制情報を見る ›"], "en": ["Mt. Aso crater restrictions (current)", "Loading…", "See the latest information ›"], "zh": ["阿苏山火口管制信息(当前状况)", "加载中…", "查看最新管制信息 ›"], "zh-TW": ["阿蘇山火口管制資訊(目前狀況)", "載入中…", "查看最新管制資訊 ›"], "ko": ["아소산 화구 규제 정보(현재 상황)", "불러오는 중…", "최신 규제 정보 보기 ›"], "th": ["ข้อมูลการจำกัดพื้นที่ปล่องภูเขาไฟอาโสะ (สถานะปัจจุบัน)", "กำลังโหลด…", "ดูข้อมูลล่าสุด ›"]};function VOLH(){setTimeout(volLoad,0);var T=VOLT[LG]||VOLT.en;return '<a href="https://www.aso-volcano.jp/" target="_blank" rel="noopener" style="display:block;margin:0 0 14px;padding:14px 16px;border:1.5px solid #b23a2e;border-radius:12px;background:#fff6f4;color:#1a1a1a;text-decoration:none"><b style="display:block;color:#b23a2e;font-size:15px;margin-bottom:6px">'+esc(T[0])+'</b><span id="volc-s" style="display:block;font-size:14px;line-height:1.6">'+esc(T[1])+'</span><em style="display:block;font-style:normal;margin-top:8px;font-size:13px;color:#b23a2e">'+esc(T[2])+'</em></a>';}function volLoad(){try{google.script.run.withSuccessHandler(function(r){var e=document.getElementById("volc-s");if(!e)return;if(!r||!r.s){e.style.display="none";return;}e.textContent=(LG==="ja"?r.s:(r.e||r.s));}).withFailureHandler(function(){var e=document.getElementById("volc-s");if(e)e.style.display="none";}).guestVolc();}catch(x){}}
/* Keep accented Latin letters and Thai when trimming leading icons from labels */
try{dStrip=function(s){return String(s||"").replace(/^[^0-9A-Za-z\u00C0-\u024F\u0400-\u04FF\u0E00-\u0E7F\u3040-\u30FF\u3400-\u9FFF\uAC00-\uD7AF]+/,"").trim();};}catch(e){}
/* More languages: Thai, French, Spanish, German */
(function(){try{var X={
th:{lb:"ไทย",intro:"ส่งข้อความถึงพนักงานของเราได้ทุกเรื่องที่คุณต้องการระหว่างการเข้าพัก",sm:"เราจะตอบกลับโดยเร็วที่สุด คำตอบจะแสดงในหน้านี้ (เปิดหน้านี้ไว้ หรือสแกนคิวอาร์โค้ดอีกครั้งภายหลัง)",urg:"กรณีฉุกเฉิน (ไฟไหม้ บาดเจ็บ เจ็บป่วยกะทันหัน) โทร 119",ph:"พิมพ์ข้อความ",send:"ส่ง",empty:"ยังไม่มีข้อความ",staff:"พนักงานเมโฮโด",sent:"ส่งแล้ว",fail:"ส่งไม่สำเร็จ กรุณาลองอีกครั้ง",many:"ส่งข้อความมากเกินไป กรุณารอสักครู่"},
fr:{lb:"Français",intro:"Envoyez un message à notre équipe pour tout ce dont vous avez besoin pendant votre séjour.",sm:"Nous vous répondrons dès que possible. Les réponses s'affichent sur cette page (gardez-la ouverte ou scannez à nouveau le QR code plus tard).",urg:"En cas d'urgence (incendie, blessure, malaise soudain), appelez le 119.",ph:"Écrivez un message",send:"Envoyer",empty:"Aucun message pour le moment.",staff:"Équipe Meihodo",sent:"Envoyé",fail:"Échec de l'envoi. Veuillez réessayer.",many:"Trop de messages. Veuillez patienter un instant."},
es:{lb:"Español",intro:"Envíe un mensaje a nuestro personal sobre cualquier cosa que necesite durante su estancia.",sm:"Le responderemos lo antes posible. Las respuestas aparecen en esta página (manténgala abierta o vuelva a escanear el código QR más tarde).",urg:"En caso de emergencia (incendio, lesión, enfermedad repentina), llame al 119.",ph:"Escriba un mensaje",send:"Enviar",empty:"Aún no hay mensajes.",staff:"Personal de Meihodo",sent:"Enviado",fail:"No se pudo enviar. Inténtelo de nuevo.",many:"Demasiados mensajes. Espere un momento."},
pt:{lb:"Português",intro:"Envie uma mensagem à nossa equipe sobre qualquer coisa de que precisar durante a sua estadia.",sm:"Responderemos assim que possível. As respostas aparecem nesta página (mantenha-a aberta ou leia o código QR novamente mais tarde).",urg:"Em caso de emergência (incêndio, ferimento, mal súbito), ligue 119.",ph:"Digite uma mensagem",send:"Enviar",empty:"Ainda não há mensagens.",staff:"Equipe Meihodo",sent:"Enviado",fail:"Não foi possível enviar. Tente novamente.",many:"Muitas mensagens. Aguarde um momento."},
mn:{lb:"Монгол",intro:"Байрлах хугацаандаа хэрэгтэй бүх зүйлийн талаар манай ажилтанд мессеж илгээнэ үү.",sm:"Бид аль болох хурдан хариулна. Хариу энэ хуудсанд харагдана (хуудсаа нээлттэй байлгах эсвэл дараа нь QR кодыг дахин уншуулна уу).",urg:"Яаралтай үед (гал түймэр, гэмтэл, гэнэтийн өвчин) 119 руу залгана уу.",ph:"Мессеж бичих",send:"Илгээх",empty:"Одоогоор мессеж алга.",staff:"Мэйхоодогийн ажилтан",sent:"Илгээлээ",fail:"Илгээж чадсангүй. Дахин оролдоно уу.",many:"Мессеж хэт олон байна. Түр хүлээнэ үү."},
de:{lb:"Deutsch",intro:"Senden Sie unserem Team eine Nachricht zu allem, was Sie während Ihres Aufenthalts benötigen.",sm:"Wir antworten so schnell wie möglich. Antworten erscheinen auf dieser Seite (lassen Sie sie geöffnet oder scannen Sie den QR-Code später erneut).",urg:"Im Notfall (Feuer, Verletzung, plötzliche Erkrankung) rufen Sie 119 an.",ph:"Nachricht eingeben",send:"Senden",empty:"Noch keine Nachrichten.",staff:"Meihodo-Team",sent:"Gesendet",fail:"Senden fehlgeschlagen. Bitte versuchen Sie es erneut.",many:"Zu viele Nachrichten. Bitte warten Sie einen Moment."}};
for(var k in X){L[k]=X[k];if(ORD.indexOf(k)<0)ORD.push(k);}
try{var sv=localStorage.getItem("mh_lang");if(sv&&L[sv])LG=sv;else if(!sv){var n=(navigator.language||"").toLowerCase().slice(0,2);if(X[n])LG=n;}}catch(e){}
}catch(e){}})();

/* ===== Guest page v2: request forms, local guide, floating chat ===== */
var MEI_ADDR="熊本県阿蘇市永草1943-28";
var NJ={close:"閉じる",send:"この内容で送信する",note:"ご要望・メモ(任意)",pick:"項目をお選びください。",chat:"スタッフにメッセージ",chatT:"スタッフへのメッセージ",map:"地図",route:"ルート",drive:"車で約",min:"分",approx:"目安",date:"日にち",time:"時間",ppl:"人数",
am:"アメニティの補充",amN:"必要なものと数をお選びください。スタッフがお部屋までお届けいたします。",amH:"【アメニティ補充のお願い】",load:"読み込み中…",
bd:"寝具の追加",bdN:"追加をご希望の寝具と数をお選びください。",bdH:"【寝具追加のお願い】",bd1:"枕",bd2:"掛け布団",bd3:"敷布団",bd4:"毛布",
tw:"タオルの補充",twN:"必要なタオルと枚数をお選びください。",twH:"【タオル補充のお願い】",tw1:"バスタオル",tw2:"フェイスタオル(ハンドタオル)",tw3:"バスマット",
ex:"体験予約・お問い合わせ",exN:"武道から、茶道・盆石・和太鼓まで。日本文化の精神と所作に、身をもって触れていただけます(すべて事前予約制)。各体験の内容は公式サイトでご覧いただけます。",exL:"詳細を見る(公式サイト)",exP:"ご希望の体験(複数選択可)",exT:"ご希望の時間帯",exT1:"午前",exT2:"午後",exT3:"夕方",exT4:"おまかせ",exH:"【体験の予約・お問い合わせ】",exQ:"質問・ご要望",
e1:"弓道(1時間)",e2:"居合道(1時間)",e3:"剣道(1時間)",e4:"空手(1時間)",e5:"茶道(1時間)",e6:"盆石(1時間)",e7:"和太鼓(1時間)",e8:"華道(1時間)",e9:"侍体験(約3時間)",e10:"滝行",
gn0:"ラーメン",gn1:"うどん",gn2:"そば",gn3:"和食",gn4:"郷土料理・田楽",gn5:"焼肉・あか牛",all:"すべて",rs:"周辺のお店",rsM:"ご覧になりたい項目をお選びください。",rc0:"お食事",rc1:"ショッピング・お土産",rc3:"薬局",rc4:"温泉",rd0:"和食・焼肉・ラーメン・そば など",rd1:"スーパー・ホームセンター・道の駅 など",rd3:"ドラッグストア",rd4:"日帰り温泉・家族風呂",rn0:"所要時間はお車での目安です。和食・焼肉はご予約を代行いたします。",rn1:"日用品・食料品・阿蘇のお土産が揃うお店です。",rn3:"急な体調不良の際は、スタッフへご連絡ください。",rn4:"日帰り入浴の可否は、お出かけ前にご確認ください。",rsB:"周辺のお店へ戻る",ct0:"お食事",ct1:"ショッピング",ct2:"お土産",ct3:"薬局",ct4:"温泉",rsN:"鳴鳳堂周辺のお食事処・お買い物・薬局・温泉をご案内いたします。所要時間はお車での目安です。営業日・営業時間は変更となる場合がございますので、お出かけ前にご確認ください。和食・焼肉のお店は、ご予約の代行も承ります。お店の混雑状況や営業状況によっては、ご希望に添えない場合がございます。",rsAv:"お店の状況によっては、ご希望の日時でご予約をお取りできない場合がございます。スタッフより確認のご連絡を差し上げます。",rsA:"このお店の予約を頼む",rsH:"【レストラン予約のお願い】",shop:"お店",
ss:"観光案内",ssN:"所要時間と距離は、鳴鳳堂からお車でお出かけになる場合の目安です。詳しい道順は「ルート」からGoogleマップでご確認ください。",ssA:"ここへのタクシーを頼む",
ms:"マッサージ",msN:"提携先「リラクル」によるマッサージを、お部屋でお受けいただけます。ご希望の日時とコースをお知らせください。",msC:"コース",msC1:"60分",msC2:"90分",msC3:"120分",msC4:"相談したい",msH:"【マッサージ予約のお願い(リラクル)】",msP:"料金表",
cl:"お部屋の清掃",clN:"ご希望の内容とタイミングをお選びください。ご外出中の清掃をご希望の場合は、お出かけの際にお知らせください。",clH:"【お部屋の清掃のお願い】",clW:"内容",clW1:"お部屋全体の清掃",clW2:"ゴミの回収のみ",clW3:"タオル交換のみ",clW4:"ベッドメイクのみ",clT:"タイミング",clT1:"今すぐ",clT2:"外出中に",clT3:"時間を指定",dn:"起こさないでください",dnN:"本日の清掃が不要な場合や、お休み中でスタッフの入室をご遠慮いただきたい場合に、お知らせください。",dnH:"【清掃不要・起こさないでください】",dn1:"本日の清掃は不要です",dn2:"起こさないでください(入室はご遠慮ください)",dnU:"いつまで",dnU0:"指定なし",dv:"タオル・アメニティのお届け",dvN:"必要なものと数をお選びください。スタッフがお部屋までお届けいたします。",dvH:"【お届けのお願い】",g1:"タオル",g2:"洗面・アメニティ",g3:"紙類",g4:"寝具",gb:"ゴミの回収もお願いする",gbT:"ゴミの回収",tb:"歯ブラシ",tp:"歯磨き粉",ct:"コットンシート",mk:"メイク落とし",sv:"シェービングクリーム",sl:"スリッパ",tl:"トイレットペーパー",ts:"ティッシュ",hp:"ハンドペーパータオル",exAv:"ご予約状況や講師の都合により、ご希望の日時・内容に添えない場合がございます。スタッフより確認のご連絡を差し上げます。",exTm:"ご希望の開始時間",ad:"大人",kd:"お子様",kdW:"お子様のみでのご参加はできません。必ず保護者の同伴が必要となります。",pplW:"人数をお選びください。",msgT:"スタッフへのメッセージ",emT:"緊急時のご案内",emS:"110 ・ 119 ・ 最寄りの病院 ・ 災害時の対応",txN:"行き先・日時・人数をお選びのうえ、お送りください。フロントにてタクシーを手配し、こちらのページでお知らせいたします。",txH:"【タクシー予約のお願い】",hh:"時",hr:"時間",mm:"分"};
var NE={close:"Close",send:"Send this request",note:"Notes (optional)",pick:"Please choose at least one item.",chat:"Message staff",chatT:"Message our staff",map:"Map",route:"Route",drive:"About",min:"min by car",approx:"approx.",date:"Date",time:"Time",ppl:"People",
am:"Amenities",amN:"Choose what you need and how many. Our staff will bring them to your room.",amH:"[Amenity request]",load:"Loading…",
bd:"Extra bedding",bdN:"Choose the bedding and quantity you need.",bdH:"[Extra bedding request]",bd1:"Pillow",bd2:"Comforter",bd3:"Futon mattress",bd4:"Blanket",
tw:"Towels",twN:"Choose the towels and how many you need.",twH:"[Towel request]",tw1:"Bath towel",tw2:"Face / hand towel",tw3:"Bath mat",
ex:"Experiences — booking & questions",exN:"Experience samurai culture and traditional Japanese arts at Meihodo (reservation required). See details on our website.",exL:"See experiences (official website)",exP:"Experiences you are interested in",exT:"Preferred time",exT1:"Morning",exT2:"Afternoon",exT3:"Evening",exT4:"Any time",exH:"[Experience booking / inquiry]",exQ:"Questions / requests",
e1:"Kyudo archery (1 hr)",e2:"Iaido (1 hr)",e3:"Kendo (1 hr)",e4:"Karate (1 hr)",e5:"Tea ceremony (1 hr)",e6:"Bonseki (1 hr)",e7:"Taiko drums (1 hr)",e8:"Ikebana (1 hr)",e9:"Samurai experience (about 3 hrs)",e10:"Waterfall meditation",
gn0:"Ramen",gn1:"Udon",gn2:"Soba",gn3:"Japanese cuisine",gn4:"Local dishes & dengaku",gn5:"Yakiniku & aka-ushi beef",all:"All",rs:"Nearby shops",rsM:"Please choose a category.",rc0:"Dining",rc1:"Shopping & souvenirs",rc3:"Pharmacies",rc4:"Hot springs",rd0:"Japanese, yakiniku, ramen, soba and more",rd1:"Supermarkets, home centers, roadside station",rd3:"Drugstores",rd4:"Day-use baths & private family baths",rn0:"Times are approximate by car. We can book Japanese and yakiniku restaurants for you.",rn1:"Shops for daily goods, groceries and Aso souvenirs.",rn3:"If you feel unwell, please contact our staff.",rn4:"Please check day-bathing availability before you go.",rsB:"Back to nearby shops",ct0:"Dining",ct1:"Shopping",ct2:"Souvenirs",ct3:"Pharmacies",ct4:"Hot springs",rsN:"Restaurants, shops, pharmacies and hot springs around Meihodo. Times are approximate by car. Opening days and hours may change, so please check before you go. For Japanese cuisine and yakiniku restaurants, we are happy to book for you, though depending on availability we may not always be able to secure a table.",rsAv:"Depending on the restaurant, we may not be able to book your preferred date and time. Our staff will contact you to confirm.",rsA:"Ask us to book this restaurant",rsH:"[Restaurant reservation request]",shop:"Restaurant",
ss:"Sightseeing",ssN:"Times and distances are approximate, by car from Meihodo. Tap \"Route\" to see the exact route on Google Maps.",ssA:"Book a taxi to this place",
ms:"Massage",msN:"Enjoy an in-room massage by our partner \"Relaxle\". Send us your preferred date, time and course.",msC:"Course",msC1:"60 min",msC2:"90 min",msC3:"120 min",msC4:"Please advise",msH:"[Massage reservation request (Relaxle)]",msP:"Price list",
cl:"Room cleaning",clN:"Choose what you need and when. If you would like us to clean while you are out, just let us know when you leave.",clH:"[Room cleaning request]",clW:"Service",clW1:"Full room cleaning",clW2:"Trash collection only",clW3:"Towel change only",clW4:"Bed making only",clT:"Timing",clT1:"Now",clT2:"While I am out",clT3:"At a set time",dn:"Do not disturb",dnN:"Let us know if you do not need cleaning today, or if you would like not to be disturbed.",dnH:"[No cleaning / Do not disturb]",dn1:"No cleaning needed today",dn2:"Do not disturb (please do not enter)",dnU:"Until",dnU0:"Not specified",dv:"Towels & amenities",dvN:"Choose the items and quantities you need. Our staff will bring them to your room.",dvH:"[Delivery request]",g1:"Towels",g2:"Bathroom amenities",g3:"Paper goods",g4:"Bedding",gb:"Please also collect the trash",gbT:"Trash collection",tb:"Toothbrush",tp:"Toothpaste",ct:"Cotton pads",mk:"Makeup remover",sv:"Shaving cream",sl:"Slippers",tl:"Toilet paper",ts:"Tissues",hp:"Paper hand towels",exAv:"Depending on availability, we may not be able to meet your preferred date, time or experience. Our staff will contact you to confirm.",exTm:"Preferred start time",ad:"Adults",kd:"Children",kdW:"Children cannot take part on their own. A parent or guardian must accompany them.",pplW:"Please choose the number of people.",msgT:"Message our staff",emT:"Emergency information",emS:"110 · 119 · Hospitals · Disasters",txN:"Choose the destination, time and number of people, then send. Our front desk will arrange the taxi and reply on this page.",txH:"[Taxi reservation request]",hh:"h",hr:"h",mm:"m"};
var RS=[
{c:0,n:"らーめん ぎゃん。",ne:"Ramen Gyan",a:"阿蘇駅前(坊中温泉 夢の湯 敷地内)",ae:"By JR Aso Station",d:"朝8時から営業する珍しいラーメン店。豚骨らーめんや魚豚つけめんなど、太麺・細麺を選べます。",de:"A rare ramen shop open from 8 a.m. Tonkotsu ramen and fish-pork tsukemen, with thick or thin noodles.",m:12,k:7.3,q:"らーめん ぎゃん 熊本県阿蘇市黒川1539-2"},
{c:0,n:"大阿蘇ラーメン 火の国",ne:"Oaso Ramen Hinokuni",a:"阿蘇市 黒川",ae:"Kurokawa, Aso City",d:"東京で長く熊本ラーメンを作ってきた店主が開いた店。昔ながらの熊本ラーメンが味わえます。",de:"Opened by a chef who made Kumamoto ramen in Tokyo for decades — classic Kumamoto-style ramen.",m:12,k:7.4,q:"大阿蘇ラーメン 火の国 阿蘇市黒川"},
{c:0,n:"チュンチュンラーメン",ne:"Chun Chun Ramen",a:"阿蘇市 内牧温泉",ae:"Uchinomaki Onsen",d:"地元で長く親しまれる熊本ラーメンの店。豚骨スープに細麺、高菜めしとのセットも人気です。",de:"A long-loved local Kumamoto ramen shop: tonkotsu broth, thin noodles, and a set with takana rice.",m:15,k:9.2,q:"チュンチュンラーメン 阿蘇市内牧984-3"},
{c:0,n:"乙姫ラーメン",ne:"Otohime Ramen",a:"阿蘇市 乙姫(国道57号沿い)",ae:"Otohime, Route 57",d:"昭和の雰囲気が残る、国道沿いの昔ながらのラーメン店です。",de:"An old-fashioned roadside ramen shop with a Showa-era feel.",m:6,k:3.7,q:"乙姫ラーメン 阿蘇市乙姫"},
{c:0,n:"尺間ラーメン",ne:"Shakuma Ramen",a:"阿蘇市 西町",ae:"Nishimachi, Aso City",d:"黒マー油ラーメンが看板。馬骨スープの醤油ラーメンやちゃんぽんもあります。",de:"Known for black garlic-oil ramen; also horse-bone shoyu ramen and champon.",m:15,k:9.4,q:"尺間ラーメン 阿蘇市西町"},
{c:1,n:"しんちゃんうどん",ne:"Shinchan Udon",a:"阿蘇市 一の宮町",ae:"Ichinomiya, Aso City",d:"古民家の雰囲気が残るうどん店。うどん定食や豆乳キムチうどんが人気です。",de:"An udon shop in an old house; the udon set meal and soy-milk kimchi udon are favorites.",m:20,k:13.7,q:"しんちゃんうどん 阿蘇市一の宮町中通1678"},
{c:1,n:"文吾うどん",ne:"Bungo Udon",a:"阿蘇市 西町",ae:"Nishimachi, Aso City",d:"甘めの出汁ともちもちの麺。大きな海老天がのる一杯が自慢です。",de:"Sweet broth and chewy noodles, topped with a big shrimp tempura.",m:15,k:8.9,q:"文吾うどん 阿蘇市"},
{c:2,n:"馬方そば屋",ne:"Umakata Sobaya",a:"阿蘇市 永草(鳴鳳堂のすぐ近く)",ae:"Nagakusa — very close to Meihodo",d:"石臼挽きの十割そば。山芋とろろそばや高菜を使ったそばが人気で、そばとご飯物のセットもあります。",de:"Stone-ground 100% buckwheat soba; yam and takana soba are popular, with set meals.",m:4,k:1.5,q:"馬方そば屋 熊本県阿蘇市永草1351-1"},
{c:2,n:"産庵(うぶあん)",ne:"Ubuan",a:"阿蘇市 一の宮町坂梨",ae:"Sakanashi, Ichinomiya",d:"古民家のそば店。くるみ出汁との食べ比べができ、自家製漬物も味わえます。",de:"Soba in an old farmhouse — compare regular and walnut dipping broth, with homemade pickles.",m:22,k:13.8,q:"産庵 熊本県阿蘇市一の宮町坂梨1435-1"},
{c:2,n:"久木野庵",ne:"Kugino-an",a:"南阿蘇村",ae:"Minami-Aso",d:"地元・久木野の在来種のそば粉で打つ手打ちそばの店です。",de:"Handmade soba from the native buckwheat of Kugino.",m:25,k:17.1,q:"久木野庵 南阿蘇村"},
{c:3,n:"古民家レストラン 阿蘇はなびし",ne:"Aso Hanabishi",a:"阿蘇市 一の宮(阿蘇神社近く)",ae:"Ichinomiya, near Aso Shrine",d:"古民家で味わう和食。あか牛を重箱で楽しめます。",de:"Japanese cuisine in an old house, including aka-ushi beef served in a lacquered box.",m:21,k:12.3,q:"阿蘇はなびし 熊本県阿蘇市一の宮町宮地1860"},
{c:3,n:"和み食堂",ne:"Nagomi Shokudo",a:"阿蘇市 一の宮町宮地",ae:"Miyaji, Ichinomiya",d:"落ち着いた空間で、定食や熊本の料理を味わえる食堂です。",de:"A calm diner serving set meals and Kumamoto dishes.",m:16,k:10.3,q:"和み食堂 阿蘇市一の宮町宮地"},
{c:3,n:"創作料理 いちの川",ne:"Ichinokawa (creative Japanese)",a:"阿蘇市 永草(鳴鳳堂のすぐ近く)",ae:"Nagakusa — right next to Meihodo",d:"築100年を超える古民家を移した店で、季節の懐石料理が味わえます。あか牛の溶岩プレート焼きが付くコースも。週末は混み合うため予約がおすすめです。",de:"Seasonal kaiseki in a relocated 100-year-old farmhouse, with courses including aka-ushi beef grilled on lava stone. Booking recommended on weekends.",m:5,k:1.9,q:"創作料理 いちの川 熊本県阿蘇市永草1983-1"},
{c:3,n:"梅くら",ne:"Umekura",a:"阿蘇市(鳴鳳堂の近く)",ae:"Aso City — near Meihodo",d:"鳴鳳堂から近い和食のお店です。",de:"A Japanese restaurant close to Meihodo.",m:14,k:8.4,q:"32.942616,131.0799096"},
{c:3,n:"日本料理 さか本",ne:"Japanese Cuisine Sakamoto",a:"阿蘇市 永草(鳴鳳堂のすぐ近く)",ae:"Nagakusa — very close to Meihodo",d:"鳴鳳堂から近い日本料理店。会席料理から郷土料理、馬肉料理まで。昼・夜とも営業しています。",de:"A Japanese restaurant close to Meihodo — kaiseki, local dishes and horse-meat cuisine, open for lunch and dinner.",m:5,k:2.8,q:"日本料理 さか本 熊本県阿蘇市永草2562-8"},
{c:4,n:"あそ路",ne:"Asoji",a:"阿蘇市 的石(JR市ノ川駅前)",ae:"By JR Ichinokawa Station",d:"郷土料理と馬肉料理の食堂。鳴鳳堂から近く、庭を眺める席もあります。",de:"Local dishes and horse-meat cuisine near Meihodo, with garden-view seats.",m:4,k:2.3,q:"あそ路 熊本県阿蘇市阿蘇町的石1476-1"},
{c:4,n:"阿蘇料理 ひめ路",ne:"Himeji (Aso cuisine)",a:"阿蘇市 乙姫",ae:"Otohime, Aso City",d:"1986年創業の郷土料理店。古民家風の店内で阿蘇の味を楽しめます。",de:"A local-cuisine restaurant since 1986, in a farmhouse-style building.",m:6,k:3.6,q:"阿蘇料理 ひめ路 熊本県阿蘇市乙姫1732-1"},
{c:4,n:"いまきん食堂",ne:"Imakin Shokudo",a:"阿蘇市 内牧温泉",ae:"Uchinomaki Onsen",d:"1910年創業の老舗食堂。名物の「あか牛丼」で知られ、行列ができることも(昼のみ)。",de:"A diner founded in 1910, famous for its aka-ushi beef bowl. Expect a queue (lunch only).",m:16,k:9.2,q:"いまきん食堂 阿蘇市内牧"},
{c:4,n:"めしのやまいち",ne:"Meshino Yamaichi",a:"阿蘇市 内牧温泉",ae:"Uchinomaki Onsen",d:"漬物店直営の食堂。あか牛ステーキ丼や高菜めし、だご汁などの郷土料理が味わえます。",de:"Run by a pickle shop: aka-ushi steak bowl, takana rice, dago-jiru and more.",m:15,k:9.2,q:"めしのやまいち 阿蘇市内牧"},
{c:4,n:"高森田楽保存会",ne:"Takamori Dengaku Hozonkai",a:"高森町",ae:"Takamori",d:"囲炉裏を囲み、炭火で焼く田楽や串焼きを味わう古民家のお店です。",de:"Dengaku skewers grilled over charcoal around an irori hearth in an old farmhouse.",m:39,k:29.2,q:"高森田楽保存会 阿蘇郡高森町"},
{c:4,n:"高森田楽の里",ne:"Takamori Dengaku-no-Sato",a:"高森町",ae:"Takamori",d:"囲炉裏で焼く伝統の田楽と、地鶏の炭火焼きのお店です。",de:"Traditional hearth-grilled dengaku and charcoal-grilled local chicken.",m:35,k:25.9,q:"高森田楽の里 阿蘇郡高森町"},
{c:5,n:"大衆焼肉 月",ne:"Taishu Yakiniku Tsuki",a:"阿蘇市 内牧温泉",ae:"Uchinomaki Onsen",d:"内牧温泉街の焼肉店。あか牛の焼肉や馬刺しが味わえます。",de:"A yakiniku restaurant in Uchinomaki Onsen serving aka-ushi beef and horse sashimi.",m:16,k:9.2,q:"大衆焼肉 月 熊本県阿蘇市内牧227-20"},
{c:5,n:"田子山",ne:"Tagoyama",a:"阿蘇市 外輪山(内牧から車で約5分)",ae:"Outer rim, 5 min from Uchinomaki",d:"外輪山の眺めの良い場所にある焼肉店。あか牛の焼肉ランチが楽しめます。",de:"Yakiniku with a view of the outer rim; aka-ushi beef lunch sets.",m:14,k:8.6,q:"田子山 焼肉 阿蘇市"},
{c:5,n:"よかよか亭 あか牛館 宮地店",ne:"Yokayokatei Akaushikan Miyaji",a:"阿蘇市 一の宮(JR宮地駅前)",ae:"By JR Miyaji Station",d:"精肉店直営。あか牛丼とだご汁のセットや焼肉、郷土料理まで。",de:"Run by a butcher: aka-ushi beef bowls, yakiniku and local dishes.",m:17,k:10.8,q:"よかよか亭 あか牛館 宮地店"},
{c:5,n:"よかよか亭 坂梨本店",ne:"Yokayokatei Sakanashi",a:"阿蘇市 一の宮町坂梨",ae:"Sakanashi, Ichinomiya",d:"肉屋直営のあか牛料理のお店です。",de:"Aka-ushi beef dishes from a butcher-run restaurant.",m:22,k:14.1,q:"よかよか亭 坂梨本店"},
{c:5,n:"レストラン 藤屋",ne:"Restaurant Fujiya",a:"阿蘇市 一の宮",ae:"Ichinomiya, Aso City",d:"あか牛の専門店。ステーキやハンバーグ、ハヤシライスなど。",de:"An aka-ushi specialist — steak, hamburg steak and hayashi rice.",m:18,k:11,q:"レストラン 藤屋 阿蘇市"},
{c:5,n:"あか牛の館",ne:"Akaushi-no-Yakata",a:"南阿蘇村(道の駅 敷地内)",ae:"Minami-Aso roadside station",d:"精肉店直営の焼肉店。ランチの焼肉定食が人気です。",de:"Butcher-run yakiniku with popular lunch sets.",m:26,k:18.3,q:"あか牛の館 南阿蘇"},
{c:6,n:"スーパーセンター トライアル 阿蘇店",ne:"Super Center TRIAL Aso",a:"阿蘇市 黒川",ae:"Kurokawa, Aso City",d:"食料品から日用品・衣料品まで幅広く揃う大型スーパーです。",de:"A large supermarket with groceries, daily necessities and clothing.",m:13,k:8,q:"スーパーセンタートライアル阿蘇店 熊本県阿蘇市黒川1311-1"},
{c:6,n:"えびすぱーな 阿蘇店",ne:"Ebisupana Aso",a:"阿蘇市 蔵原",ae:"Kurahara, Aso City",d:"地元の食材やお惣菜が揃うスーパーマーケットです。ホームワイドと同じ敷地にございます。",de:"A supermarket with local produce and ready-made dishes, on the same site as Home Wide.",m:13,k:8.1,q:"えびすぱーな 阿蘇店 熊本県阿蘇市蔵原832-1"},
{c:6,n:"ホームワイド 阿蘇店",ne:"Home Wide Aso",a:"阿蘇市 蔵原",ae:"Kurahara, Aso City",d:"日用品・雑貨・アウトドア用品などを扱うホームセンターです。",de:"A home center for daily goods, household items and outdoor supplies.",m:13,k:8.1,q:"ホームワイド阿蘇店 熊本県阿蘇市蔵原832-1"},
{c:6,n:"スーパーマーケット みやはら 内牧店",ne:"Supermarket Miyahara Uchinomaki",a:"阿蘇市 内牧",ae:"Uchinomaki, Aso City",d:"内牧温泉街にある地元のスーパーマーケットです。",de:"A local supermarket in the Uchinomaki hot spring area.",m:14,k:8.7,q:"スーパーマーケット みやはら 内牧店 熊本県阿蘇市内牧966"},
{c:6,n:"ダイレックス 阿蘇店",ne:"Direx Aso",a:"阿蘇市 内牧",ae:"Uchinomaki, Aso City",d:"食品・日用品・医薬品を手頃な価格で扱うディスカウントストアです。",de:"A discount store for food, daily goods and medicines.",m:15,k:9.7,q:"ダイレックス 阿蘇店 熊本県阿蘇市内牧1065-1"},
{c:7,n:"道の駅 阿蘇",ne:"Michi-no-Eki Aso (roadside station)",a:"阿蘇市 黒川(JR阿蘇駅前)",ae:"Kurokawa, by JR Aso Station",d:"阿蘇の農産物・加工品・地酒など、阿蘇ならではのお土産が揃います。",de:"Local farm produce, specialty foods and sake — the place for Aso souvenirs.",m:14,k:7.5,q:"道の駅阿蘇 熊本県阿蘇市黒川1440-1"},
{c:7,n:"阿蘇ファームランド",ne:"Aso Farm Land",a:"南阿蘇村",ae:"Minamiaso Village",d:"阿蘇のお菓子や特産品など、お土産を幅広く取り揃えた大型施設です。",de:"A large complex with a wide selection of Aso sweets, local products and souvenirs.",m:13,k:8.4,q:"阿蘇ファームランド"},
{c:8,n:"ドラッグストアコスモス 内牧店",ne:"Drugstore Cosmos Uchinomaki",a:"阿蘇市 内牧",ae:"Uchinomaki, Aso City",d:"医薬品・日用品・食品を扱うドラッグストアです。",de:"A drugstore for medicines, daily goods and snacks.",m:16,k:9.4,q:"ドラッグストアコスモス 内牧店 熊本県阿蘇市内牧1208"},
{c:8,n:"ドラッグストアコスモス 阿蘇一の宮店",ne:"Drugstore Cosmos Aso Ichinomiya",a:"阿蘇市 一の宮町宮地",ae:"Ichinomiya, Aso City",d:"医薬品・日用品・食品を扱うドラッグストアです。",de:"A drugstore for medicines, daily goods and snacks.",m:16,k:10.1,q:"ドラッグストアコスモス 阿蘇一の宮店 熊本県阿蘇市一の宮町宮地4523-2"},
{c:8,n:"ドラッグストアモリ 阿蘇一の宮店",ne:"Drugstore Mori Aso Ichinomiya",a:"阿蘇市 一の宮町宮地",ae:"Ichinomiya, Aso City",d:"医薬品・日用品・食品を扱うドラッグストアです。",de:"A drugstore for medicines, daily goods and snacks.",m:16,k:10,q:"ドラッグストアモリ 阿蘇一の宮店 熊本県阿蘇市一の宮町宮地4522"},
{c:9,n:"阿蘇坊中温泉 夢の湯",ne:"Aso Bochu Onsen Yume-no-Yu",a:"阿蘇市 黒川(JR阿蘇駅前)",ae:"Kurokawa, by JR Aso Station",d:"JR阿蘇駅前にある日帰り温泉です。",de:"A day-use hot spring right by JR Aso Station.",m:12,k:7.4,q:"阿蘇 坊中温泉 夢の湯 熊本県阿蘇市黒川1538-3"},
{c:9,n:"コスギリゾート 湯ら癒ら",ne:"Kosugi Resort Yurayura",a:"阿蘇市 乙姫",ae:"Otohime, Aso City",d:"貸切の家族風呂でお過ごしいただける温泉施設です。",de:"A hot spring with private family baths you can reserve for your group.",m:7,k:3.8,q:"コスギリゾート 湯ら癒ら 熊本県阿蘇市乙姫2052-3"},
{c:9,n:"火の山温泉 どんどこ湯",ne:"Hinoyama Onsen Dondoko-yu",a:"南阿蘇村 下野",ae:"Shimono, Minamiaso Village",d:"阿蘇の山々を望む日帰り温泉です。",de:"A day-use hot spring with views of the Aso mountains.",m:10,k:5.7,q:"火の山温泉 どんどこ湯 熊本県阿蘇郡南阿蘇村下野135-1"},
{c:9,n:"阿蘇内牧温泉 湯巡追荘",ne:"Aso Uchinomaki Onsen Yumeoiso",a:"阿蘇市 内牧",ae:"Uchinomaki, Aso City",d:"内牧温泉の温泉宿です。日帰り入浴の可否はお出かけ前にご確認ください。",de:"An inn in Uchinomaki Onsen. Please check day-bathing availability before you go.",m:15,k:9,q:"阿蘇内牧温泉 湯巡追荘 熊本県阿蘇市内牧385-1"},
{c:9,n:"内牧温泉",ne:"Uchinomaki Onsen",a:"阿蘇市 内牧",ae:"Uchinomaki, Aso City",d:"阿蘇最大の温泉街。日帰り入浴ができる宿や共同浴場がございます。",de:"Aso's largest hot spring town, with inns and public baths open for day visitors.",m:18,k:10.3,q:"内牧温泉"}
];
var SS=[
{n:"道の駅阿蘇",ne:"Michi-no-Eki Aso",d:"阿蘇の野菜や特産品、お土産がそろう道の駅。JR阿蘇駅のすぐ前です。",de:"Roadside station with Aso vegetables, local products and souvenirs, right by JR Aso Station.",m:14,k:7.5,q:"道の駅阿蘇"},
{n:"内牧温泉",ne:"Uchinomaki Onsen",d:"阿蘇最大の温泉街。日帰り入浴や食べ歩きを楽しめます。",de:"Aso's largest hot-spring town — day bathing and street food.",m:18,k:10.3,q:"内牧温泉"},
{n:"阿蘇神社",ne:"Aso Shrine",d:"全国の阿蘇神社の総本社。門前町の湧き水「水基」めぐりや食べ歩きも楽しい。",de:"Head shrine of all Aso shrines in Japan. Stroll the shopping street and its spring-water fountains.",m:19,k:11.8,q:"阿蘇神社"},
{n:"大観峰",ne:"Daikanbo",d:"外輪山の最高峰。阿蘇五岳とカルデラを一望する絶景。早朝は雲海に出会えることも。",de:"Highest point of the outer rim, with a sweeping view of the caldera. Sea of clouds on some early mornings.",m:32,k:18.4,q:"大観峰"},
{n:"米塚",ne:"Komezuka",d:"お椀を伏せたような美しい小山。阿蘇パノラマラインから眺めます(登山はできません)。",de:"A perfectly shaped small volcanic cone, viewed from the Aso Panorama Line (no climbing).",m:21,k:14.3,q:"米塚 阿蘇"},
{n:"草千里ヶ浜",ne:"Kusasenri",d:"烏帽子岳のふもとに広がる大草原。乗馬もでき、阿蘇を代表する景色です。",de:"A vast grassland at the foot of Mt. Eboshi — Aso's signature view, with horse riding.",m:27,k:17.6,q:"草千里ヶ浜"},
{n:"阿蘇山 中岳火口",ne:"Mt. Aso Nakadake Crater",d:"今も噴煙を上げる活火山の火口。火山活動による立入規制があるため、お出かけ前に規制情報をご確認ください。",de:"The steaming crater of an active volcano. Access is often restricted — please check before going.",m:32,k:21.3,q:"阿蘇山 中岳火口"},
{n:"白川水源",ne:"Shirakawa Spring",d:"毎分約60トンの清水が湧き出る、名水百選の水源です。",de:"One of Japan's 100 best waters — about 60 tons of spring water a minute.",m:32,k:22,q:"白川水源"},
{n:"阿蘇ファームランド",ne:"Aso Farm Land",d:"南阿蘇のドーム型ホテルと、遊び・健康・動物ふれあいのテーマパーク。",de:"Dome-shaped resort and theme park in Minami-Aso with play, wellness and animal areas.",m:13,k:8.4,q:"阿蘇ファームランド"},
{n:"押戸石の丘",ne:"Oshitoishi Hill",d:"巨石が点在する草原の丘。360度の大パノラマが広がるパワースポットです。",de:"A grassy hill dotted with giant stones and a 360° panorama — a famous power spot.",m:41,k:25.3,q:"押戸石の丘"},
{n:"黒川温泉",ne:"Kurokawa Onsen",d:"川沿いに旅館が並ぶ情緒ある温泉郷。「入湯手形」で湯めぐりができます。",de:"A charming riverside onsen village — hop between baths with a Nyuto-tegata pass.",m:51,k:37.8,q:"黒川温泉"},
{n:"鍋ヶ滝公園",ne:"Nabegataki Falls",d:"カーテンのように広がる滝を、裏側から眺められる美しい滝です。",de:"A curtain-like waterfall you can walk behind.",m:50,k:35,q:"鍋ヶ滝公園"},
{n:"熊本城",ne:"Kumamoto Castle",d:"日本三名城のひとつ。復旧が進む雄大な天守閣は見ごたえ十分です。",de:"One of Japan's three great castles, with its restored keep.",m:94,k:42.1,q:"熊本城"},
{n:"湯布院",ne:"Yufuin",d:"大分県。由布岳のふもとの人気温泉地。金鱗湖や湯の坪街道の散策が楽しめます。",de:"Oita. Popular hot-spring town below Mt. Yufu — Lake Kinrin and Yunotsubo street.",m:95,k:71.5,q:"湯布院 金鱗湖"},
{n:"高千穂峡",ne:"Takachiho Gorge",d:"宮崎県。断崖と真名井の滝が織りなす神話の里。ボートで渓谷をめぐれます。",de:"Miyazaki. A gorge of myths with sheer cliffs and Manai Falls — rent a rowing boat.",m:79,k:59.8,q:"高千穂峡"},
{n:"別府",ne:"Beppu",d:"大分県。湧出量日本一の温泉都市。名物の「地獄めぐり」が人気です。",de:"Oita. Japan's top hot-spring city, famous for the \"Hells\" tour.",m:107,k:94.4,q:"別府 地獄めぐり"}];
var TRC={},TRB=false;
function trKeys(){var k=[],v=[];for(var x in NJ){k.push(x);v.push(NJ[x]);}
  RS.forEach(function(o,i){["n","a","d"].forEach(function(f){if(o[f]){k.push("r"+i+f);v.push(o[f]);}});});
  SS.forEach(function(o,i){["n","d"].forEach(function(f){k.push("s"+i+f);v.push(o[f]);});});return {k:k,v:v};}
function trLoad(){if(LG==="ja"||LG==="en"||TRC[LG]||TRB)return;TRB=true;var L=LG,p=trKeys();
  google.script.run.withSuccessHandler(function(a){TRB=false;if(a&&a.length===p.k.length){var o={};p.k.forEach(function(k,i){o[k]=a[i];});TRC[L]=o;if(LG===L){ui();}}}).withFailureHandler(function(){TRB=false;}).guestTr({l:L,t:p.v});}
function NT(k){if(LG==="ja")return NJ[k];var t=TRC[LG];return (LG!=="en"&&t&&t[k])||NE[k]||NJ[k];}
function FD(o,i,p,f){if(LG==="ja")return o[f];if(LG==="en")return o[f+"e"]||o[f];var t=TRC[LG];return (t&&t[p+i+f])||o[f+"e"]||o[f];}
function gmq(q){return "https://www.google.com/maps/search/?api=1&query="+encodeURIComponent(q);}
function gdir(q){return "https://www.google.com/maps/dir/?api=1&origin="+encodeURIComponent(MEI_ADDR)+"&destination="+encodeURIComponent(q)+"&travelmode=driving";}
function ov(title,body){var w=$("em");if(!w){w=document.createElement("div");w.id="em";document.body.appendChild(w);}
  w.innerHTML='<div class="em-in"><div class="em-hd inf"><b>'+esc(title)+'</b><button type="button" id="em-x">'+esc(NT("close"))+'</button></div>'+body+'</div>';
  w.classList.add("on");w.scrollTop=0;$("em-x").onclick=function(){w.classList.remove("on");};return w;}
function ovClose(){var w=$("em");if(w)w.classList.remove("on");}
function days(){var X=TX[LG]||TX.en,d=new Date(),a=[];for(var i=0;i<14;i++){var x=new Date(d.getFullYear(),d.getMonth(),d.getDate()+i);a.push((i===0?X.today+" ":i===1?X.tmr+" ":"")+(x.getMonth()+1)+"/"+x.getDate());}return a;}
function sel(id,arr,v){return '<select id="'+id+'">'+arr.map(function(a){return '<option'+(a===v?' selected':'')+'>'+esc(a)+'</option>';}).join("")+'</select>';}
function hrs(){var a=[];for(var h=5;h<=23;h++)a.push(("0"+h).slice(-2));return a;}
function mins(){var a=[];for(var m=0;m<60;m+=5)a.push(("0"+m).slice(-2));return a;}
function timeSel(id,h,m){return '<div class="tm">'+sel(id+"h",hrs(),h||"10")+'<span>:</span>'+sel(id+"m",mins(),m||"00")+'</div>';}
function tv(id){return $(id+"h").value+":"+$(id+"m").value;}
function lab(t,inner){return '<label class="tx-l">'+esc(t)+inner+'</label>';}
function stepH(items,o){o=o||0;return '<div class="st">'+items.map(function(it,i){return '<div class="st-row" data-i="'+(i+o)+'"><span class="st-l">'+esc(it.l)+(it.s?'<small>'+esc(it.s)+'</small>':'')+'</span><span class="st-c"><button type="button" class="st-b" data-d="-1" aria-label="-">−</button><b class="st-n">0</b><button type="button" class="st-b" data-d="1" aria-label="+">+</button></span></div>';}).join("")+'</div>';}
function stepWire(w){w.addEventListener("click",function(e){var b=e.target.closest(".st-b");if(!b)return;var r=b.closest(".st-row"),n=r.querySelector(".st-n"),v=Math.max(0,Math.min(20,Number(n.textContent)+Number(b.getAttribute("data-d"))));n.textContent=v;r.classList.toggle("on",v>0);});}
function stepVals(w,items){var out=[];w.querySelectorAll(".st-row").forEach(function(r){var v=Number(r.querySelector(".st-n").textContent);if(v>0){var it=items[Number(r.getAttribute("data-i"))];out.push(it.l+(it.j&&LG!=="ja"?" ("+it.j+")":"")+" ×"+v);}});return out;}
function gsend(txt){$("tx").value=txt;try{fit();}catch(e){}send();ovClose();var c=document.querySelector(".msg-card");if(c)setTimeout(function(){c.scrollIntoView({behavior:"smooth",block:"start"});},200);}
function noteH(){return lab(NT("note"),'<textarea id="f-note" class="tx-i f-note" rows="2"></textarea>');}
function noteV(){var n=$("f-note");return n&&n.value.trim()?"\n"+NT("note").replace(/\(.*?\)|(.*?)/g,"").trim()+": "+n.value.trim():"";}
function stepForm(title,lead,head,items){var w=ov(title,'<div class="em-s"><p>'+esc(lead)+'</p>'+stepH(items)+noteH()+'<button type="button" class="inf-b inf-ask" id="f-go">'+esc(NT("send"))+'</button></div>');stepWire(w);
  $("f-go").onclick=function(){var v=stepVals(w,items);if(!v.length){toast(NT("pick"));return;}gsend(NT(head)+"\n"+v.join("\n")+noteV());};}
function amOpen(){var w=ov(NT("am"),'<div class="em-s"><p>'+esc(NT("load"))+'</p></div>');
  google.script.run.withSuccessHandler(function(a){if(!$("em").classList.contains("on"))return;a=a||[];stepForm(NT("am"),NT("amN"),"amH",a.map(function(x){return {l:x.t||x.ja,j:x.ja};}));}).withFailureHandler(function(){toast(T("fail"));}).guestAmenities({l:LG});}
function bdOpen(){stepForm(NT("bd"),NT("bdN"),"bdH",[1,2,3,4].map(function(i){return {l:NT("bd"+i),j:NJ["bd"+i]};}));}
function twOpen(){stepForm(NT("tw"),NT("twN"),"twH",[1,2,3].map(function(i){return {l:NT("tw"+i),j:NJ["tw"+i]};}));}
/* 2026-12-15 施設長: 体験ごとに鳴鳳堂ホームページの詳しいページを開き、「ゲストサービスに戻る」で戻れるようにする(同じ画面の上に重ねて開くので、選んだ体験はそのまま残る) */
var EXSLUG={1:"kyudo",2:"iaido",3:"kendo",4:"karate",5:"chado",6:"bonseki",7:"taiko",8:"kado",9:"samurai",10:"takigyo"};
function exHpL(){return LG==="ja"?"ja":LG==="zh"?"zh-cn":LG==="zh-TW"?"zh-tw":LG==="ko"?"ko":"en";}
function exTx(k){var M={back:{ja:"‹ ゲストサービスに戻る",en:"‹ Back to Guest Services",zh:"‹ 返回宾客服务","zh-TW":"‹ 返回賓客服務",ko:"‹ 게스트 서비스로 돌아가기",th:"‹ กลับไปที่บริการแขก"},det:{ja:"詳細を見る",en:"Details",zh:"查看详情","zh-TW":"查看詳情",ko:"자세히 보기",th:"ดูรายละเอียด"}};return (M[k][LG]||M[k].en);}
function exDetail(i){var u="/"+exHpL()+"/experiences/"+(i?EXSLUG[i]+"/":"");var o=document.getElementById("exd-ov");if(o)o.remove();o=document.createElement("div");o.id="exd-ov";o.setAttribute("role","dialog");o.style.cssText="position:fixed;inset:0;z-index:2147483000;background:#f6f2ea;display:flex;flex-direction:column";
  o.innerHTML='<div style="flex:none;display:flex;align-items:center;gap:10px;padding:calc(env(safe-area-inset-top,0px) + 10px) 12px 10px;background:#141c30;color:#f1dfae;box-shadow:0 2px 10px rgba(0,0,0,.25)"><button type="button" id="exd-x" style="flex:none;font:700 15px/1.2 sans-serif;padding:10px 16px;border-radius:999px;border:1px solid #c9a45c;background:#c9a45c;color:#141c30;cursor:pointer">'+esc(exTx("back"))+'</button><span style="font-size:13px;opacity:.8;overflow:hidden;white-space:nowrap;text-overflow:ellipsis">meihodo.com</span></div><iframe src="'+u+'" title="Meihodo" style="flex:1;width:100%;border:0;background:#fff"></iframe>';
  document.body.appendChild(o);try{document.documentElement.style.overflow="hidden";}catch(e){}
  document.getElementById("exd-x").onclick=function(){o.remove();try{document.documentElement.style.overflow="";}catch(e){}};}
document.addEventListener("click",function(e){var a=e.target&&e.target.closest&&e.target.closest("[data-exd]");if(!a)return;e.preventDefault();e.stopPropagation();exDetail(+a.getAttribute("data-exd"));},true);
function exOpen(){var url="#";
  var ex=[1,2,3,4,5,6,7,8,9,10].map(function(i){return '<label class="ck-r ck-ph"><input type="checkbox" value="'+i+'"><i style="background-image:url(\''+HPI+EXI[i]+'\')"></i><span>'+esc(NT("e"+i))+'</span><a href="#" class="ex-dt" data-exd="'+i+'" style="display:block;margin-top:4px;font-size:12px;color:#8a6d2b;text-decoration:underline;position:relative;z-index:2">'+esc(exTx("det"))+' ›</a></label>';}).join("");
  var n0=["0","1","2","3","4","5","6","7","8","9","10"];
  var w=ov(NT("ex"),'<div class="em-s"><p>'+esc(NT("exN"))+'</p><a class="inf-b lk" href="#" data-exd="0">'+esc(NT("exL"))+' ›</a></div><div class="em-s">'+lab(NT("exP"),'<div class="ck-g">'+ex+'</div>')+'<div class="tx-r">'+lab(NT("date"),sel("f-d",days(),days()[1]))+lab(NT("exTm"),timeSel("f-t","10","00"))+'</div><div class="tx-r">'+lab(NT("ad"),sel("f-a",n0,"2"))+lab(NT("kd"),sel("f-k",n0,"0"))+'</div><div class="warn" id="f-warn" style="display:none"></div><p class="ex-note">※ '+esc(NT("exAv"))+'</p>'+lab(NT("exQ"),'<textarea id="f-note" class="tx-i f-note" rows="2"></textarea>')+'<button type="button" class="inf-b inf-ask" id="f-go">'+esc(NT("send"))+'</button></div>');
  function chk(){var a=Number($("f-a").value),k=Number($("f-k").value),wn=$("f-warn");if(a===0&&k>0){wn.textContent="⚠ "+NT("kdW");wn.style.display="block";return false;}if(a===0&&k===0){wn.textContent="⚠ "+NT("pplW");wn.style.display="block";return false;}wn.style.display="none";return true;}
  $("f-a").onchange=chk;$("f-k").onchange=function(){if(Number($("f-a").value)===0)chk();};
  $("f-go").onclick=function(){if(!chk()){toast(NT(Number($("f-k").value)>0?"kdW":"pplW"));$("f-warn").scrollIntoView({behavior:"smooth",block:"center"});return;}
    var p=[];w.querySelectorAll(".ck-g input:checked").forEach(function(c){var i=c.value;p.push(NT("e"+i)+(LG!=="ja"?" ("+NJ["e"+i]+")":""));});var n=$("f-note").value.trim();if(!p.length&&!n){toast(NT("pick"));return;}
    var k=Number($("f-k").value);gsend(NT("exH")+"\n"+p.join("\n")+"\n"+NT("date")+": "+$("f-d").value+" "+tv("f-t")+"\n"+NT("ad")+": "+$("f-a").value+(k?" / "+NT("kd")+": "+k:"")+(n?"\n"+NT("exQ")+": "+n:""));};}
function cardH(o,i,p,acts){var sub=LG!=="ja"?'<small class="pl-j">'+esc(o.n)+'</small>':"";var meta=(o.a?'<span>'+esc(FD(o,i,p,"a"))+'</span>':"")+(o.g?'<span>'+esc(FD(o,i,p,"g"))+'</span>':"");
  return '<div class="pl"><div class="pl-hd"><div><b>'+esc(FD(o,i,p,"n"))+'</b>'+sub+'</div><div class="pl-dist">'+(o.m>=60?'<b>'+Math.floor(o.m/60)+'</b><span>'+esc(NT("hr"))+'</span><b>'+(o.m%60)+'</b><span>'+esc(NT("min"))+'</span>':'<b>'+o.m+'</b><span>'+esc(NT("min"))+'</span>')+'<small>'+o.k+' km</small></div></div>'+(meta?'<div class="pl-m">'+meta+'</div>':"")+'<p>'+esc(FD(o,i,p,"d"))+'</p><div class="pl-a"><a href="'+gmq(o.q)+'" target="_blank" rel="noopener">'+esc(NT("map"))+'</a><a href="'+gdir(o.q)+'" target="_blank" rel="noopener">'+esc(NT("route"))+'</a>'+HPA(o)+acts+'</div></div>';}
function rsOpen(){var IC={0:'<path d="M7 3v8a2 2 0 0 0 2 2v8M7 3v5M11 3v5M17 3c-1.7 0-3 2-3 5s1.3 4 3 4v9"/>',1:'<path d="M5 8h14l-1 12H6L5 8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',3:'<rect x="4" y="7" width="16" height="13" rx="2"/><path d="M12 10v7M8.5 13.5h7M9 7V4h6v3"/>',4:'<path d="M7 20c0-3 2-3 2-6s-2-3-2-6M12 20c0-3 2-3 2-6s-2-3-2-6M17 20c0-3 2-3 2-6s-2-3-2-6"/>'};
  var M=[0,1,3,4].map(function(k){return '<button type="button" class="rs-m" data-k="'+k+'"><i><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">'+IC[k]+'</svg></i><span><b>'+esc(NT("rc"+k))+'</b><small>'+esc(NT("rd"+k))+'</small></span><em>›</em></button>';}).join("");
  var w=ov(NT("rs"),'<p class="rs-lead">'+esc(NT("rsM"))+'</p><div class="rs-mn">'+M+'</div>');
  w.querySelectorAll(".rs-m").forEach(function(b){b.onclick=function(){rsCat(Number(b.getAttribute("data-k")));};});}
function rsCat(k){var G={0:[0,1,2,3,4,5],1:[6,7],3:[8],4:[9]}[k],HD={6:"ct1",7:"ct2",8:"ct3",9:"ct4"};
  var tabs=k===0?'<div class="gn-t gn-f"><button type="button" class="on" data-g="-1">'+esc(NT("all"))+'</button>'+G.map(function(g){return '<button type="button" data-g="'+g+'">'+esc(NT("gn"+g))+'</button>';}).join("")+'</div>':"";
  var sec=G.map(function(g){var L=[];RS.forEach(function(o,i){if(o.c===g)L.push([o,i]);});L.sort(function(a,b){return a[0].m-b[0].m;});var c=L.map(function(x){return cardH(x[0],x[1],"r",(g===3||g===5)?'<button type="button" data-r="'+x[1]+'">'+esc(NT("rsA"))+'</button>':"");}).join("");return '<section class="gn-s" data-g="'+g+'">'+((k===0||G.length>1)?'<h4 class="gn-h">'+esc(NT(HD[g]||("gn"+g)))+'</h4>':"")+c+'</section>';}).join("");
  var w=ov(NT("rc"+k),'<p class="rs-note">'+esc(NT("rn"+k))+'</p>'+tabs+sec+'<button type="button" class="rs-bk">‹ '+esc(NT("rsB"))+'</button>');
  if(tabs)w.querySelector(".gn-f").onclick=function(e){var b=e.target.closest("button");if(!b)return;var gen=b.getAttribute("data-g");this.querySelectorAll("button").forEach(function(x){x.classList.toggle("on",x===b);});w.querySelectorAll(".gn-s").forEach(function(s){s.style.display=(gen==="-1"||s.getAttribute("data-g")===gen)?"":"none";});};
  w.querySelectorAll("[data-r]").forEach(function(b){b.onclick=function(){rsBook(Number(b.getAttribute("data-r")));};});
  w.querySelector(".rs-bk").onclick=function(){rsOpen();};
  setTimeout(function(){var x=$("em-x");if(x)x.onclick=function(e){if(e){e.preventDefault();e.stopPropagation();}rsOpen();};},60);}
function rsBook(i){var o=RS[i],nm=FD(o,i,"r","n");var w=ov(NT("rsA"),'<div class="em-s"><h3>'+esc(nm)+'</h3><div class="tx-r">'+lab(NT("date"),sel("f-d",days(),days()[0]))+lab(NT("time"),timeSel("f-t","18","00"))+'</div>'+lab(NT("ppl"),sel("f-p",["1","2","3","4","5","6","7","8","9","10+"],"2"))+'<p class="ex-note">※ '+esc(NT("rsAv"))+'</p>'+noteH()+'<button type="button" class="inf-b inf-ask" id="f-go">'+esc(NT("send"))+'</button></div>');
  $("f-go").onclick=function(){gsend(NT("rsH")+"\n"+NT("shop")+": "+nm+(LG!=="ja"?" ("+o.n+")":"")+"\n"+NT("date")+": "+$("f-d").value+" "+tv("f-t")+"\n"+NT("ppl")+": "+$("f-p").value+noteV());};}
function ssOpen(){var w=ov(NT("ss"),'<div class="em-s">'+VOLH()+'<p>'+esc(NT("ssN"))+'</p></div>'+SS.map(function(o,i){return [o,i];}).sort(function(a,b){return a[0].m-b[0].m;}).map(function(x){var o=x[0],i=x[1];return cardH(o,i,"s",'<button type="button" data-s="'+i+'">'+esc(NT("ssA"))+'</button>');}).join(""));
  w.querySelectorAll("[data-s]").forEach(function(b){b.onclick=function(){var i=Number(b.getAttribute("data-s"));txOpen2(FD(SS[i],i,"s","n")+(LG!=="ja"?" ("+SS[i].n+")":""));};});}
function txOpen2(dest){var X=TX[LG]||TX.en,ds=X.dests.slice();if(dest&&ds.indexOf(dest)<0)ds.unshift(dest);ds.push(X.other);
  var w=ov("🚕 "+X.t,'<div class="em-s"><p>'+esc(NT("txN"))+'</p>'+lab(X.dest,sel("tx-d",ds,dest||ds[0]))+'<input id="tx-do" class="tx-i" placeholder="'+esc(X.otherPh)+'" style="display:none">'+
  '<div class="tx-r">'+lab(X.day,sel("tx-day",days(),days()[0]))+lab(X.time,timeSel("tx-t","10","00"))+'</div><div class="tx-r">'+lab(X.ppl,sel("tx-p",["1","2","3","4","5","6","7","8","9"],"2"))+lab(X.bag,sel("tx-b",X.bags,X.bags[0]))+'</div>'+lab(X.memo,'<input id="tx-m" class="tx-i" placeholder="'+esc(X.memoPh)+'">')+'<button type="button" class="inf-b inf-ask" id="f-go">'+esc(NT("send"))+'</button></div>');
  $("tx-d").onchange=function(){$("tx-do").style.display=this.value===X.other?"block":"none";};
  $("f-go").onclick=function(){var dv=$("tx-d").value;if(dv===X.other)dv=$("tx-do").value.trim()||"-";gsend(X.msg({d:dv,day:$("tx-day").value,t:tv("tx-t"),p:$("tx-p").value,b:$("tx-b").value,m:$("tx-m").value.trim()}));};}
function msOpen(){var w=ov(NT("ms"),'<div class="em-s"><p>'+esc(NT("msN"))+'</p><div id="ms-pr"></div></div><div class="em-s"><div class="tx-r">'+lab(NT("date"),sel("f-d",days(),days()[0]))+lab(NT("time"),timeSel("f-t","20","00"))+'</div><div class="tx-r">'+lab(NT("ppl"),sel("f-p",["1","2","3","4"],"1"))+lab(NT("msC"),sel("f-c",[NT("msC1"),NT("msC2"),NT("msC3"),NT("msC4")],NT("msC1")))+'</div>'+noteH()+'<button type="button" class="inf-b inf-ask" id="f-go">'+esc(NT("send"))+'</button></div>');
  google.script.run.withSuccessHandler(function(u){var b=$("ms-pr");if(b&&u){b.innerHTML='<h3>'+esc(NT("msP"))+'</h3>';var im=new Image();im.src=u;im.alt="price";im.className="ms-img";b.appendChild(im);}}).guestMassageImg();
  $("f-go").onclick=function(){gsend(NT("msH")+"\n"+NT("date")+": "+$("f-d").value+" "+tv("f-t")+"\n"+NT("ppl")+": "+$("f-p").value+"\n"+NT("msC")+": "+$("f-c").value+noteV());};}
/* intercept the quick buttons */
$("qk").addEventListener("click",function(e){var b=e.target.closest("button");if(!b||!this.contains(b))return;var k=b.getAttribute("data-q")||b.getAttribute("data-i")||b.getAttribute("data-x");
  var f={am:clOpen,bd:dnOpen,tw:dvOpen,ex:exOpen,rs:rsOpen,ss:ssOpen,tx:function(){txOpen2();},ms:msOpen}[k];if(f){e.stopPropagation();e.preventDefault();f();}},true);

/* housekeeping */
function radios(name,opts,v){return '<div class="rd">'+opts.map(function(o){return '<label class="ck-r"><input type="radio" name="'+name+'" value="'+esc(o)+'"'+(o===v?' checked':'')+'><span>'+esc(o)+'</span></label>';}).join("")+'</div>';}
function rv(name){var x=document.querySelector('input[name="'+name+'"]:checked');return x?x.value:"";}
function clOpen(){var W=[NT("clW1"),NT("clW2"),NT("clW3"),NT("clW4")],Tm=[NT("clT1"),NT("clT2"),NT("clT3")];
  ov(NT("cl"),'<div class="em-s"><p>'+esc(NT("clN"))+'</p>'+lab(NT("clW"),radios("f-w",W,W[0]))+lab(NT("clT"),radios("f-tm",Tm,Tm[0]))+'<div id="f-at" style="display:none">'+lab(NT("time"),timeSel("f-t","11","00"))+'</div>'+noteH()+'<button type="button" class="inf-b inf-ask" id="f-go">'+esc(NT("send"))+'</button></div>');
  document.querySelectorAll('input[name="f-tm"]').forEach(function(r){r.onchange=function(){$("f-at").style.display=rv("f-tm")===Tm[2]?"block":"none";};});
  $("f-go").onclick=function(){var t=rv("f-tm");if(t===Tm[2])t+=" "+tv("f-t");gsend(NT("clH")+"\n"+NT("clW")+": "+rv("f-w")+"\n"+NT("clT")+": "+t+noteV());};}
function dnOpen(){var O=[NT("dn1"),NT("dn2")],U=[NT("dnU0")].concat(hrs().map(function(h){return h+":00";}));
  ov(NT("dn"),'<div class="em-s"><p>'+esc(NT("dnN"))+'</p>'+radios("f-d",O,O[0])+lab(NT("dnU"),sel("f-u",U,U[0]))+noteH()+'<button type="button" class="inf-b inf-ask" id="f-go">'+esc(NT("send"))+'</button></div>');
  $("f-go").onclick=function(){var u=$("f-u").value;gsend(NT("dnH")+"\n"+rv("f-d")+(u!==U[0]?"\n"+NT("dnU")+": "+u:"")+noteV());};}
function dvOpen(){var G=[["g1",["tw1","tw2","tw3"]],["g2",["tb","tp","ct","mk","sv","sl"]],["g3",["tl","ts","hp"]],["g4",["bd1","bd4","bd2","bd3"]]],items=[],h="";
  G.forEach(function(g){var its=g[1].map(function(k){return {l:NT(k),j:NJ[k]};});h+='<h4 class="st-h">'+esc(NT(g[0]))+'</h4>'+stepH(its,items.length);items=items.concat(its);});
  var w=ov(NT("dv"),'<div class="em-s"><p>'+esc(NT("dvN"))+'</p>'+h+'<label class="ck-r gb"><input type="checkbox" id="f-gb"><span>'+esc(NT("gb"))+'</span></label>'+noteH()+'<button type="button" class="inf-b inf-ask" id="f-go">'+esc(NT("send"))+'</button></div>');stepWire(w);
  $("f-go").onclick=function(){var v=stepVals(w,items);if($("f-gb").checked)v.push(NT("gbT"));if(!v.length){toast(NT("pick"));return;}gsend(NT("dvH")+"\n"+v.join("\n")+noteV());};}
/* inline message card + emergency card */
var MC=null;
function mcBuild(){if(MC)return;MC=document.createElement("section");MC.className="msg-card";MC.innerHTML='<div class="mc-hd"><span class="mc-i"></span><b></b></div><div class="mc-bd"></div><div class="mc-ft"></div>';
  var it=$("intro");it.parentNode.insertBefore(MC,it.nextSibling);MC.querySelector(".mc-bd").appendChild($("list"));MC.querySelector(".mc-ft").appendChild(document.querySelector(".bar .in"));
  var ec=document.createElement("section");ec.className="em-card";ec.appendChild($("emb"));MC.parentNode.insertBefore(ec,MC.nextSibling);
  new MutationObserver(function(){var b=MC.querySelector(".mc-bd");b.scrollTop=b.scrollHeight;}).observe($("list"),{childList:true,subtree:true});}
(function(){var st=window.scrollTo.bind(window);window.scrollTo=function(a,b){if(typeof b==="number"&&b>=document.body.scrollHeight-4){if(MC){var bd=MC.querySelector(".mc-bd");bd.scrollTop=bd.scrollHeight;}return;}return st.apply(window,arguments);};})();
DI.cl='<path d="M12 3v3M12 18v3M3 12h3M18 12h3M6.3 6.3l2 2M15.7 15.7l2 2M6.3 17.7l2-2M15.7 8.3l2-2"/><circle cx="12" cy="12" r="2.2"/>';
DI.dn='<path d="M20 14.5A8 8 0 019.5 4a8 8 0 1010.5 10.5z"/><path d="M15 4.5h3l-3 3.5h3"/>';
DI.dv='<path d="M4 8.5L12 4l8 4.5v7L12 20l-8-4.5z"/><path d="M4 8.5l8 4.5 8-4.5M12 13v7"/>';
var uiG=ui;ui=function(){uiG();trLoad();mcBuild();
  MC.querySelector(".mc-hd b").textContent=NT("msgT");MC.querySelector(".mc-i").innerHTML=dSvg("ck").replace('stroke-width="1.5"','stroke-width="1.6"');
  MC.querySelector(".mc-i").innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5.5h16v10H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/></svg>';
  var e=$("emb");if(e)e.innerHTML='<span class="ec-i">'+dSvg("em")+'</span><span class="ec-t"><b>'+esc(NT("emT"))+'</b><small>'+esc(NT("emS"))+'</small></span><span class="ec-a">›</span>';
  var qk=$("qk");[["am","cl"],["bd","dn"],["tw","dv"]].forEach(function(p){var b=qk.querySelector('[data-q="'+p[0]+'"]');if(b)b.innerHTML='<span class="qi">'+dSvg(p[1])+'</span><span class="ql">'+esc(NT(p[1]))+'</span>';});
  var rb=qk.querySelector('[data-i="rs"] .ql');if(rb)rb.textContent=NT("rs");var abs=qk.querySelectorAll(".qk-b > button.qk-ab");if(abs.length){var f=document.createElement("div");f.className="qk-b qk-feat";abs.forEach(function(b){f.appendChild(b);});qk.insertBefore(f,qk.firstChild);}
};

/* map: no Google Maps link; tap to open zoomable viewer */
function zvOpen(src){var z=$("zv");if(!z){z=document.createElement("div");z.id="zv";z.innerHTML='<div class="zv-bar"><button type="button" data-z="-">−</button><button type="button" data-z="+">+</button><button type="button" data-z="x" class="zv-x">'+esc(NT("close"))+'</button></div><div class="zv-sc"><img alt="map"></div>';document.body.appendChild(z);
  var sc=z.querySelector(".zv-sc"),im=z.querySelector("img"),S=1,d0=0,s0=1;
  function set(s,cx,cy){var r=sc.getBoundingClientRect();cx=cx==null?r.width/2:cx;cy=cy==null?r.height/2:cy;var px=(sc.scrollLeft+cx)/S,py=(sc.scrollTop+cy)/S;S=Math.max(1,Math.min(6,s));im.style.width=(S*100)+"%";sc.scrollLeft=px*S-cx;sc.scrollTop=py*S-cy;}
  z.querySelector(".zv-bar").onclick=function(e){var k=e.target.getAttribute("data-z");if(k==="x"){z.classList.remove("on");document.body.style.overflow="";}else if(k==="+")set(S*1.6);else if(k==="-")set(S/1.6);};
  sc.addEventListener("touchstart",function(e){if(e.touches.length===2){d0=Math.hypot(e.touches[0].clientX-e.touches[1].clientX,e.touches[0].clientY-e.touches[1].clientY);s0=S;}},{passive:true});
  sc.addEventListener("touchmove",function(e){if(e.touches.length===2&&d0){e.preventDefault();var d=Math.hypot(e.touches[0].clientX-e.touches[1].clientX,e.touches[0].clientY-e.touches[1].clientY),r=sc.getBoundingClientRect();set(s0*d/d0,(e.touches[0].clientX+e.touches[1].clientX)/2-r.left,(e.touches[0].clientY+e.touches[1].clientY)/2-r.top);}},{passive:false});
  sc.addEventListener("touchend",function(){d0=0;});
  var lt=0;im.addEventListener("click",function(e){var n=Date.now(),r=sc.getBoundingClientRect();if(n-lt<300)set(S>1.5?1:2.5,e.clientX-r.left,e.clientY-r.top);lt=n;});
  sc.addEventListener("wheel",function(e){if(e.ctrlKey){e.preventDefault();var r=sc.getBoundingClientRect();set(S*(e.deltaY<0?1.1:0.9),e.clientX-r.left,e.clientY-r.top);}},{passive:false});
  z._set=set;}
  z.querySelector("img").src=src;z._set(1);z.classList.add("on");document.body.style.overflow="hidden";}
var mhO2=mhOpen;mhOpen=function(){mhO2();var d=document.querySelector("#em .mh-map");if(!d)return;var a=d.querySelector("a.inf-b");if(a)a.remove();
  var hint=document.createElement("div");hint.className="mh-hint";hint.textContent={ja:"タップで拡大",en:"Tap to enlarge",zh:"点击放大","zh-TW":"點擊放大",ko:"탭하여 확대",th:"แตะเพื่อขยาย",fr:"Touchez pour agrandir",es:"Toque para ampliar",de:"Zum Vergrößern tippen",pt:"Toque para ampliar",mn:"Томруулахын тулд дарна уу"}[LG]||"Tap to enlarge";d.appendChild(hint);
  d.addEventListener("click",function(e){var im=e.target.closest("img");if(im)zvOpen(im.src);});};
/* ===== About Aso: editorial layout with atmospheric landscapes (photos can replace via AB_PH) ===== */
var HPI="https://www.meihodo.com/images/",EXI={1:"experience/kyudo.webp",2:"experience/06.webp",3:"experience/kendo.webp",4:"experience/karate.webp",5:"experience/sadou.webp",6:"experience/bonseki.webp",7:"experience/taiko.webp",8:"experience/kadou.webp",9:"experience/samurai.webp",10:"takigyo/01.webp"};
var AB_PH=[HPI+"video/hero-poster.webp","","","","","",""];
var AB_EN=["Fire & Water","Grasslands & Life","Myths & Kagura","History","Festivals & Folk Life","Heart of Kyushu"];
var AB_NUM=["一","二","三","四","五","六"],AB_ROM=["I","II","III","IV","V","VI"],AB_KJ=["火","草","神","史","祭","央"];
var AB_TH=[
{sky:["#0d1428","#424a70"],glow:"#f1d7a0",gx:600,gy:140,gr:170,far:"#5a668e",near:"#0a0e18",fog:"#d8c8a6",peak:430,seed:7},
{sky:["#1a1220","#713528"],glow:"#ff9a50",gx:430,gy:240,gr:210,far:"#80504a",near:"#120b0e",fog:"#f0a070",peak:430,seed:11},
{sky:["#4a5a40","#ecd39a"],glow:"#fff0c4",gx:600,gy:250,gr:230,far:"#93a274",near:"#1a291c",fog:"#f5e6bc",seed:3},
{sky:["#10122e","#4e4280"],glow:"#e6cf9e",gx:400,gy:130,gr:170,far:"#635a96",near:"#0b0b1a",fog:"#c6b6ea",seed:19},
{sky:["#1f1813","#82603f"],glow:"#f0cd92",gx:210,gy:160,gr:170,far:"#927458",near:"#140e0a",fog:"#e2c495",seed:23},
{sky:["#0a0505","#4a130e"],glow:"#ff6a32",gx:400,gy:320,gr:250,far:"#5e2219",near:"#070303",fog:"#ff8a4a",em:1,seed:31},
{sky:["#0e1c22","#4c747c"],glow:"#d4eeec",gx:560,gy:120,gr:140,far:"#5e848a",near:"#081215",fog:"#b6d6d6",seed:41}];
function abRnd(s){return function(){s=(s*9301+49297)%233280;return s/233280;};}
function abMix(a,b,t){function h(c){return [parseInt(c.substr(1,2),16),parseInt(c.substr(3,2),16),parseInt(c.substr(5,2),16)];}var x=h(a),y=h(b);return "rgb("+x.map(function(v,i){return Math.round(v+(y[i]-v)*t);}).join(",")+")";}
function abScape(ti,id){var T=AB_TH[ti],r=abRnd(T.seed),W=800,H=500,n=4,d,s="";
  var defs='<defs><linearGradient id="sk'+id+'" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="'+T.sky[0]+'"/><stop offset="1" stop-color="'+T.sky[1]+'"/></linearGradient><radialGradient id="gl'+id+'"><stop offset="0" stop-color="'+T.glow+'" stop-opacity=".85"/><stop offset=".45" stop-color="'+T.glow+'" stop-opacity=".25"/><stop offset="1" stop-color="'+T.glow+'" stop-opacity="0"/></radialGradient><linearGradient id="fg'+id+'" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="'+T.fog+'" stop-opacity="0"/><stop offset=".6" stop-color="'+T.fog+'" stop-opacity=".22"/><stop offset="1" stop-color="'+T.fog+'" stop-opacity="0"/></linearGradient><filter id="bl'+id+'"><feGaussianBlur stdDeviation="14"/></filter><filter id="gr'+id+'"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .07 0"/></filter></defs>';
  s+='<rect width="800" height="500" fill="url(#sk'+id+')"/><circle cx="'+T.gx+'" cy="'+T.gy+'" r="'+T.gr+'" fill="url(#gl'+id+')"/>';
  if(T.peak!=null)s+='<g filter="url(#bl'+id+')" opacity=".18"><ellipse cx="'+(T.peak+10)+'" cy="150" rx="60" ry="26" fill="'+T.fog+'"/><ellipse cx="'+(T.peak+50)+'" cy="105" rx="80" ry="22" fill="'+T.fog+'"/><ellipse cx="'+(T.peak+110)+'" cy="70" rx="90" ry="18" fill="'+T.fog+'"/></g>';
  for(var l=0;l<n;l++){var base=H*(0.54+l*0.11),amp=52-l*9,ph=r()*6.3,fr=0.0045+r()*0.0035;d="M0 "+H;
    for(var x=0;x<=W;x+=8){var y=base-amp*(0.62*Math.sin(x*fr+ph)+0.28*Math.sin(x*fr*2.6+ph*1.7)+0.1*Math.sin(x*fr*6.5+ph*2.3));if(T.peak!=null&&l===1){var g=Math.exp(-Math.pow((x-T.peak)/85,2));y-=150*g-16*Math.exp(-Math.pow((x-T.peak)/14,2));}d+=" L"+x+" "+y.toFixed(1);}
    d+=" L"+W+" "+H+" Z";s+='<path d="'+d+'" fill="'+abMix(T.far,T.near,0.12+0.7*l/(n-1))+'" stroke="'+T.glow+'" stroke-opacity="'+(0.32-l*0.06).toFixed(2)+'" stroke-width="1"/>';if(l<n-1)s+='<rect y="'+(base-30)+'" width="800" height="120" fill="url(#fg'+id+')"/>';}
  if(T.em){for(var k=0;k<46;k++){var ex=r()*800,ey=120+r()*330,er=(0.6+r()*1.8).toFixed(1);s+='<circle cx="'+ex.toFixed(0)+'" cy="'+ey.toFixed(0)+'" r="'+er+'" fill="'+(r()>.5?"#ffb35c":"#ff6a2a")+'" opacity="'+(0.35+r()*0.6).toFixed(2)+'"/>';}}
  s+='<rect width="800" height="500" filter="url(#gr'+id+')"/>';
  return '<svg class="ab-art" viewBox="0 0 800 500" preserveAspectRatio="xMidYMid slice">'+defs+s+'</svg>';}
var AB_GOGAKU=[[0,345],[40,332],[80,318],[98,296],[110,266],[120,280],[132,244],[144,262],[156,230],[168,252],[180,238],[194,264],[210,252],[232,282],[258,272],[300,252],[345,222],[385,206],[420,210],[452,222],[478,232],[496,227],[512,231],[538,242],[575,256],[606,248],[640,262],[676,269],[708,262],[744,284],[800,298],[800,345]];
function abGPath(dy,sc,flip){var p=AB_GOGAKU.map(function(q,i){var y=flip?(345+(345-q[1])*sc)+dy:(345-(345-q[1])*sc)+dy;return (i?"L":"M")+q[0]+" "+y.toFixed(1);}).join(" ");return p+" Z";}
function abDefs(id,sky,extra){return '<defs><linearGradient id="sk'+id+'" x1="0" y1="0" x2="0" y2="1">'+sky.map(function(c,i){return '<stop offset="'+(i/(sky.length-1))+'" stop-color="'+c+'"/>';}).join("")+'</linearGradient><filter id="bl'+id+'"><feGaussianBlur stdDeviation="12"/></filter><filter id="gr'+id+'"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .07 0"/></filter>'+(extra||"")+'</defs>';}
function abSvg(inner,ar){return '<svg class="ab-art" viewBox="0 0 800 500" preserveAspectRatio="'+(ar||"xMidYMid slice")+'">'+inner+'</svg>';}
function abSmoke(id,x,y,c,o){return '<g filter="url(#bl'+id+')" opacity="'+o+'"><ellipse cx="'+(x+6)+'" cy="'+(y-30)+'" rx="26" ry="16" fill="'+c+'"/><ellipse cx="'+(x+30)+'" cy="'+(y-62)+'" rx="44" ry="18" fill="'+c+'"/><ellipse cx="'+(x+80)+'" cy="'+(y-92)+'" rx="70" ry="18" fill="'+c+'"/><ellipse cx="'+(x+150)+'" cy="'+(y-112)+'" rx="90" ry="14" fill="'+c+'"/></g>';}
function abStars(r,n){var s="";for(var k=0;k<n;k++)s+='<circle cx="'+(r()*800).toFixed(0)+'" cy="'+(r()*230).toFixed(0)+'" r="'+(0.4+r()*1.1).toFixed(1)+'" fill="#fff" opacity="'+(0.25+r()*0.6).toFixed(2)+'"/>';return s;}
/* hero: night, Aso Gogaku (the reclining Buddha) */
function abHeroScene(id){var r=abRnd(5),s=abDefs(id,["#070b18","#141c36","#2d3558"],'<radialGradient id="mn'+id+'"><stop offset="0" stop-color="#f3dfb2" stop-opacity=".9"/><stop offset=".3" stop-color="#e9c98f" stop-opacity=".25"/><stop offset="1" stop-color="#e9c98f" stop-opacity="0"/></radialGradient><linearGradient id="gk'+id+'" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a4470"/><stop offset="1" stop-color="#121729"/></linearGradient><linearGradient id="mist'+id+'" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9c3d8" stop-opacity="0"/><stop offset=".5" stop-color="#c9c3d8" stop-opacity=".18"/><stop offset="1" stop-color="#c9c3d8" stop-opacity="0"/></linearGradient>');
  s+=abStars(r,70)+'<circle cx="660" cy="96" r="120" fill="url(#mn'+id+')"/><circle cx="660" cy="96" r="15" fill="#f6e6c4"/>';
  s+=abSmoke(id,500,226,"#bdb6c8",.28)+'<path d="'+abGPath(20,1.15)+'" fill="url(#gk'+id+')" stroke="#f0d6a0" stroke-opacity=".7" stroke-width="1.2"/>';
  s+='<rect y="330" width="800" height="90" fill="url(#mist'+id+')"/><path d="M0 420 C160 400 300 410 420 402 S680 392 800 404 L800 500 L0 500Z" fill="#090c16"/><path d="M0 455 C200 438 380 450 560 440 S760 436 800 442 L800 500 L0 500Z" fill="#05070d"/>';return abSvg(s,"xMidYMax meet");}
/* chapter 1: fire & water */
function abFireWater(id){var r=abRnd(13),s=abDefs(id,["#160c14","#4a1c1c","#b5532b"],'<radialGradient id="fg'+id+'"><stop offset="0" stop-color="#ffb066" stop-opacity=".95"/><stop offset=".35" stop-color="#ff7a3a" stop-opacity=".45"/><stop offset="1" stop-color="#ff7a3a" stop-opacity="0"/></radialGradient><linearGradient id="wt'+id+'" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2a3e"/><stop offset="1" stop-color="#060b14"/></linearGradient><linearGradient id="rf'+id+'" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1416" stop-opacity=".85"/><stop offset="1" stop-color="#2a1416" stop-opacity="0"/></linearGradient>');
  s+='<rect width="800" height="345" fill="url(#sk'+id+')"/><circle cx="500" cy="230" r="230" fill="url(#fg'+id+')"/>'+abSmoke(id,500,226,"#ffc28a",.35);
  s+='<path d="'+abGPath(0,1.1)+'" fill="#1a0e12" stroke="#ffb066" stroke-opacity=".55" stroke-width="1.2"/>';
  s+='<rect y="345" width="800" height="155" fill="url(#wt'+id+')"/><path d="'+abGPath(0,1.1,true)+'" fill="url(#rf'+id+')" opacity=".9"/><ellipse cx="500" cy="372" rx="160" ry="18" fill="#ff8a4a" opacity=".22" filter="url(#bl'+id+')"/>';
  for(var k=0;k<34;k++){var y=352+k*4.4+r()*3,x=r()*700,w=40+r()*220;s+='<line x1="'+x.toFixed(0)+'" y1="'+y.toFixed(1)+'" x2="'+(x+w).toFixed(0)+'" y2="'+y.toFixed(1)+'" stroke="'+(x>320&&x<620?"#ffb98a":"#9fb6cf")+'" stroke-opacity="'+(0.08+r()*0.22).toFixed(2)+'" stroke-width="'+(0.6+r()*0.8).toFixed(1)+'"/>';}
  s+='<rect width="800" height="500" filter="url(#gr'+id+')"/>';return abSvg(s);}
/* chapter 2: grassland, susuki, aka-ushi */
function abGrass(id){var r=abRnd(29),s=abDefs(id,["#9fb9c9","#d9dccb","#f1e2b8"],'<linearGradient id="h1'+id+'" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fa86a"/><stop offset="1" stop-color="#6f8a4e"/></linearGradient><linearGradient id="h2'+id+'" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7d9a52"/><stop offset="1" stop-color="#4f6b34"/></linearGradient><linearGradient id="h3'+id+'" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b49a5a"/><stop offset="1" stop-color="#6b5a2e"/></linearGradient><radialGradient id="sn'+id+'"><stop offset="0" stop-color="#fff6dc" stop-opacity=".95"/><stop offset="1" stop-color="#fff6dc" stop-opacity="0"/></radialGradient>');
  s+='<rect width="800" height="500" fill="url(#sk'+id+')"/><circle cx="170" cy="120" r="170" fill="url(#sn'+id+')"/>';
  s+='<path d="'+abGPath(-40,0.55)+'" fill="#93a3b4" opacity=".55"/>';
  s+='<path d="M0 300 C120 270 240 280 360 292 S600 262 800 280 L800 500 L0 500Z" fill="url(#h1'+id+')"/>';
  s+='<path d="M0 352 C150 322 300 342 430 330 S660 312 800 336 L800 500 L0 500Z" fill="url(#h2'+id+')"/>';
  [[520,318,1],[560,322,.9],[598,316,1.05],[250,300,.8]].forEach(function(c){var x=c[0],y=c[1],k=c[2];s+='<g transform="translate('+x+' '+y+') scale('+(k*1.6)+')" fill="#7a3522"><rect x="-11" y="-7" width="22" height="9" rx="4"/><rect x="9" y="-10" width="7" height="6" rx="2"/><rect x="-9" y="1" width="2.4" height="6"/><rect x="-3" y="1" width="2.4" height="6"/><rect x="4" y="1" width="2.4" height="6"/><rect x="8" y="1" width="2.4" height="6"/></g>';});
  s+='<path d="M0 410 C180 380 360 398 520 388 S720 376 800 392 L800 500 L0 500Z" fill="url(#h3'+id+')"/>';
  for(var k=0;k<70;k++){var x=r()*820-10,h=60+r()*110,b=500,lean=12+r()*30,tx=x+lean,ty=b-h;s+='<path d="M'+x.toFixed(0)+' '+b+' Q'+(x+lean*0.3).toFixed(0)+' '+(b-h*0.6).toFixed(0)+' '+tx.toFixed(0)+' '+ty.toFixed(0)+'" stroke="#e7cf8c" stroke-opacity="'+(0.35+r()*0.5).toFixed(2)+'" stroke-width="'+(0.8+r()*1.2).toFixed(1)+'" fill="none"/>';if(r()>.45)s+='<path d="M'+tx.toFixed(0)+' '+ty.toFixed(0)+' q'+(10+r()*10).toFixed(0)+' '+(14+r()*10).toFixed(0)+' '+(4+r()*6).toFixed(0)+' '+(34+r()*16).toFixed(0)+'" stroke="#fff1cc" stroke-opacity=".75" stroke-width="3" stroke-linecap="round" fill="none"/>';}
  s+='<rect width="800" height="500" filter="url(#gr'+id+')"/>';return abSvg(s);}
function abBg(ti,ph,id){if(ph)return '<div class="ab-ph" style="background-image:url(\''+ph+'\')"></div>';return '';if(ti===0)return abHeroScene(id);if(ti===1)return abFireWater(id);if(ti===2)return abGrass(id);return abScape(ti,id);}
abOpen=function(){var A=AB[LG]||AB.en,s=A.s||[],u=Date.now()%100000;
  var hero='<div class="ab-top">'+abBg(0,AB_PH[0],"t"+u)+'<div class="ab-vt-w"><span class="ab-vs">火と草と神の国</span><h2 class="ab-vt">阿蘇</h2></div><div class="ab-top-t"><span class="ab-rule"></span><small>ASO · KUMAMOTO</small><p>'+esc(A.t)+'</p></div></div>';
  var body=s.map(function(x,i){return '<section class="ab-sec t'+i+'"><div class="ab-hero">'+abBg(i+1,AB_PH[i+1],"s"+i+u)+'<span class="ab-kj">'+AB_KJ[i]+'</span><div class="ab-ht"><span class="ab-n">'+AB_NUM[i]+'<em>CHAPTER '+AB_ROM[i]+'</em></span><h3>'+esc(x[0])+'</h3><small>'+esc(AB_EN[i]||"")+'</small></div></div><div class="ab-body"><span class="ab-orn"></span><p>'+esc(x[1])+'</p></div></section>';}).join("");
  var w=ov(A.t,hero+body+'<div class="ab-end"><span class="ab-rule"></span><div>鳴鳳堂</div><small>MEIHODO · ASO</small></div>');w.classList.add("ab-mode");
  var x=$("em-x");if(x){var o=x.onclick;x.onclick=function(){w.classList.remove("ab-mode");o&&o();};}};

/* HP style alignment */
(function(){try{var l=document.createElement("link");l.rel="stylesheet";l.href="https://fonts.googleapis.com/css2?family=Noto+Serif+JP:wght@300;400;500;600&display=swap";document.head.appendChild(l);}catch(e){}
var _u=ui;ui=function(){_u.apply(this,arguments);try{if(LG==="ja"){var f=document.querySelector(".ft-s");if(f)f.textContent="文化施設 ・ 熊本県阿蘇市";}}catch(e){}};})();

/* HP photos in facility guide */
(function(){var P=[["鳴鳳堂とは","top/top.webp"],["大太鼓","top/odaiko.webp"],["弓道場","experience/09.webp"],["武道場","top/budojo.webp"],["青蓮舎","top/seirensya.webp"],["鼓楼","top/koro.webp"],["お滝場","top/taki.webp"],["洞窟","top/dokutu.webp"],["柔術堂","top/jujutsudo.webp"],["大講堂","top/daikodo.webp"],["料亭","top/ryotei.webp"]];
var _m=mhOpen;mhOpen=function(){_m.apply(this,arguments);try{var J=(MH.ja||MH[LG])[1],ss=[].slice.call($("em").querySelectorAll(".em-s:not(.mh-map)"));ss.forEach(function(el,i){var t=J[i]&&J[i][0];if(!t||el.querySelector(".mh-ph"))return;for(var k=0;k<P.length;k++){if(t.indexOf(P[k][0])>=0){var d=document.createElement("div");d.className="mh-ph";d.style.backgroundImage="url('"+HPI+P[k][1]+"')";el.insertBefore(d,el.firstChild);break;}}});}catch(e){}};})();

/* Back navigation: browser/phone back closes overlays; clear back button */
(function(){var PRM=null;try{google.script.url.getLocation(function(l){PRM=l&&l.parameter||null;});}catch(e){}
var BK={ja:"‹ 戻る",en:"‹ Back",zh:"‹ 返回","zh-TW":"‹ 返回",ko:"‹ 뒤로",th:"‹ กลับ",fr:"‹ Retour",es:"‹ Volver",de:"‹ Zurück",pt:"‹ Voltar",mn:"‹ Буцах"};var pushed=false,lock=false;
function em(){return document.getElementById("em");}
function closeEm(){var w=em();if(!w)return;w.classList.remove("on");w.classList.remove("ab-mode");}
function push(){if(pushed)return;if(!PRM&&window.google&&google.script&&google.script.history&&(push.n=(push.n||0)+1)<15){setTimeout(push,200);return;}push.n=0;if(!PRM)return;pushed=true;try{if(window.google&&google.script&&google.script.history){google.script.history.push({ov:1},PRM||{},"");}else{history.pushState({ov:1},"");}}catch(e){try{history.pushState({ov:1},"");}catch(e2){}}}
function onBack(){if(lock)return;pushed=false;var w=em();if(w&&w.classList.contains("on"))closeEm();}
try{if(window.google&&google.script&&google.script.history)google.script.history.setChangeHandler(function(){onBack();});}catch(e){}
window.addEventListener("popstate",onBack);
function fix(){var w=em();if(!w)return;var x=document.getElementById("em-x");if(x&&!x.getAttribute("data-bk")){x.setAttribute("data-bk","1");x.textContent=BK[LG]||BK.en;x.addEventListener("click",function(){if(pushed){pushed=false;lock=true;try{history.back();}catch(e){}setTimeout(function(){lock=false;},400);}},true);}
  if(w.classList.contains("on"))push();}
var mo=new MutationObserver(function(){fix();});
function start(){var w=em();if(w){mo.observe(w,{attributes:true,attributeFilter:["class"],childList:true,subtree:false});fix();}else setTimeout(start,300);}
var _ov=ov;ov=function(){var r=_ov.apply(this,arguments);start();fix();return r;};
document.addEventListener("click",function(){setTimeout(function(){start();fix();},50);},true);
start();})();

/* Emergency broadcast from staff */
(function(){var AL={ja:["緊急のお知らせ","確認しました","スタッフに連絡する","鳴鳳堂より","119番(火災・救急)"],en:["Emergency notice","I understand","Contact staff","From Meihodo","Call 119 (fire / ambulance)"],zh:["紧急通知","我已确认","联系工作人员","来自鸣凤堂","拨打119(火灾・急救)"],"zh-TW":["緊急通知","我已確認","聯絡工作人員","來自鳴鳳堂","撥打119(火災・急救)"],ko:["긴급 안내","확인했습니다","직원에게 연락","메이호도에서","119 (화재・구급)"],th:["ประกาศฉุกเฉิน","รับทราบแล้ว","ติดต่อพนักงาน","จากเมโฮโด","โทร 119 (ไฟไหม้ / รถพยาบาล)"],fr:["Avis d'urgence","J'ai compris","Contacter le personnel","De la part de Meihodo","Appeler le 119 (incendie / ambulance)"],es:["Aviso de emergencia","Entendido","Contactar al personal","De parte de Meihodo","Llamar al 119 (incendio / ambulancia)"],de:["Notfallhinweis","Verstanden","Personal kontaktieren","Von Meihodo","119 anrufen (Feuer / Rettungsdienst)"],pt:["Aviso de emergência","Entendi","Contatar a equipe","Da Meihodo","Ligar 119 (incêndio / ambulância)"],mn:["Яаралтай мэдэгдэл","Ойлголоо","Ажилтантай холбогдох","Мэйхоодогоос","119 руу залгах (гал / түргэн тусламж)"]};
var cur=null;function L(){return AL[LG]||AL.en;}
function txt(a){if(LG==="ja")return [a.title,a.text];var k={en:"en",zh:"zh-CN","zh-TW":"zh-TW",ko:"ko",th:"th",fr:"fr",es:"es",de:"de",pt:"pt",mn:"mn"}[LG]||"en",t=a.tr&&a.tr[k]||{};return [t.t||a.title,t.x||a.text];}
function bar(a){var b=document.getElementById("gal-bar");if(!a){if(b)b.remove();return;}var x=txt(a);if(!b){b=document.createElement("div");b.id="gal-bar";document.body.insertBefore(b,document.body.firstChild);b.onclick=function(){if(cur)modal(cur,true);};}
  b.innerHTML='<span class="gb-i">⚠</span><span class="gb-t"><b>'+esc(x[0])+'</b><small>'+esc(x[1])+'</small></span><span class="gb-a">›</span>';}
function modal(a,force){var key="galack_"+a.id;try{if(!force&&localStorage.getItem(key))return;}catch(e){}
  var x=txt(a),l=L(),m=document.getElementById("gal-md");if(m)m.remove();m=document.createElement("div");m.id="gal-md";
  m.innerHTML='<div class="gm-in"><div class="gm-ic">⚠</div><div class="gm-k">'+esc(l[0])+'</div><h2>'+esc(x[0])+'</h2><p>'+esc(x[1]).replace(/\n/g,"<br>")+'</p>'+(LG!=="ja"?'<p class="gm-ja">'+esc(a.title)+'<br>'+esc(a.text).replace(/\n/g,"<br>")+'</p>':'')+'<div class="gm-by">'+esc(l[3])+'</div><button type="button" class="gm-ok">'+esc(l[1])+'</button><button type="button" class="gm-msg">'+esc(l[2])+'</button><a class="gm-119" href="tel:119">'+esc(l[4])+'</a></div>';
  document.body.appendChild(m);try{navigator.vibrate&&navigator.vibrate([400,200,400]);}catch(e){}
  m.querySelector(".gm-ok").onclick=function(){try{localStorage.setItem(key,"1");}catch(e){}m.remove();};
  m.querySelector(".gm-msg").onclick=function(){try{localStorage.setItem(key,"1");}catch(e){}m.remove();var c=document.querySelector(".msg-card")||document.getElementById("intro");if(c)c.scrollIntoView({behavior:"smooth",block:"start"});var i=document.querySelector(".msg-card input, .msg-card textarea");if(i)setTimeout(function(){i.focus();},400);};}
function chk(){try{google.script.run.withSuccessHandler(function(r){var a=r&&r.a||null;var ch=(a&&a.id)!==(cur&&cur.id);cur=a;bar(a);if(a&&ch)modal(a,false);if(!a){var m=document.getElementById("gal-md");if(m)m.remove();}}).withFailureHandler(function(){}).guestAlert({b:B,k:K});}catch(e){}}
setTimeout(chk,1500);setInterval(chk,45000);document.addEventListener("visibilitychange",function(){if(!document.hidden)chk();});
var _u=ui;ui=function(){_u.apply(this,arguments);if(cur)bar(cur);};})();

/* Own photos from Drive (kyudo etc.) */
(function(){var OWN={};function ownPh(n,cb){cb("https://www.meihodo.com/images/guest/"+n+".webp");}

var _m=mhOpen;mhOpen=function(){_m.apply(this,arguments);try{var J=(MH.ja||MH[LG])[1],ss=$("em").querySelectorAll(".em-s:not(.mh-map)");[].forEach.call(ss,function(el,i){var t=J[i]&&J[i][0];if(t&&t.indexOf("弓道場")>=0){var d=el.querySelector(".mh-ph");if(d)ownPh("kyudo",function(u){d.style.backgroundImage="url('"+u+"')";});}});}catch(e){}};
var _e=exOpen;exOpen=function(){_e.apply(this,arguments);try{var x=document.querySelector('.ck-ph input[value="1"]'),b=x&&x.parentNode.querySelector("i");if(b)ownPh("kyudo",function(u){b.style.backgroundImage="url('"+u+"')";});}catch(e){}};})();

/* Villa in-room equipment guide */
(function(){var VB={b07:1,b08:1,b09:1,b10:1};if(!VB[B])return;
var D=[
["vl1","給湯・おふろ","Hot water & bath","NORITZ（ノーリツ）給湯器リモコン","NORITZ water-heater remote",
 [["「運転 入/切」を押すと、お湯が使えるようになります（ランプが点灯します）。","Press “運転 入/切” (Power) to turn on the hot water. The lamp lights up."],
  ["画面の数字はお湯の温度です。60℃は高温です。温度などの細かい設定は、下の「OPEN」のカバーを開けて行います。","The number on the screen is the water temperature (60°C is very hot). For detailed settings, open the “OPEN” cover below the buttons."],
  ["「ふろ自動」を押すと、浴槽に自動でお湯をはります。","Press “ふろ自動” (Auto bath) to fill the tub automatically."],
  ["「追いだき」は浴槽のお湯を温め直します。「呼出」はもう一方のリモコンを呼び出します。","“追いだき” reheats the water already in the tub. “呼出” (Call) rings the other remote."]],
 ["やけど防止のため、ご入浴・シャワーの前に必ずお湯の温度をお確かめください。","To avoid burns, always check the water temperature before bathing or showering."],""],
["vl2","キッチンの水栓","Kitchen faucet","LIXIL（INAX）キッチン水栓","LIXIL (INAX) kitchen faucet",
 [["蛇口の先端のセンサー（「出/止」の表示）に手をかざすと、水が出る／止まるが切り替わります。","Hold your hand over the sensor at the tip of the faucet (marked “出/止”) to start or stop the water."],
  ["お湯と水の切り替え、水量の調整はレバーで行います。","Use the lever to switch between hot and cold and to adjust the flow."]],
 ["お湯を使うときは、温度にご注意ください。","Please take care with the temperature when using hot water."],""],
["vl3","リビングのエアコン","Living-room air conditioner","三菱電機 エアコンリモコン","Mitsubishi Electric air-conditioner remote",
 [["右下の丸い「運転/停止」ボタンを1回押すと運転、もう1回押すと停止します。運転中はランプが緑色に点灯します。","Press the round “運転/停止” (Run/Stop) button once to start and again to stop. The lamp glows green while running."],
  ["温度・運転モード・風量などは、画面の下に並ぶ4つのボタンで操作します。ボタンの役割は画面に表示されます。","Temperature, mode and fan speed are set with the four buttons under the screen. Their functions are shown on the screen."],
  ["「メニュー」で設定画面、「決定」で確定、「戻る」で前の画面に戻ります。","“メニュー” opens the menu, “決定” confirms and “戻る” goes back."]],
 ["",""],""],
["vl4","ウォーターサーバー","Water dispenser","Coway / WaterOne","Coway / WaterOne",
 [["「常温水」または「冷水」を押して選びます。お湯は「温水」を3秒以上長押ししてロックを解除します（押した瞬間に音が鳴りますが、そのまま押し続けてください）。","Choose “常温水” (room temperature) or “冷水” (cold). For hot water, hold “温水” for 3 seconds or more to unlock it (it beeps at first; keep holding)."],
  ["「抽出量」を押すたびに、約120ml → 約250ml → 連続、と切り替わります。","Each press of “抽出量” changes the amount: about 120 ml → about 250 ml → continuous."],
  ["コップを注ぎ口の下に置き、中央の水滴マークのボタンを押すと水が出ます。もう一度押すと途中で止まります。","Place a cup under the spout and press the water-drop button in the centre. Press it again to stop."],
  ["お湯は注いだ後、約7秒で自動的にロックがかかります。","Hot water locks again automatically about 7 seconds after use."]],
 ["お湯は熱いので、やけどにご注意ください。","Hot water is very hot. Please be careful."],"https://waterone.jp/clear/official/wp-content/uploads/2023/02/touchpanel.pdf"],
["vl5","キッチンのIHコンロ","Induction cooktop","IHクッキングヒーター（タッチ操作）","Induction cooktop (touch controls)",
 [["電源マークに触れて電源を入れます。","Touch the power symbol to switch on."],
  ["点のマークで使うコンロを選び、「∧」「∨」で火力を調整します。時計マークでタイマーを設定できます。","Select the cooking zone with the dotted symbol and adjust the heat with “∧” / “∨”. The clock symbol sets a timer."],
  ["使い終わったら、電源マークに触れて電源を切ってください。","When finished, touch the power symbol to switch off."]],
 ["パネルは乾いた指で操作してください。使用後しばらくはトッププレートが熱くなっています。","Operate the panel with dry fingers. The glass top stays hot for a while after use."],""],
["vl6","食器洗い乾燥機","Dishwasher","ビルトイン食器洗い乾燥機","Built-in dishwasher",
 [["食器を入れ、食器洗い乾燥機専用の洗剤を入れます。","Load the dishes and add dishwasher detergent."],
  ["右上の「電源 切/入」を押して電源を入れます。","Press “電源 切/入” (Power) at the top right."],
  ["「コース」を押すたびに、低温・少量・標準・強力・予約・乾燥と切り替わります。ふだんは「標準」で十分です。","Each press of “コース” (Course) switches: Low-temp, Small load, Standard, Power, Reserve, Dry. “標準” (Standard) is fine for everyday use."],
  ["「一時停止/スタート」を押して扉を閉めると洗浄が始まります。途中で止めたいときも「一時停止/スタート」を押してください。","Press “一時停止/スタート” (Pause/Start) and close the door to begin. Press it again to pause."]],
 ["手洗い用の台所洗剤は泡があふれるため、絶対に使わないでください。","Never use ordinary hand-washing dish soap. It will foam over."],""],
["vl7","お部屋のドアの鍵","Room door lock","電子ドアロック","Electronic door lock",
 [["ドアを閉めてから、鍵の黒い丸いボタンを1回押すと施錠されます。","After closing the door, press the black round button on the lock once to lock it."],
  ["ボタン中央のオレンジ色の点は位置の目印です。施錠の状態を示すランプではありません。","The orange dot in the centre only marks the button position. It is not a lock-status light."]],
 ["お出かけの際は、必ず施錠をご確認ください。","Please make sure the door is locked whenever you go out."],""]
];
var IJ={vlT:"お部屋の設備の使い方",vlL:"ヴィラの設備の使い方をご案内します。わからないことがあれば、スタッフへのメッセージからお気軽にどうぞ。",vlM:"メーカーの説明書",vlC:"ご注意",vlAsk:"スタッフに聞く"},IE={vlT:"How to use your villa",vlL:"How to use the equipment in your villa. If anything is unclear, just send our staff a message.",vlM:"Manufacturer’s guide",vlC:"Please note",vlAsk:"Ask our staff"};
D.forEach(function(d,i){IJ["vt"+i]=d[1];IE["vt"+i]=d[2];IJ["vm"+i]=d[3];IE["vm"+i]=d[4];d[5].forEach(function(s,j){IJ["vs"+i+"_"+j]=s[0];IE["vs"+i+"_"+j]=s[1];});if(d[6][0]){IJ["vc"+i]=d[6][0];IE["vc"+i]=d[6][1];}});
for(var k in IJ){NJ[k]=IJ[k];NE[k]=IE[k];}
var PH={};function ph(n,cb){cb("https://www.meihodo.com/images/guest/"+n+".webp");}
function vlOpen(){var h='<p class="vl-lead">'+esc(NT("vlL"))+'</p>'+D.map(function(d,i){
  return '<div class="vl-c"><div class="vl-ph" data-p="'+d[0]+'"></div><div class="vl-b"><h4><span>'+String(i+1).replace(/^(\d)$/,"0$1")+'</span>'+esc(NT("vt"+i))+'</h4><div class="vl-m">'+esc(NT("vm"+i))+'</div><ol>'+d[5].map(function(s,j){return '<li>'+esc(NT("vs"+i+"_"+j))+'</li>';}).join("")+'</ol>'+(d[6][0]?'<div class="vl-n"><b>'+esc(NT("vlC"))+'</b>'+esc(NT("vc"+i))+'</div>':'')+(d[7]?'<a class="vl-a" href="'+d[7]+'" target="_blank" rel="noopener">'+esc(NT("vlM"))+' ›</a>':'')+'</div></div>';}).join("");
  var w=ov(NT("vlT"),h);w.querySelectorAll(".vl-ph").forEach(function(el){ph(el.getAttribute("data-p"),function(u){el.style.backgroundImage="url('"+u+"')";});});}
var _u=ui;ui=function(){_u.apply(this,arguments);try{var f=document.querySelector(".qk-feat");if(!f||f.querySelector('[data-i="vl"]'))return;var s=f.querySelector("button.qk-ab");if(!s)return;var b=s.cloneNode(true);b.setAttribute("data-i","vl");b.removeAttribute("data-x");var l=b.querySelector(".ql");if(l)l.textContent=NT("vlT");b.addEventListener("click",function(e){e.stopPropagation();e.preventDefault();vlOpen();},true);f.appendChild(b);ph("vl3",function(){});}catch(e){}};
try{ui();}catch(e){}
})();

/* Smooth start: tell meihodo.com/guest the page is drawn */
(function(){function rd(){try{window.top.postMessage("mh-guest-ready","*");}catch(e){}}if(document.readyState==="complete")rd();else window.addEventListener("load",rd);setTimeout(rd,50);})();

/* Fast send: show the guest's message at once, send in the background */
(function(){try{var PEND=[];
var _got=got;got=function(r,sc){try{if(r&&r.msgs&&PEND.length){var have=r.msgs;PEND=PEND.filter(function(p){return !have.some(function(m){return m.d==="g"&&(String(m.t).trim()===p.t||String(m.o||"").trim()===p.t)&&Math.abs((+m.at||0)-p.at)<180000;});});if(PEND.length)r.msgs=have.concat(PEND);}}catch(e){}return _got.apply(this,arguments);};
send=function(){var v=$("tx").value.trim();if(!v)return;var p={d:"g",t:v,at:Date.now()};PEND.push(p);$("tx").value="";try{fit();}catch(e){}MS=MS.concat([p]);try{draw();}catch(e){}setTimeout(function(){window.scrollTo(0,document.body.scrollHeight);},30);toast(T("sent"));
  var undo=function(){PEND=PEND.filter(function(x){return x!==p;});MS=MS.filter(function(x){return x!==p;});try{draw();}catch(e){}if(!$("tx").value){$("tx").value=v;try{fit();}catch(e){}}};
  google.script.run.withSuccessHandler(function(r){if(r&&r.err){undo();got(r);return;}got(r,false);}).withFailureHandler(function(){undo();toast(T("fail"));}).guestSend({b:B,k:K,text:v,lang:LG});};
$("send").onclick=send;$("send").disabled=false;busy=false;}catch(e){}})();

/* Read receipts: tell the server the guest has seen staff replies; show "Read" under the guest's own messages */
(function(){try{var RDL={ja:"既読",en:"Read",zh:"已读","zh-TW":"已讀",ko:"읽음",th:"อ่านแล้ว",fr:"Lu",es:"Leído",de:"Gelesen",pt:"Lida",mn:"Уншсан"};
poll=function(sc){google.script.run.withSuccessHandler(function(r){got(r,sc);}).withFailureHandler(function(){}).guestPoll({b:B,k:K,seen:!document.hidden,l:LG});};
var _d=draw;draw=function(){_d.apply(this,arguments);try{var els=$("list").querySelectorAll(".m");if(els.length!==MS.length)return;for(var i=0;i<MS.length;i++){var m=MS[i];if(m.o&&!els[i].querySelector(".og")){var og=document.createElement("span");og.className="og";og.textContent=m.o;var tt=els[i].querySelector(".t");els[i].insertBefore(og,tt);}if(m.d==="g"&&m.rd){var t=els[i].querySelector(".t");if(t&&!t.querySelector(".rd")){var s=document.createElement("span");s.className="rd";s.textContent=" · "+(RDL[LG]||RDL.en);t.appendChild(s);}}}}catch(e){}};
try{draw();}catch(e){}}catch(e){}})();

/* Re-read the conversation in the newly chosen language */
(function(){try{$("langs").addEventListener("click",function(e){if(e.target.closest("button"))setTimeout(function(){poll(false);},0);});}catch(e){}})();

/* Faster read receipts and replies: check every 6 seconds while the page is open */
setInterval(function(){try{if(!document.hidden)poll(false);}catch(e){}},6000);

/* Keyboard: keep the box the guest is typing in visible above the phone keyboard */
(function(){function keep(){var a=document.activeElement;if(!a||!/^(TEXTAREA|INPUT|SELECT)$/.test(a.tagName))return;try{a.scrollIntoView({block:"center",behavior:"smooth"});}catch(e){a.scrollIntoView(false);}}
document.addEventListener("focusin",function(e){if(/^(TEXTAREA|INPUT)$/.test(e.target.tagName)){setTimeout(keep,350);setTimeout(keep,800);}});
window.addEventListener("resize",function(){setTimeout(keep,60);});})();

/* Thai / French / Spanish / German: build the remaining guide texts from the Japanese originals (translated once, then kept) */
/* 阿蘇について・鳴鳳堂について: 手訳(th/fr/es/de/pt/mn) */
(function(){var T={
fr:{ab:{b:"À propos d'Aso",t:"À propos d'Aso",s:[
["Caractéristiques et attraits","La caldeira d'Aso mesure environ 18 km d'est en ouest et 25 km du nord au sud, pour une superficie d'environ 380 km² : c'est l'une des plus grandes caldeiras du monde. Elle s'est formée lors d'éruptions gigantesques survenues à plusieurs reprises il y a entre 270 000 et 90 000 ans environ. En son centre se dressent les cinq sommets d'Aso (Aso Gogaku), dont le Nakadake, qui fume encore aujourd'hui. Environ 50 000 personnes vivent à l'intérieur de la caldeira : un lieu rare où l'homme et le volcan cohabitent. Aso a été reconnu Géoparc mondial UNESCO en 2014."],
["Prairies et vie rurale","Aso abrite l'une des plus vastes prairies du Japon. Entretenues par la main de l'homme depuis près de mille ans grâce au brûlage dirigé, au fauchage et au pâturage, ces prairies et l'agriculture qui en dépend ont été reconnues en 2013 comme Système ingénieux du patrimoine agricole mondial (SIPAM). Les bœufs rouges (akaushi) au pâturage, les eaux de source et les paysages de prairie qui changent au fil des saisons font le charme propre d'Aso."],
["Mythologie","Takeiwatatsu-no-Mikoto, divinité fondatrice d'Aso, serait le petit-fils de l'empereur Jinmu. Selon la légende, la caldeira était autrefois un grand lac ; d'un coup de pied, il ouvrit une brèche dans la chaîne extérieure pour vider les eaux et transformer le fond en rizières et en champs. Le sanctuaire d'Aso, qui lui est consacré, est le sanctuaire principal des quelque 500 sanctuaires Aso du Japon. Il est aussi lié au culte du volcan, qui vénère le cratère lui-même comme une divinité."],
["Histoire","On trouve à Aso des traces d'habitat humain remontant à l'époque Yayoi. Au VIIe siècle, la chronique chinoise Livre des Sui mentionnait déjà les éruptions du mont Aso, connu depuis longtemps sur le continent. Le clan Aso, qui transmet de génération en génération la charge de grand prêtre du sanctuaire, fut aussi au Moyen Âge l'une des grandes familles guerrières de Kyūshū ; ses descendants en sont toujours les prêtres. La grande porte du sanctuaire, effondrée lors du séisme de Kumamoto en 2016, a été reconstruite en décembre 2023."],
["Vie et fêtes populaires","Les habitants d'Aso ont su répartir leurs terres de cendres volcaniques entre prairies, rizières et champs, et ont fidèlement transmis leurs rites agricoles. L'Onda Matsuri (fête des rizières) du sanctuaire d'Aso ou le rite du Hifuri, où des cercles de feu semblent se superposer dans la nuit, sont aujourd'hui encore perpétués par les habitants."],
["Au cœur de Kyūshū","Aso se situe presque au centre de Kyūshū. La pluie tombée sur la chaîne extérieure et l'eau des sources forment des rivières comme la Shirakawa, qui irriguent toute l'île : on surnomme Aso « la jarre d'eau de Kyūshū ». À l'époque d'Edo, la route du Bungo (Bungo Kaidō), reliant Kumamoto à Ōita, passait par ici ; les seigneurs de Kumamoto l'empruntaient pour se rendre à Edo. Aso reste aujourd'hui un carrefour routier entre Kumamoto, Ōita et Miyazaki."]]},
mh:["Le Meihodo et ses bâtiments",[
["Qu'est-ce que le Meihodo ?","Le Meihodo a été construit sur le modèle de la vie d'un samouraï de rang moyen au milieu de l'époque d'Edo. En cette période de paix, les samouraïs attachaient une grande importance à se perfectionner par l'étude et les arts martiaux. Inspiré d'écoles de fief (écoles de samouraïs) comme le Jishūkan de Kumamoto ou le Nisshinkan d'Aizu, le Meihodo a été conçu pour former l'esprit et le corps par les lettres (bun) et les arts martiaux (bu). Sa construction a commencé il y a environ 40 ans, et chaque bâtiment a été aménagé au fil des années."],
["Le grand tambour","L'un des plus grands tambours nagadō-daiko du Japon : environ 2,09 m de diamètre de peau (6 shaku 9 sun) pour un poids d'environ 4 tonnes. Il a été fabriqué par Asano Taiko (préfecture d'Ishikawa), maison fondée en 1609, pour son 400e anniversaire."],
["Salle de kyūdō","Un dōjō officiel pour quatre archers, avec 28 m entre la position de tir et la cible. On y ressent l'esprit du kyūdō « seisha hitchū » : un tir exécuté avec un cœur et des gestes justes atteint naturellement la cible."],
["Salle d'arts martiaux (budōjō)","Couverte de tatamis, elle accueille tous les arts martiaux : iaidō, kendō, karaté, jujutsu, judo… Des armures de l'époque d'Edo à l'ère Meiji sont exposées sur la scène."],
["Seirensha (restaurant Meihodo)","Le bâtiment qui symbolise les lettres (bun). On y pratique la cérémonie du thé, l'ikebana, le bonseki ou le shigin (poésie chantée) ; le soir, il devient un restaurant de cuisine japonaise, sur réservation uniquement. Son jardin est composé de trois cercles : un grand, un moyen et un petit."],
["Korō (tour du tambour)","Le bâtiment qui offre la plus belle vue du Meihodo. Sous son plafond à caissons, on embrasse du regard la nature et la campagne d'Aso. Autrefois, on y plaçait le tambour qui annonçait les heures."],
["Jardin sec (karesansui)","Un jardin zen qui représente montagnes et eaux avec du sable et des pierres, sans eau. Du niveau supérieur, les « lettres », on traverse le karesansui du niveau intermédiaire pour rejoindre le niveau inférieur, le « zen » : il figure un cheminement intérieur."],
["La cascade (Otakiba)","Une cascade qui tire parti du relief des coulées de lave d'Aso. Une eau de source naturelle à environ 15 °C s'écoule en trois filets — la cascade du père, de la mère et de l'enfant — où l'on peut pratiquer le takigyō (méditation sous la cascade)."],
["Grotte et salle de musique","Un espace dédié à la méditation et à l'introspection. Sur les parois est peinte Vajrabhairava, divinité du bouddhisme ésotérique népalais ; on y ressent le silence au milieu des sons qui résonnent sur la roche."],
["Jujutsu-dō","Le second dōjō, reconnaissable à son plafond à caissons surélevé et à sa fresque de dragon. Outre le jujutsu et le karaté, il accueille l'étude du bonseki et du zen ainsi que des conférences. Le jardin de mousse et les cerisiers de la cour avant méritent aussi le coup d'œil."]]]},
es:{ab:{b:"Sobre Aso",t:"Sobre Aso",s:[
["Características y atractivos","La caldera de Aso mide unos 18 km de este a oeste y 25 km de norte a sur, con una superficie de unos 380 km², y es una de las mayores calderas del mundo. Se formó por enormes erupciones repetidas hace entre unos 270 000 y 90 000 años. En el centro se alzan los cinco picos de Aso (Aso Gogaku), entre ellos el Nakadake, que todavía hoy emite humo. Dentro de la caldera viven unas 50 000 personas: un lugar poco común donde el volcán y el ser humano conviven. En 2014 fue reconocida como Geoparque Mundial de la UNESCO."],
["Praderas y vida rural","Aso alberga una de las mayores praderas de Japón. Mantenidas por el ser humano durante casi mil años mediante quemas controladas, siega y pastoreo, estas praderas y su agricultura fueron reconocidas en 2013 como Sistema Importante del Patrimonio Agrícola Mundial (SIPAM). El ganado rojo (akaushi) en los pastos, los manantiales y los paisajes de pradera que cambian con cada estación forman parte del encanto propio de Aso."],
["Mitología","Takeiwatatsu-no-Mikoto, dios fundador de Aso, sería nieto del emperador Jinmu. Cuenta la leyenda que la caldera era antiguamente un gran lago, y que él abrió de una patada el anillo exterior de montañas para desaguarlo y convertirlo en campos de cultivo. El santuario de Aso, dedicado a él, es el santuario principal de los cerca de 500 santuarios Aso de todo Japón, y está ligado al culto volcánico que venera el propio cráter como una divinidad."],
["Historia","En Aso se han hallado restos de asentamientos humanos del periodo Yayoi. La crónica china del siglo VII Libro de Sui ya menciona las erupciones del monte Aso, conocido desde antiguo en el continente. El clan Aso, que ha ocupado por herencia el cargo de sumo sacerdote del santuario, fue también en la Edad Media una de las familias guerreras más poderosas de Kyushu, y sus descendientes siguen siendo hoy sus sacerdotes. La gran puerta del santuario, derrumbada en el terremoto de Kumamoto de 2016, fue reconstruida en diciembre de 2023."],
["Vida y fiestas populares","Los habitantes de Aso han sabido aprovechar la tierra de ceniza volcánica como praderas, arrozales y campos, y han conservado con esmero sus ritos agrícolas. El Onda Matsuri (fiesta de los arrozales) del santuario de Aso y el rito del Hifuri, en el que numerosos círculos de fuego parecen superponerse en la noche, siguen celebrándose hoy gracias a la gente de la zona."],
["En el corazón de Kyushu","Aso se encuentra casi en el centro de Kyushu. La lluvia que cae sobre el anillo exterior y el agua de los manantiales forman ríos como el Shirakawa, que riegan toda la isla; por eso se la llama «la tinaja de agua de Kyushu». En el periodo Edo pasaba por aquí el camino de Bungo (Bungo Kaidō), que unía Kumamoto y Ōita y que usaban los señores de Kumamoto en sus viajes a Edo. Hoy sigue siendo un nudo de carreteras entre Kumamoto, Ōita y Miyazaki."]]},
mh:["Meihodo y sus instalaciones",[
["¿Qué es Meihodo?","Meihodo se construyó tomando como modelo la vida de un samurái de rango medio a mediados del periodo Edo. En aquella época de paz, los samuráis daban gran importancia a perfeccionarse mediante el estudio y las artes marciales. Inspirado en escuelas de feudo (escuelas para samuráis) como el Jishūkan de Kumamoto o el Nisshinkan de Aizu, Meihodo está pensado como un lugar para formar cuerpo y mente a través de las letras (bun) y las artes marciales (bu). La construcción empezó hace unos 40 años y cada edificio se ha ido completando a lo largo del tiempo."],
["El gran tambor","Uno de los mayores tambores nagadō-daiko de Japón: unos 2,09 m de diámetro de parche (6 shaku 9 sun) y unas 4 toneladas de peso. Lo fabricó Asano Taiko, de la prefectura de Ishikawa (fundada en 1609), para conmemorar su 400.º aniversario."],
["Sala de kyudo","Un dojo oficial para cuatro arqueros, con 28 m desde la posición de tiro hasta el blanco. Aquí se vive el espíritu del kyudo «seisha hitchū»: si se tira con el corazón y los gestos correctos, la flecha alcanza el blanco por sí sola."],
["Sala de artes marciales (budōjō)","Con suelo de tatami, sirve para todas las artes marciales: iaido, kendo, karate, jiu-jitsu, judo… En el escenario se exponen armaduras de los periodos Edo a Meiji."],
["Seirensha (restaurante Meihodo)","El edificio que simboliza las letras (bun). Aquí se practican la ceremonia del té, el ikebana, el bonseki y el shigin (recitado de poesía); por la noche funciona como restaurante de cocina japonesa, solo con reserva. Su jardín, formado por tres círculos —grande, mediano y pequeño—, es su rasgo característico."],
["Korō (torre del tambor)","El edificio con mejores vistas de Meihodo. Bajo su techo artesonado se contemplan la naturaleza y los campos de Aso. Antiguamente albergaba el tambor que anunciaba las horas."],
["Jardín seco (karesansui)","Un jardín zen que representa montañas y agua con arena y piedras, sin usar agua. Desde el nivel superior, las «letras», se cruza el karesansui del nivel medio hasta el nivel inferior, el «zen»: representa un viaje interior."],
["La cascada (Otakiba)","Una cascada que aprovecha el relieve de las coladas de lava de Aso. Agua de manantial natural, a unos 15 °C, cae en tres chorros —la cascada del padre, de la madre y del hijo—, donde se puede practicar el takigyō (meditación bajo la cascada)."],
["Cueva y sala de música","Un espacio para la meditación y la introspección. En sus paredes está pintado Vajrabhairava, deidad del budismo esotérico nepalí; entre los sonidos que resuenan en la roca se percibe el silencio."],
["Jujutsu-dō","El segundo dojo, con techo artesonado elevado y un mural de un dragón. Además de jiu-jitsu y karate, se usa para el estudio del bonseki y del zen y para conferencias. El jardín de musgo y los cerezos del patio delantero también merecen la pena."]]]},
de:{ab:{b:"Über Aso",t:"Über Aso",s:[
["Merkmale und Reiz","Die Aso-Caldera misst etwa 18 km von Ost nach West und 25 km von Nord nach Süd und umfasst rund 380 km² – eine der größten Calderen der Welt. Sie entstand durch gewaltige Ausbrüche, die sich vor etwa 270.000 bis 90.000 Jahren wiederholten. In ihrer Mitte erheben sich die fünf Gipfel des Aso (Aso Gogaku), darunter der Nakadake, aus dem bis heute Rauch aufsteigt. In der Caldera leben rund 50.000 Menschen – ein seltener Ort, an dem Vulkan und Mensch zusammenleben. 2014 wurde Aso als UNESCO Global Geopark anerkannt."],
["Grasland und Leben","In Aso erstreckt sich eines der größten Grasländer Japans. Durch kontrolliertes Abbrennen, Mähen und Beweidung wird es seit rund tausend Jahren von Menschenhand erhalten; Grasland und Landwirtschaft wurden 2013 als „Global bedeutendes landwirtschaftliches Erbe“ (GIAHS) anerkannt. Weidende rote Rinder (Akaushi), Quellwasser und die mit den Jahreszeiten wechselnde Graslandschaft prägen das Bild von Aso."],
["Mythologie","Takeiwatatsu-no-Mikoto, die Gründergottheit von Aso, gilt als Enkel des Kaisers Jimmu. Der Legende nach war die Caldera einst ein großer See, bis er mit einem Tritt den äußeren Kraterrand aufbrach, das Wasser abfließen ließ und das Land in Felder verwandelte. Der ihm geweihte Aso-Schrein ist der Hauptschrein von rund 500 Aso-Schreinen in ganz Japan und mit dem Vulkanglauben verbunden, der den Krater selbst als Gottheit verehrt."],
["Geschichte","In Aso wurden Spuren menschlicher Besiedlung aus der Yayoi-Zeit gefunden. Schon die chinesische Chronik „Buch der Sui“ aus dem 7. Jahrhundert berichtet von den Ausbrüchen des Aso, der also früh auch auf dem Festland bekannt war. Die Familie Aso, die erblich das Amt des Oberpriesters des Schreins innehat, war im Mittelalter zugleich eines der mächtigsten Kriegergeschlechter Kyushus; ihre Nachkommen sind bis heute Priester des Schreins. Das große Tor des Schreins, das beim Kumamoto-Erdbeben 2016 einstürzte, wurde im Dezember 2023 wiederaufgebaut."],
["Leben und Feste","Die Menschen in Aso haben das Land aus Vulkanasche geschickt als Grasland, Reisfelder und Äcker genutzt und ihre landwirtschaftlichen Riten sorgfältig bewahrt. Das Onda-Matsuri (Reisfeldfest) des Aso-Schreins und das Hifuri-Ritual, bei dem sich nachts viele Feuerkreise zu überlagern scheinen, werden bis heute von den Menschen der Region fortgeführt."],
["Im Herzen Kyushus","Aso liegt fast genau in der Mitte Kyushus. Regen und Quellwasser vom äußeren Kraterrand speisen Flüsse wie den Shirakawa, die ganz Kyushu versorgen – daher nennt man Aso auch den „Wasserkrug Kyushus“. In der Edo-Zeit führte die Bungo-Kaidō-Straße zwischen Kumamoto und Ōita hier hindurch; die Fürsten von Kumamoto nutzten sie auf ihren Reisen nach Edo. Bis heute ist Aso ein Verkehrsknotenpunkt zwischen Kumamoto, Ōita und Miyazaki."]]},
mh:["Über Meihodo und die Anlagen",[
["Was ist Meihodo?","Meihodo wurde nach dem Vorbild des Lebens eines Samurai mittleren Ranges in der mittleren Edo-Zeit erbaut. In dieser friedlichen Epoche legten Samurai großen Wert darauf, sich durch Studium und Kampfkünste zu vervollkommnen. Nach dem Vorbild von Lehnsschulen (Schulen für Samurai) wie dem Jishūkan in Kumamoto oder dem Nisshinkan in Aizu ist Meihodo als Ort angelegt, an dem Geist und Körper durch Bildung (bun) und Kampfkunst (bu) geschult werden. Der Bau begann vor etwa 40 Jahren; über viele Jahre wurde ein Gebäude nach dem anderen fertiggestellt."],
["Die große Trommel","Eine der größten Nagadō-Taiko Japans: rund 2,09 m Felldurchmesser (6 Shaku 9 Sun) und etwa 4 Tonnen Gewicht. Gefertigt von Asano Taiko aus der Präfektur Ishikawa (gegründet 1609) zum 400-jährigen Bestehen."],
["Kyudo-Halle","Eine offizielle Halle für vier Schützen, 28 m vom Schützenstand bis zur Scheibe. Hier erlebt man den Geist des Kyudo, „seisha hitchū“: Wer mit rechtem Herzen und rechter Haltung schießt, trifft wie von selbst."],
["Kampfkunsthalle (Budōjō)","Mit Tatami ausgelegt und für alle Kampfkünste geeignet – Iaido, Kendo, Karate, Jujutsu, Judo und mehr. Auf der Bühne sind Rüstungen aus der Edo- bis Meiji-Zeit ausgestellt."],
["Seirensha (Restaurant Meihodo)","Das Gebäude, das für „bun“ (Bildung und Kultur) steht. Hier werden Teezeremonie, Ikebana, Bonseki und Shigin (Gedichtrezitation) geübt; abends ist es ein japanisches Restaurant, nur mit Reservierung. Kennzeichen ist der Garten aus drei Kreisen – groß, mittel und klein."],
["Korō (Trommelturm)","Das Gebäude mit der besten Aussicht in Meihodo. Unter der Kassettendecke überblickt man die Natur und die Felder von Aso. Früher stand hier die Trommel, die die Stunden anzeigte."],
["Trockenlandschaftsgarten (Karesansui)","Ein Zen-Garten, der Berge und Wasser ohne Wasser, nur mit Sand und Steinen darstellt. Von der oberen Ebene, „bun“, über das Karesansui der mittleren Ebene zur unteren Ebene, „Zen“ – er steht für einen inneren Weg."],
["Wasserfall (Otakiba)","Ein Wasserfall, der die Geländeform der Lavaströme von Aso nutzt. Natürliches Quellwasser von etwa 15 °C fällt in drei Strängen – Vater-, Mutter- und Kind-Wasserfall –; hier kann man Takigyō (Meditation unter dem Wasserfall) erleben."],
["Höhle und Musiksaal","Ein Raum für Meditation und Selbstbesinnung. An den Wänden ist Vajrabhairava abgebildet, eine Gottheit des nepalesischen esoterischen Buddhismus; inmitten der Klänge, die vom Fels widerhallen, spürt man die Stille."],
["Jujutsu-dō","Die zweite Kampfkunsthalle, mit erhöhter Kassettendecke und Drachen-Wandbild. Neben Jujutsu und Karate wird sie für Bonseki, Zen-Studien und Vorträge genutzt. Sehenswert sind auch der Moosgarten und die Kirschbäume im Vorhof."]]]},
pt:{ab:{b:"Sobre Aso",t:"Sobre Aso",s:[
["Características e atrativos","A caldeira de Aso mede cerca de 18 km de leste a oeste e 25 km de norte a sul, com área de cerca de 380 km², e é uma das maiores caldeiras do mundo. Formou-se em enormes erupções repetidas entre cerca de 270 mil e 90 mil anos atrás. No centro erguem-se os cinco picos de Aso (Aso Gogaku), entre eles o Nakadake, que ainda hoje solta fumaça. Cerca de 50 mil pessoas vivem dentro da caldeira — um lugar raro onde vulcão e ser humano convivem. Em 2014, foi reconhecida como Geoparque Mundial da UNESCO."],
["Pradarias e vida rural","Aso tem uma das maiores pradarias do Japão. Mantidas pelo ser humano há cerca de mil anos por meio de queimadas controladas, ceifa e pastoreio, essas pradarias e a agricultura ligada a elas foram reconhecidas em 2013 como Sistema Importante do Patrimônio Agrícola Mundial (GIAHS). O gado vermelho (akaushi) no pasto, as águas de nascente e as paisagens que mudam a cada estação fazem parte do encanto próprio de Aso."],
["Mitologia","Takeiwatatsu-no-Mikoto, divindade fundadora de Aso, seria neto do imperador Jinmu. Conta a lenda que a caldeira era antigamente um grande lago, até que ele abriu com um chute a borda externa de montanhas, escoou a água e transformou o local em campos de cultivo. O santuário de Aso, dedicado a ele, é o santuário principal de cerca de 500 santuários Aso em todo o Japão e está ligado ao culto vulcânico que venera a própria cratera como divindade."],
["História","Em Aso foram encontrados vestígios de ocupação humana desde o período Yayoi. A crônica chinesa do século VII Livro de Sui já registrava as erupções do monte Aso, conhecido desde cedo no continente. O clã Aso, que ocupa por herança o cargo de sumo sacerdote do santuário, foi também na Idade Média uma das famílias guerreiras mais poderosas de Kyushu, e seus descendentes continuam sendo seus sacerdotes. O grande portão do santuário, que desabou no terremoto de Kumamoto de 2016, foi reconstruído em dezembro de 2023."],
["Vida e festas populares","O povo de Aso soube aproveitar a terra de cinzas vulcânicas como pradarias, arrozais e lavouras, e preservou com cuidado seus ritos agrícolas. O Onda Matsuri (festa dos arrozais) do santuário de Aso e o ritual Hifuri, em que vários círculos de fogo parecem se sobrepor na noite, continuam sendo realizados pelos moradores da região."],
["No coração de Kyushu","Aso fica quase no centro de Kyushu. A chuva que cai sobre a borda externa e a água das nascentes formam rios como o Shirakawa, que abastecem toda a ilha; por isso Aso é chamado de “jarro d'água de Kyushu”. No período Edo, passava por aqui a estrada Bungo Kaidō, entre Kumamoto e Ōita, usada pelos senhores de Kumamoto em suas viagens a Edo. Até hoje é um entroncamento rodoviário entre Kumamoto, Ōita e Miyazaki."]]},
mh:["O Meihodo e suas instalações",[
["O que é o Meihodo","O Meihodo foi construído tendo como modelo a vida de um samurai de nível médio em meados do período Edo. Nessa época de paz, os samurais davam grande valor ao aperfeiçoamento pessoal por meio do estudo e das artes marciais. Inspirado em escolas de domínio (escolas de samurais) como o Jishūkan, de Kumamoto, e o Nisshinkan, de Aizu, o Meihodo foi projetado como um lugar para treinar corpo e mente pelas letras (bun) e pelas artes marciais (bu). A construção começou há cerca de 40 anos, e cada edifício foi concluído ao longo do tempo."],
["O grande tambor","Um dos maiores tambores nagadō-daiko do Japão: cerca de 2,09 m de diâmetro de pele (6 shaku 9 sun) e cerca de 4 toneladas. Foi feito pela Asano Taiko, da província de Ishikawa (fundada em 1609), em comemoração aos seus 400 anos."],
["Salão de kyudo","Um dojo oficial para quatro arqueiros, com 28 m da posição de tiro até o alvo. Aqui se vive o espírito do kyudo “seisha hitchū”: quem atira com o coração e os gestos corretos acerta o alvo naturalmente."],
["Salão de artes marciais (budōjō)","Com piso de tatame, atende a todas as artes marciais: iaido, kendo, caratê, jiu-jítsu, judô e outras. No palco ficam expostas armaduras dos períodos Edo a Meiji."],
["Seirensha (restaurante Meihodo)","O edifício que simboliza as letras (bun). Aqui se praticam a cerimônia do chá, o ikebana, o bonseki e o shigin (recitação de poesia); à noite funciona como restaurante de culinária japonesa, somente com reserva. Seu jardim de três círculos — grande, médio e pequeno — é sua característica."],
["Korō (torre do tambor)","O edifício com a melhor vista do Meihodo. Sob o teto em caixotões, avistam-se a natureza e o campo de Aso. Antigamente, abrigava o tambor que anunciava as horas."],
["Jardim seco (karesansui)","Um jardim zen que representa montanhas e águas com areia e pedras, sem usar água. Do nível superior, as “letras”, atravessa-se o karesansui do nível intermediário até o nível inferior, o “zen” — uma jornada interior."],
["A cachoeira (Otakiba)","Uma cachoeira que aproveita o relevo dos derrames de lava de Aso. Água de nascente natural, a cerca de 15 °C, cai em três quedas — a cachoeira do pai, da mãe e do filho —, onde é possível praticar o takigyō (meditação sob a cachoeira)."],
["Caverna e sala de música","Um espaço para meditação e introspecção. Nas paredes está pintado Vajrabhairava, divindade do budismo esotérico nepalês; em meio aos sons que ecoam na rocha, sente-se o silêncio."],
["Jujutsu-dō","O segundo dojo, com teto em caixotões elevado e um mural de dragão. Além de jiu-jítsu e caratê, é usado para o estudo do bonseki e do zen e para palestras. O jardim de musgo e as cerejeiras do pátio da frente também valem a visita."]]]},
th:{ab:{b:"เกี่ยวกับอาโสะ",t:"เกี่ยวกับอาโสะ",s:[
["ลักษณะเด่นและเสน่ห์","แอ่งภูเขาไฟ (คาลเดรา) อาโสะ มีขนาดประมาณ 18 กม. จากตะวันออกถึงตะวันตก และ 25 กม. จากเหนือถึงใต้ พื้นที่ราว 380 ตร.กม. นับเป็นหนึ่งในคาลเดราที่ใหญ่ที่สุดในโลก เกิดจากการปะทุครั้งใหญ่ที่เกิดซ้ำหลายครั้งเมื่อประมาณ 270,000 ถึง 90,000 ปีก่อน ตรงกลางมียอดเขาทั้งห้าของอาโสะ (อาโสะโกงากุ) ตั้งตระหง่าน รวมถึงภูเขานากาดาเกะที่ยังคงมีควันพวยพุ่งจนถึงทุกวันนี้ ภายในคาลเดรามีผู้คนอาศัยอยู่ราว 50,000 คน เป็นดินแดนที่หาได้ยากซึ่งภูเขาไฟกับผู้คนอยู่ร่วมกัน และได้รับการรับรองเป็นอุทยานธรณีโลกของยูเนสโกในปี 2014"],
["ทุ่งหญ้าและวิถีชีวิต","อาโสะมีทุ่งหญ้าที่ใหญ่ที่สุดแห่งหนึ่งของญี่ปุ่น ทุ่งหญ้าและการเกษตรที่ผู้คนดูแลรักษามาราวหนึ่งพันปีด้วยการเผาทุ่ง การตัดหญ้า และการปล่อยสัตว์เลี้ยง ได้รับการรับรองเป็น “มรดกทางการเกษตรที่สำคัญของโลก” (GIAHS) ในปี 2013 วัวแดง (อากาอุชิ) ที่เล็มหญ้า น้ำพุธรรมชาติ และทิวทัศน์ทุ่งหญ้าที่เปลี่ยนไปตามฤดูกาล ล้วนเป็นเสน่ห์เฉพาะของอาโสะ"],
["ตำนาน","ทาเกะอิวาตัตสึโนะมิโกโตะ เทพผู้บุกเบิกอาโสะ เชื่อกันว่าเป็นหลานของจักรพรรดิจิมมุ ตำนานเล่าว่าแต่ก่อนคาลเดราอาโสะเป็นทะเลสาบขนาดใหญ่ เทพองค์นี้ได้เตะแนวภูเขาด้านนอกให้แตกออกเพื่อระบายน้ำ แล้วเปลี่ยนพื้นที่ให้เป็นไร่นา ศาลเจ้าอาโสะที่บูชาเทพองค์นี้เป็นศาลเจ้าหลักของศาลเจ้าอาโสะราว 500 แห่งทั่วญี่ปุ่น และยังเชื่อมโยงกับความเชื่อที่บูชาปากปล่องภูเขาไฟอาโสะในฐานะเทพเจ้า"],
["ประวัติศาสตร์","ที่อาโสะพบร่องรอยการตั้งถิ่นฐานของผู้คนตั้งแต่สมัยยาโยอิ พงศาวดารจีน “สุยซู” (จดหมายเหตุราชวงศ์สุย) แห่งศตวรรษที่ 7 ก็มีบันทึกถึงการปะทุของภูเขาอาโสะ แสดงว่าภูเขานี้เป็นที่รู้จักบนแผ่นดินใหญ่มาแต่โบราณ ตระกูลอาโสะซึ่งสืบทอดตำแหน่งนักบวชใหญ่ของศาลเจ้าอาโสะ เคยเป็นตระกูลซามูไรที่ทรงอำนาจแห่งหนึ่งของคิวชูในยุคกลาง และลูกหลานยังคงเป็นนักบวชของศาลเจ้ามาจนถึงปัจจุบัน ประตูใหญ่ของศาลเจ้าอาโสะที่พังลงจากแผ่นดินไหวคุมาโมโตะปี 2016 ได้รับการสร้างขึ้นใหม่เมื่อเดือนธันวาคม 2023"],
["วิถีชีวิตและเทศกาล","ชาวอาโสะใช้ผืนดินจากเถ้าภูเขาไฟอย่างชาญฉลาด แบ่งเป็นทุ่งหญ้า นาข้าว และไร่ และสืบทอดพิธีกรรมทางการเกษตรอย่างทะนุถนอม เทศกาลอนดะมัตสึริ (เทศกาลนาข้าว) ของศาลเจ้าอาโสะ และพิธีฮิฟุริ ที่วงไฟหลายวงดูซ้อนกันในยามค่ำคืน ยังคงจัดสืบต่อโดยชาวบ้านในท้องถิ่นจนถึงทุกวันนี้"],
["ใจกลางเกาะคิวชู","อาโสะตั้งอยู่เกือบใจกลางเกาะคิวชู น้ำฝนที่ตกบนแนวภูเขาด้านนอกและน้ำพุธรรมชาติไหลรวมเป็นแม่น้ำ เช่น แม่น้ำชิรากาวะ หล่อเลี้ยงทั่วคิวชู อาโสะจึงได้ชื่อว่าเป็น “โอ่งน้ำแห่งคิวชู” ในสมัยเอโดะ ถนนบุงโงะไคโดที่เชื่อมคุมาโมโตะกับโออิตะผ่านที่นี่ และเจ้าแคว้นคุมาโมโตะใช้เส้นทางนี้เดินทางไปเอโดะ ปัจจุบันที่นี่ยังเป็นจุดเชื่อมถนนระหว่างคุมาโมโตะ โออิตะ และมิยาซากิ"]]},
mh:["เกี่ยวกับเมโฮโด / แนะนำสถานที่",[
["เมโฮโดคืออะไร","เมโฮโดสร้างขึ้นโดยยึดแบบอย่างวิถีชีวิตของซามูไรชั้นกลางในกลางสมัยเอโดะ ในยุคแห่งสันติที่แทบไม่มีสงคราม ซามูไรให้ความสำคัญกับการขัดเกลาตนเองผ่านการศึกษาและศิลปะการต่อสู้ เมโฮโดออกแบบโดยอ้างอิงโรงเรียนประจำแคว้น (สถานศึกษาของซามูไร) เช่น จิชูกังแห่งคุมาโมโตะ และนิชชินกังแห่งไอสึ ให้เป็นสถานที่ฝึกฝนจิตใจและร่างกายทั้งด้าน “บุน” (การศึกษาและวัฒนธรรม) และ “บุ” (ศิลปะการต่อสู้) การก่อสร้างเริ่มขึ้นเมื่อราว 40 ปีก่อน และค่อย ๆ สร้างอาคารทีละหลังตลอดหลายปีที่ผ่านมา"],
["กลองไทโกะใหญ่","กลองนางาโดไดโกะที่ใหญ่ที่สุดแห่งหนึ่งของญี่ปุ่น หน้ากลองกว้างประมาณ 2.09 เมตร น้ำหนักราว 4 ตัน สร้างโดยอาซาโนะไทโกะแห่งจังหวัดอิชิกาวะ (ก่อตั้งปี 1609) เนื่องในโอกาสครบรอบ 400 ปี"],
["ลานยิงธนูคิวโด","ลานฝึกอย่างเป็นทางการสำหรับผู้ยิงสี่คน ระยะจากจุดยิงถึงเป้า 28 เมตร ที่นี่คุณจะสัมผัสจิตวิญญาณแห่งคิวโด “เซชะฮิตชู” คือ หากยิงด้วยใจและท่วงท่าที่ถูกต้อง ลูกธนูจะเข้าเป้าเอง"],
["โรงฝึกศิลปะการต่อสู้ (บุโดโจ)","ปูเสื่อทาทามิ รองรับศิลปะการต่อสู้ทุกประเภท เช่น ไออิโด เคนโด้ คาราเต้ ยูยิตสู ยูโด บนเวทีจัดแสดงชุดเกราะตั้งแต่สมัยเอโดะถึงเมจิ"],
["เซเร็นชะ (ร้านอาหาร เมโฮโด)","อาคารที่เป็นสัญลักษณ์ของ “บุน” (การศึกษาและวัฒนธรรม) ใช้ฝึกพิธีชงชา อิเคบานะ บนเซกิ และชิกิน (การขับบทกวี) ในตอนค่ำเปิดเป็นร้านอาหารญี่ปุ่น (ต้องจองล่วงหน้าเท่านั้น) จุดเด่นคือสวนที่ประกอบด้วยวงกลมสามวง ขนาดใหญ่ กลาง และเล็ก"],
["โคโร (หอกลอง)","อาคารที่มีทิวทัศน์สวยที่สุดในเมโฮโด จากใต้เพดานไม้ตาราง มองเห็นธรรมชาติและทุ่งนาของอาโสะได้กว้างไกล ในอดีตเคยมีกลองสำหรับตีบอกเวลาตั้งอยู่ที่นี่"],
["สวนหินแห้ง (คาเรซันซุย)","สวนเซนที่ใช้ทรายและหินแทนภูเขาและสายน้ำโดยไม่ใช้น้ำจริง เดินจาก “บุน” ชั้นบน ผ่านสวนคาเรซันซุยชั้นกลาง สู่ “เซน” ชั้นล่าง สื่อถึงการเดินทางของจิตใจ"],
["ลานน้ำตก (โอตากิบะ)","ลานน้ำตกที่ใช้ภูมิประเทศจากธารลาวาของอาโสะ น้ำพุธรรมชาติอุณหภูมิประมาณ 15 องศา ไหลลงเป็นสามสาย คือ น้ำตกพ่อ น้ำตกแม่ และน้ำตกลูก สามารถทดลองทากิเกียว (การฝึกตนใต้น้ำตก) ได้"],
["ถ้ำและหอดนตรี","พื้นที่สำหรับการทำสมาธิและพิจารณาตนเอง ผนังวาดภาพวัชรไภรวะ เทพในพุทธศาสนาวัชรยานของเนปาล ท่ามกลางเสียงที่สะท้อนกับหิน คุณจะสัมผัสได้ถึงความสงบ"],
["จูจุตสึโด","โรงฝึกศิลปะการต่อสู้แห่งที่สอง โดดเด่นด้วยเพดานไม้ตารางยกสูงและภาพจิตรกรรมฝาผนังรูปมังกร นอกจากยูยิตสูและคาราเต้ ยังใช้เรียนบนเซกิ เซน และจัดการบรรยาย สวนมอสและต้นซากุระที่ลานด้านหน้าก็น่าชม"]]]},
mn:{ab:{b:"Асогийн тухай",t:"Асогийн тухай",s:[
["Онцлог ба сонирхол","Асогийн кальдера зүүнээс баруун тийш 18 км орчим, хойноос урагш 25 км орчим, талбай нь 380 км² орчим бөгөөд дэлхийн хамгийн том кальдеруудын нэг юм. Энэ нь 270 мянгаас 90 мянган жилийн өмнө дахин дахин болсон аварга том дэлбэрэлтээр үүссэн. Төвд нь Накадакэ зэрэг Асогийн таван оргил (Асо Гогаку) сүндэрлэх бөгөөд Накадакэгаас одоо ч утаа гарсаар байна. Кальдерын дотор 50 мянга орчим хүн амьдардаг нь галт уул, хүн хоёр хамт оршдог ховор газар юм. 2014 онд ЮНЕСКО-гийн Дэлхийн геопаркаар батлагдсан."],
["Тал хээр ба амьдрал","Асод Японы хамгийн том тал хээрийн нэг оршдог. Мянга орчим жилийн турш хээр түймэрдэх, өвс хадах, мал бэлчээх замаар хүний гараар хамгаалагдаж ирсэн тал хээр болон хөдөө аж ахуй нь 2013 онд “Дэлхийн хөдөө аж ахуйн чухал өв” (GIAHS)-өөр батлагдсан. Бэлчээрт буй улаан үхэр (акаүши), булгийн ус, улирал бүр өнгө төрхөө өөрчилдөг тал хээр нь Асогийн өвөрмөц дүр төрх юм."],
["Домог","Асогийн нутгийг нээсэн бурхан Такэиватацү-но-Микото нь эзэн хаан Жиммүгийн ач хүү гэж уламжлагддаг. Эрт цагт Асогийн кальдера том нуур байсан бөгөөд тэрээр гадна талын уулсыг өшиглөн цөмлөж усыг урсгаад тариан талбай болгосон гэсэн домог үлдсэн. Түүнийг тахидаг Асо сүм нь Японы 500 орчим Асо сүмийн төв сүм бөгөөд Асо уулын тогоог өөрийг нь бурхан хэмээн шүтдэг галт уулын шүтлэгтэй холбоотой."],
["Түүх","Асод Яёйн үеэс хүн амьдарч байсан ул мөр олддог. VII зууны Хятадын түүхэн сурвалж “Суй улсын судар”-т Асо уулын дэлбэрэлтийн тухай тэмдэглэл байдаг нь эртнээс эх газарт ч мэдэгдэж байсныг харуулна. Асо сүмийн их тахилчийн албыг удамшуулан хашиж ирсэн Асо овог нь дундад зуунд Кюүшюгийн хүчирхэг самурай гэр бүлүүдийн нэг байсан бөгөөд үр удам нь одоо ч сүмийн тахилч хэвээр байна. 2016 оны Кумамотогийн газар хөдлөлтөөр нурсан Асо сүмийн их хаалгыг 2023 оны 12-р сард сэргээн босгосон."],
["Ард түмний амьдрал ба баяр","Асогийн хүмүүс галт уулын үнстэй газраа тал хээр, сувдан будааны талбай, тариан талбай болгон ухаалгаар ашиглаж, газар тариалангийн зан үйлээ нандигнан уламжилж ирсэн. Асо сүмийн Онда мацүри (будааны талбайн баяр), шөнийн харанхуйд олон галын цагираг давхцан харагддаг Хифүри зан үйл зэргийг нутгийн иргэд одоо ч үргэлжлүүлсээр байна."],
["Кюүшюгийн төвд","Асо нь Кюүшю арлын бараг төвд оршдог. Гадна талын уулсад орсон бороо, булгийн ус Ширакава зэрэг гол болж Кюүшюгийн өнцөг булан бүрийг усаар хангадаг тул “Кюүшюгийн усны сав” гэж нэрлэгддэг. Эдогийн үед Кумамото, Оитаг холбосон Бүнго зам энд дайран өнгөрдөг байсан бөгөөд Кумамотогийн ноёд Эдо руу явахдаа ашигладаг байжээ. Одоо ч Кумамото, Оита, Миязакиг холбосон замын уулзвар хэвээр байна."]]},
mh:["Мэйходогийн тухай / Байгууламжийн танилцуулга",[
["Мэйходо гэж юу вэ","Мэйходо нь Эдогийн дунд үеийн дунд зэрэглэлийн самурайн амьдралыг үлгэр болгон барьсан байгууламж юм. Дайн ховор тайван цаг үед самурайчууд эрдэм ба байлдааны урлагаар өөрийгөө төгөлдөржүүлэхийг эрхэмлэдэг байв. Мэйходо нь Кумамотогийн “Жишюүкан”, Айзүгийн “Ниссинкан” зэрэг ноёдын сургууль (самурайн сургууль)-ийг загвар болгон, “бүн” (эрдэм, соёл) ба “бү” (байлдааны урлаг)-аар сэтгэл, биеэ дадлагажуулах газар болгон бүтээгдсэн. Барилгын ажил 40 орчим жилийн өмнө эхэлж, олон жилийн турш барилга бүрийг нэг нэгээр нь бүрдүүлсээр ирсэн."],
["Их бөмбөр","Японы хамгийн том нагадо тайко бөмбөрүүдийн нэг: цохих гадаргуугийн диаметр 2.09 м орчим, жин нь 4 тонн орчим. 1609 онд байгуулагдсан Исикава мужийн Асано Тайко 400 жилийн ойдоо зориулан хийсэн."],
["Кюүдо (нум сум)-гийн танхим","Дөрвөн харваачинд зориулсан албан ёсны танхим, харвах байрлалаас бай хүртэл 28 м. “Сэйша хиччү” буюу зөв сэтгэл, зөв хөдөлгөөнөөр харвавал сум аяндаа байдаа онодог гэсэн кюүдогийн сэтгэлгээг мэдэрч болно."],
["Байлдааны урлагийн танхим (Будожо)","Татами дэвсгэртэй, иайдо, кэндо, каратэ, жүжицү, жүдо зэрэг бүх төрлийн байлдааны урлагт тохиромжтой. Тайзан дээр Эдогоос Мэйжийн үеийн хуяг дуулга дэлгэн тавьсан."],
["Сэйрэнша (Мэйходо ресторан)","“Бүн” (эрдэм, соёл)-г бэлгэдсэн барилга. Цайны ёслол, икэбана, бонсэки, шигин (шүлэг дуулах) зэргийн хичээл явагддаг бөгөөд орой нь зөвхөн урьдчилсан захиалгаар ажилладаг Япон хоолны ресторан болдог. Том, дунд, жижиг гурван тойргоос бүрдсэн цэцэрлэг нь онцлог юм."],
["Коро (бөмбөрийн цамхаг)","Мэйходогийн хамгийн сайхан үзэмжтэй барилга. Дөрвөлжин хээтэй таазны доороос Асогийн байгаль, тариан талбайг бүхэлд нь харж болно. Эрт үед цаг мэдээлэх бөмбөр энд байрлаж байжээ."],
["Хуурай цэцэрлэг (Карэсансүй)","Ус ашиглахгүйгээр элс, чулуугаар уул усыг дүрсэлсэн зэн цэцэрлэг. Дээд түвшний “бүн”-аас дунд түвшний карэсансүйг гаталж доод түвшний “зэн” рүү очдог нь сэтгэлийн аяныг илэрхийлдэг."],
["Хүрхрээ (Отакиба)","Асогийн лаавын урсгалын газрын хэлбэрийг ашигласан хүрхрээ. 15 градус орчим байгалийн булгийн ус “аав, ээж, хүүхэд” гэсэн гурван салаагаар урсах бөгөөд такигёо (хүрхрээн доорх бясалгал)-г туршиж болно."],
["Агуй ба хөгжмийн танхим","Бясалгал, дотоод эргэцүүлэлд зориулсан орон зай. Хананд Балбын нууц тарнийн бурхан Важрабхайрава зурагдсан бөгөөд хаданд цуурайтах дуун дунд нам гүмийг мэдэрч болно."],
["Жүжицүдо","Хоёр дахь байлдааны урлагийн танхим. Өргөгдсөн дөрвөлжин хээтэй тааз, лууны ханын зураг нь онцлог. Жүжицү, каратэгээс гадна бонсэки, зэний хичээл, лекцэд ашиглагддаг. Урд талын хөвд цэцэрлэг, интоорын мод ч үзэх зүйл."]]]}
};
for(var L in T){try{AB[L]=T[L].ab;}catch(e){}try{MH[L]=T[L].mh;}catch(e){}}})();
(function(){var NEW={th:1,fr:1,es:1,de:1,pt:1,mn:1},NAMES=["EM","QK","INFO","AB","TX","MH","DS","BK","AL"],SKIP={q:1,u:1,url:1,href:1,img:1,ph:1,id:1,tel:1,map:1,lat:1,lng:1,m:1,k:1,i:1};
function get(n){try{return eval(n);}catch(e){return null;}}
function col(o,a,key){if(typeof o==="string"){if(!SKIP[key]&&/[^\x00-\x7F]/.test(o))a.push(o);return;}if(Array.isArray(o)){o.forEach(function(v){col(v,a,key);});return;}if(o&&typeof o==="object"){for(var k in o)col(o[k],a,k);}}
function fill(o,map,key){if(typeof o==="string")return (!SKIP[key]&&map[o])||o;if(Array.isArray(o))return o.map(function(v){return fill(v,map,key);});if(o&&typeof o==="object"){var r={};for(var k in o)r[k]=fill(o[k],map,k);return r;}return o;}
var busy={};
function apply(L,map){var ch=false;NAMES.forEach(function(n){var D=get(n);if(D&&D.ja&&!D[L]){D[L]=fill(D.ja,map,"");ch=true;}});if(ch&&LG===L){try{ui();}catch(e){}}}
function run(L){if(!NEW[L]||busy[L])return;if(window.MHTR&&MHTR[L]&&MHTR[L].d){apply(L,MHTR[L].d);return;}if(window.mhPack&&!(window.mhPackFail&&mhPackFail[L])){mhPack(L);return;}var all=[];NAMES.forEach(function(n){var D=get(n);if(D&&D.ja&&!D[L])col(D.ja,all,"");});var u=[],seen={};all.forEach(function(s){if(!seen[s]){seen[s]=1;u.push(s);}});if(!u.length)return;
  var ck="mh_tr2_"+L,c=null;try{c=JSON.parse(localStorage.getItem(ck)||"null");}catch(e){}
  if(c&&c.n===u.length&&c.map){apply(L,c.map);return;}
  busy[L]=true;var out={},i=0,B=100000;
  (function next(){if(i>=u.length){busy[L]=false;try{localStorage.setItem(ck,JSON.stringify({n:u.length,map:out}));}catch(e){}apply(L,out);return;}
    var part=u.slice(i,i+B);google.script.run.withSuccessHandler(function(a){if(a&&a.length===part.length)part.forEach(function(s,j){if(a[j])out[s]=a[j];});i+=B;next();}).withFailureHandler(function(){i+=B;next();}).guestTr({l:L,t:part});})();}
window.__mhRun=run;setTimeout(function(){run(LG);},0);
try{$("langs").addEventListener("click",function(e){var b=e.target.closest("button");if(b)setTimeout(function(){run(b.getAttribute("data-l"));},0);});}catch(e){}
})();

/* 翻訳パック(meihodo.com から言語ごとに読み込み、切り替えを即時に) */
(function(){var LD={},Q={};
function packTRC(L){var m=window.MHTR&&MHTR[L];if(!m||!m.k||TRC[L])return;var o={},n=0;for(var k in m.k){o[k]=m.k[k];n++;}if(n)TRC[L]=o;}
function load(L,cb){if(window.MHTR&&MHTR[L]){cb();return;}(Q[L]=Q[L]||[]).push(cb);if(LD[L])return;LD[L]=1;
  var s=document.createElement("script");s.src="https://www.meihodo.com/guest/i18n/"+L+".js?v=1";s.async=true;
  s.onerror=function(){window.mhPackFail=window.mhPackFail||{};mhPackFail[L]=1;};s.addEventListener("error",function(){var q=Q[L]||[];Q[L]=[];q.forEach(function(f){try{f();}catch(e){}});});s.onload=function(){var q=Q[L]||[];Q[L]=[];q.forEach(function(f){try{f();}catch(e){}});};document.head.appendChild(s);}
window.mhPack=function(L,cb){if(!L||L==="ja"||L==="en"){cb&&cb();return;}load(L,function(){packTRC(L);try{window.__mhRun&&__mhRun(L);}catch(e){}cb&&cb();});};
var trL0=trLoad;trLoad=function(){var L=LG;if(L==="ja"||L==="en"||TRC[L])return;if(window.MHTR&&MHTR[L]){packTRC(L);if(TRC[L]){ui();return;}trL0();return;}
  mhPack(L,function(){if(LG!==L)return;if(TRC[L])ui();else trL0();});};
try{if(LG!=="ja"&&LG!=="en")mhPack(LG,function(){if(TRC[LG])ui();});}catch(e){}
try{$("langs").addEventListener("pointerdown",function(e){var b=e.target.closest("button");if(b)mhPack(b.getAttribute("data-l"));},true);}catch(e){}
})();
(function(){var o=abOpen;abOpen=function(){o.apply(this,arguments);try{if(LG==="th")[].forEach.call(document.querySelectorAll("#em .ab-body p"),function(p){p.style.textAlign="left";});}catch(e){}};})();

/* ASO v2: 阿蘇について(和紙×朱・目次・数字・見どころ・ことば) */
(function(){var D={"ja":{"b":"阿蘇について","t":"阿蘇について","tag":"火と草と神の国","toc":"目次","st":[["380","km²","カルデラの面積"],["27","万年","最初の巨大噴火から"],["5","万人","カルデラの中の人口"]],"ch":[["火山がつくった大地","「阿蘇山」という名前の一つの山はありません。","阿蘇は、約27万年前から9万年前までに4回起きた巨大噴火でできた、大きなくぼ地(カルデラ)です。大きさは東西約18km・南北約25km。地下のマグマが一度に噴き出して空洞になり、地面が落ち込んでこの形になりました。4回目の噴火の火砕流は九州の北部を覆い、海を越えて山口県にも届いたと考えられています。","カルデラの中央に並ぶ高岳・中岳・根子岳・烏帽子岳・杵島岳を「阿蘇五岳」と呼び、これをまとめて阿蘇山といいます。最も高いのは高岳(1,592m)。中岳は今も活動を続ける火山です。カルデラの中には約5万人が暮らし、2014年にユネスコ世界ジオパークに認定されました。",["4","回","カルデラをつくった巨大噴火"]],["草原と暮らし","阿蘇の草原は、自然のままの風景ではありません。","日本では草原を放っておくと、やがて森に変わります。阿蘇の草原(約22,000ヘクタール)は、春先に枯れ草を焼く「野焼き」、牛や馬の「放牧」、草を刈る「採草」を、人が千年以上くり返すことで保たれてきました。野焼きは地表だけを焼くので、土の中の根や種は残り、ひと月ほどで緑が戻ります。","火山灰の土はもともと農業に向きません。人々は草と牛馬のふんで堆肥を作り、土を育ててきました。この仕組みは2013年に「世界農業遺産」に認定されています。草原で見かける茶色の牛は「あか牛」と呼ばれる阿蘇の牛です。",["1000","年以上","野焼き・放牧・採草が続く草原"]],["水の国","阿蘇は「九州の水がめ」と呼ばれます。","阿蘇の草原には、日本の平均の2倍を超える雨が降ります。草が雨の流れをゆるやかにし、水は火山の大地にしみ込んで地下にたくわえられます。その水は6本の一級河川となって九州各地へ流れ、500万人を超える人の飲み水や農業用水になっています。","しみ込んだ水は、山のふもとで湧き水になります。南阿蘇の白川水源では、水温14度の水が毎分約60トン湧き出ています。阿蘇神社の門前町にも「水基(みずき)」と呼ばれる湧き水の水飲み場が並んでいます。",["60","トン/分","白川水源の湧水量"]],["神話","昔、阿蘇のカルデラは大きな湖だったと伝えられます。","阿蘇を開いた神・健磐龍命(たけいわたつのみこと)は、神武天皇の孫とされます。命は湖の水を流して田畑をつくろうと、外輪山を蹴破りました。水が流れ出たその場所が、今の立野(たての)だといいます。実際に、カルデラにはかつて湖があり、水が立野の谷から流れ出たことが地質の調査でも分かっています。","命を祀る阿蘇神社は、全国に約500社ある阿蘇神社の総本社です。阿蘇では火口そのものも神として敬われ、毎年6月には神職が火口に御幣を納めて山の鎮まりを祈る「火口鎮祭」が行われます。",["約500","社","全国の阿蘇神社の総本社"]],["歴史","阿蘇の名は、7世紀の中国の歴史書にも記されています。","阿蘇では約2万年前の旧石器時代から人が暮らした跡が見つかっています。中国の『隋書』には阿蘇山の火についての記述があり、古くから海の向こうにも知られた山でした。","阿蘇神社の大宮司を代々務めた阿蘇氏は、中世には九州で力を持つ武家でもあり、その子孫が今も宮司を務めています。江戸時代の1849年に建てられた楼門は、2016年の熊本地震で倒壊しましたが、2023年12月に再建されました。",["7","世紀","『隋書』に記された火の山"]],["祭りと祈り","阿蘇の祭りは、稲作の一年に沿って行われます。","春は豊作を願い、夏は稲の育ちを見守り、秋は実りに感謝する。阿蘇神社を中心に続くこれらの行事は「阿蘇の農耕祭事」として、1982年に国の重要無形民俗文化財に指定されました。","3月の「火振り神事」では、神様の結婚を祝って、火をつけた茅の束を振り回します。火の輪がいくつも重なって見える夜の行事です。7月末の「御田祭(おんだまつり)」では、4基の神輿と白装束の女性「宇奈利(うなり)」の行列が青田を巡ります。9月の「田実祭(たのみさい)」では流鏑馬が奉納されます。",["1982","年","国の重要無形民俗文化財に指定"]],["九州の中心として","阿蘇は九州のほぼ中央にあります。","江戸時代には、熊本と大分を結ぶ豊後街道が阿蘇を通り、熊本藩の参勤交代にも使われました。今も熊本・大分・宮崎を結ぶ道が集まる場所です。","阿蘇は、東西に並ぶ火山(由布岳・鶴見岳・雲仙岳)と、南北に並ぶ火山(霧島山・桜島)の列が交わる位置にもあたります。1934年には国立公園に指定されました(現在の阿蘇くじゅう国立公園)。",["1934","年","国立公園に指定"]]],"sp":["見どころ",[["大観峰","北外輪山にある標高936mの展望所。カルデラと阿蘇五岳を一度に見渡せます。五岳の並びはお釈迦様の寝姿に見えることから「涅槃像」と呼ばれます。"],["草千里ヶ浜","烏帽子岳のふもとに広がる草原。約3万年前の火口の跡で、雨水のたまった池があります。"],["米塚","約3千年前の噴火でできた、高さ約80mの円すい形の火山。頂上にくぼみがあります。登ることはできません。"],["中岳火口","今も活動を続ける火口。火山の状態によって立ち入りが規制されます。"],["阿蘇神社","阿蘇を開いた神を祀る神社。2023年に再建された楼門と、湧き水の並ぶ門前町を歩けます。"],["白川水源","南阿蘇にある湧き水。水底の砂を巻き上げて水が湧く様子が見えます。"]],"火口周辺や道路は、火山活動や天候により通れないことがあります。お出かけ前にスタッフへお尋ねください。"],"gl":["阿蘇のことば",[["カルデラ","噴火のあと、地面が落ち込んでできた大きなくぼ地。"],["外輪山(がいりんざん)","カルデラを囲む、輪のような山並み。"],["ヨナ","中岳が噴き出す黒い砂のような火山灰の、阿蘇での呼び名。"],["野焼き","春先に草原の枯れ草を焼き、森になるのを防ぐ作業。"]]]},"en":{"b":"About Aso","t":"About Aso","tag":"Land of fire, grass and gods","toc":"Contents","st":[["380","km²","Caldera area"],["270,000","yrs","Since the first great eruption"],["50,000","","People living in the caldera"]],"ch":[["A land made by volcanoes","There is no single mountain named \"Mt. Aso.\"","Aso is a caldera, a huge basin formed by four giant eruptions between about 270,000 and 90,000 years ago. It measures about 18 km east to west and 25 km north to south. Each time, magma burst out from below, left a hollow, and the ground sank. The flow of hot ash and gas from the fourth eruption covered northern Kyushu and is thought to have crossed the sea to Yamaguchi.","Five peaks stand in the center: Takadake, Nakadake, Nekodake, Eboshidake and Kishimadake. Together they are called Mt. Aso. Takadake is the highest at 1,592 m, and Nakadake is still active. About 50,000 people live inside the caldera. Aso became a UNESCO Global Geopark in 2014.",["4","","Giant eruptions that formed the caldera"]],["Grasslands and daily life","The grasslands of Aso are not untouched nature.","In Japan, open grassland left alone turns into forest. Aso's grasslands, about 22,000 hectares, have been kept for more than 1,000 years by three kinds of work: burning the dry grass in early spring (noyaki), grazing cattle and horses, and mowing. The fire burns only the surface, so roots and seeds survive and the hills turn green again in about a month.","Volcanic ash soil is poor for farming. People improved it with compost made from grass and manure. This system was listed as a Globally Important Agricultural Heritage System in 2013. The brown cattle on the hills are akaushi, the local breed.",["1,000+","yrs","Of burning, grazing and mowing"]],["Land of water","Aso is called \"the water jar of Kyushu.\"","Aso's grasslands receive more than twice Japan's average rainfall. Grass slows the rain, and the water sinks into the volcanic ground and is stored there. It feeds six major rivers that flow across Kyushu and supply drinking and farm water to more than five million people.","The stored water comes out again as springs at the foot of the mountains. At Shirakawa Spring in Minami-Aso, about 60 tons of water at 14°C rise every minute. The street in front of Aso Shrine is also lined with spring-water fountains called mizuki.",["60","t/min","Flow at Shirakawa Spring"]],["Mythology","Legend says the Aso caldera was once a great lake.","Takeiwatatsu-no-Mikoto, the god who opened up Aso, is said to be a grandson of Emperor Jimmu. To drain the lake and make farmland, he kicked open the outer rim. The place where the water poured out is said to be today's Tateno. Geological surveys also show that a lake once filled the caldera and drained through the Tateno gorge.","Aso Shrine, dedicated to him, is the head of about 500 Aso shrines across Japan. The crater itself is also revered as a god. Every June, priests offer sacred paper wands into the crater and pray for the mountain to stay calm.",["~500","","Aso shrines across Japan"]],["History","Aso appears in a Chinese chronicle of the 7th century.","Traces of human life in Aso go back about 20,000 years to the Paleolithic period. The Chinese Book of Sui mentions the fire of Mt. Aso, so the mountain was known across the sea from early times.","The Aso clan, hereditary high priests of Aso Shrine, was also a strong samurai family in medieval Kyushu, and its descendants still serve as chief priests. The shrine's two-story gate, built in 1849, collapsed in the 2016 Kumamoto earthquake and was rebuilt in December 2023.",["7th","century","Recorded in the Book of Sui"]],["Festivals and prayer","Aso's festivals follow the rice-growing year.","In spring people pray for a good crop, in summer they watch over the growing rice, and in autumn they give thanks. These rites centered on Aso Shrine were designated an Important Intangible Folk Cultural Property of Japan in 1982.","At the fire-swinging rite (hifuri shinji) in March, people swing burning bundles of grass to celebrate the marriage of a god, drawing rings of fire in the night. At the Onda Festival in late July, four portable shrines and white-robed women called unari walk through the green rice fields. At the Tanomi Festival in September, horseback archery is offered.",["1982","","Named a national folk cultural property"]],["The center of Kyushu","Aso lies almost at the center of Kyushu.","In the Edo period, the Bungo Highway between Kumamoto and Oita passed through Aso and was used by the lords of Kumamoto on their journeys to Edo. Roads linking Kumamoto, Oita and Miyazaki still meet here.","Aso also stands where an east–west line of volcanoes (Yufu, Tsurumi, Unzen) crosses a north–south line (Kirishima, Sakurajima). The area became a national park in 1934, now Aso-Kuju National Park.",["1934","","Designated a national park"]]],"sp":["Places to see",[["Daikanbo","A lookout at 936 m on the northern rim. You can see the whole caldera and the five peaks, whose outline is called the \"reclining Buddha.\""],["Kusasenri","A grassland at the foot of Eboshidake. It is the remains of a crater about 30,000 years old, with a rain-fed pond."],["Komezuka","A cone-shaped volcano about 80 m high, formed about 3,000 years ago, with a hollow at the top. Climbing is not allowed."],["Nakadake Crater","An active crater. Access is restricted depending on volcanic activity."],["Aso Shrine","The shrine of the god who opened up Aso. See the gate rebuilt in 2023 and walk the street of spring-water fountains."],["Shirakawa Spring","A spring in Minami-Aso. You can see the water lifting the sand on the bottom as it rises."]],"Roads and the crater area may be closed because of volcanic activity or weather. Please ask our staff before you go."],"gl":["Words of Aso",[["Caldera","A large basin formed when the ground sinks after an eruption."],["Outer rim (gairinzan)","The ring of mountains around the caldera."],["Yona","The local name for the black, sand-like ash from Nakadake."],["Noyaki","Burning dry grass in early spring to keep the land from turning into forest."]]]},"zh":{"b":"关于阿苏","t":"关于阿苏","tag":"火、草与神之国","toc":"目录","st":[["380","km²","破火山口面积"],["27","万年","自第一次大喷发起"],["5","万人","破火山口内的人口"]],"ch":[["火山造就的大地","其实并没有一座名叫“阿苏山”的山。","阿苏是约27万年前至9万年前的4次大喷发形成的巨大洼地(破火山口)，东西约18公里、南北约25公里。地下岩浆一次喷出后形成空洞，地面随之塌陷，才有了今天的地形。据推测，第4次喷发的火山碎屑流覆盖了九州北部，并越过海面到达山口县。","破火山口中央并列着高岳、中岳、根子岳、乌帽子岳、杵岛岳，合称“阿苏五岳”，统称为阿苏山。最高的是高岳(1,592米)，中岳至今仍在活动。约5万人生活在破火山口内。2014年，阿苏被认定为联合国教科文组织世界地质公园。",["4","次","形成破火山口的大喷发"]],["草原与生活","阿苏的草原并不是天然形成的风景。","在日本，草原如果无人管理，会逐渐变成森林。阿苏的草原(约22,000公顷)靠人们一千多年来反复进行三项工作而得以保持：早春烧掉枯草的“烧野”、放牧牛马、割草。烧野只烧地表，土里的根和种子得以保留，约一个月后草地就会重新变绿。","火山灰土原本不适合耕种。人们用草和牛马粪制成堆肥来改良土壤。这一做法于2013年被认定为“全球重要农业文化遗产”。草原上的褐色牛是阿苏的“赤牛”。",["1000","多年","持续烧野、放牧、割草的草原"]],["水之国","阿苏被称为“九州的水缸”。","阿苏草原的降雨量超过日本平均值的2倍。草减缓了雨水的流动，水渗入火山大地并储存在地下。这些水形成6条一级河川流向九州各地，为500多万人提供饮用水和农业用水。","渗入地下的水在山脚涌出成为泉水。南阿苏的白川水源每分钟涌出约60吨水，水温14度。阿苏神社门前的街道上也排列着被称为“水基”的泉水饮水处。",["60","吨/分钟","白川水源的涌水量"]],["神话","相传从前阿苏的破火山口是一个大湖。","开拓阿苏的神——健磐龙命，相传是神武天皇的孙子。为了放掉湖水、开垦田地，他踢破了外轮山。湖水流出的地方据说就是今天的立野。地质调查也表明，破火山口内曾经有湖，湖水从立野的峡谷流出。","供奉健磐龙命的阿苏神社，是日本全国约500座阿苏神社的总本社。在阿苏，火山口本身也被敬为神。每年6月，神职人员会向火山口献上御币，祈求火山平静，称为“火口镇祭”。",["约500","座","全国阿苏神社的总本社"]],["历史","7世纪的中国史书中也记载了阿苏。","阿苏发现了约2万年前旧石器时代人类生活的遗迹。中国的《隋书》中有关于阿苏山之火的记载，可见这座山自古就为海外所知。","世代担任阿苏神社大宫司的阿苏氏，中世时也是九州有实力的武家，其后代至今仍担任宫司。建于江户时代1849年的楼门在2016年熊本地震中倒塌，于2023年12月重建完成。",["7","世纪","《隋书》记载的火之山"]],["祭典与祈愿","阿苏的祭典随水稻种植的一年而举行。","春天祈求丰收，夏天守望稻子生长，秋天感谢收成。以阿苏神社为中心延续至今的这些仪式被称为“阿苏的农耕祭事”，1982年被指定为国家重要无形民俗文化财。","3月的“火振神事”中，人们挥舞点燃的茅草束庆祝神的婚礼，夜色中火圈层层相叠。7月底的“御田祭”中，4座神轿和身着白衣的女性“宇奈利”的队伍巡行于青青稻田。9月的“田实祭”则会奉纳流镝马(骑射)。",["1982","年","被指定为国家重要无形民俗文化财"]],["九州的中心","阿苏几乎位于九州的正中央。","江户时代，连接熊本与大分的丰后街道经过阿苏，熊本藩的参勤交代也走这条路。如今这里仍是连接熊本、大分、宫崎的道路交汇之处。","阿苏还位于东西排列的火山(由布岳、鹤见岳、云仙岳)与南北排列的火山(雾岛山、樱岛)两条火山带的交汇点。1934年被指定为国立公园(现为阿苏九重国立公园)。",["1934","年","被指定为国立公园"]]],"sp":["值得一看",[["大观峰","位于北外轮山、海拔936米的展望处，可一览破火山口与阿苏五岳。五岳的轮廓像释迦牟尼的卧姿，被称为“涅槃像”。"],["草千里滨","乌帽子岳山脚下的草原，是约3万年前的火山口遗迹，有雨水汇成的水池。"],["米冢","约3千年前喷发形成的圆锥形火山，高约80米，山顶有凹陷。禁止攀登。"],["中岳火山口","至今仍在活动的火山口，会根据火山状况限制进入。"],["阿苏神社","供奉开拓阿苏之神的神社。可以参观2023年重建的楼门，漫步泉水成排的门前街。"],["白川水源","位于南阿苏的泉水，可以看到水从水底卷起沙子涌出的样子。"]],"火山口周边及道路可能因火山活动或天气而无法通行，出发前请向工作人员咨询。"],"gl":["阿苏的词语",[["破火山口(Caldera)","喷发后地面塌陷形成的巨大洼地。"],["外轮山","环绕破火山口的环状山脉。"],["Yona","中岳喷出的黑色沙状火山灰在阿苏当地的叫法。"],["烧野","早春烧掉草原上的枯草，防止其变成森林的作业。"]]]},"zh-TW":{"b":"關於阿蘇","t":"關於阿蘇","tag":"火、草與神之國","toc":"目錄","st":[["380","km²","破火山口面積"],["27","萬年","自第一次大噴發起"],["5","萬人","破火山口內的人口"]],"ch":[["火山造就的大地","其實並沒有一座名為「阿蘇山」的山。","阿蘇是約27萬年前至9萬年前的4次大噴發形成的巨大窪地(破火山口)，東西約18公里、南北約25公里。地下岩漿一次噴出後形成空洞，地面隨之塌陷，才有了今天的地形。據推測，第4次噴發的火山碎屑流覆蓋了九州北部，並越過海面到達山口縣。","破火山口中央並列著高岳、中岳、根子岳、烏帽子岳、杵島岳，合稱「阿蘇五岳」，統稱為阿蘇山。最高的是高岳(1,592公尺)，中岳至今仍在活動。約5萬人生活在破火山口內。2014年，阿蘇被認定為聯合國教科文組織世界地質公園。",["4","次","形成破火山口的大噴發"]],["草原與生活","阿蘇的草原並不是天然形成的風景。","在日本，草原若無人管理，會逐漸變成森林。阿蘇的草原(約22,000公頃)靠人們一千多年來反覆進行三項工作而得以維持：早春燒掉枯草的「野燒」、放牧牛馬、割草。野燒只燒地表，土裡的根和種子得以保留，約一個月後草地就會重新轉綠。","火山灰土原本不適合耕種。人們用草和牛馬糞製成堆肥來改良土壤。這套做法於2013年被認定為「世界農業遺產」。草原上的褐色牛是阿蘇的「赤牛」。",["1000","多年","持續野燒、放牧、割草的草原"]],["水之國","阿蘇被稱為「九州的水缸」。","阿蘇草原的降雨量超過日本平均值的2倍。草減緩了雨水的流動，水滲入火山大地並儲存在地下。這些水形成6條一級河川流向九州各地，為500多萬人提供飲用水和農業用水。","滲入地下的水在山腳湧出成為泉水。南阿蘇的白川水源每分鐘湧出約60噸水，水溫14度。阿蘇神社門前的街道上也排列著稱為「水基」的泉水飲水處。",["60","噸/分鐘","白川水源的湧水量"]],["神話","相傳從前阿蘇的破火山口是一座大湖。","開拓阿蘇的神——健磐龍命，相傳是神武天皇的孫子。為了放掉湖水、開墾田地，他踢破了外輪山。湖水流出的地方據說就是今天的立野。地質調查也顯示，破火山口內曾經有湖，湖水從立野的峽谷流出。","供奉健磐龍命的阿蘇神社，是日本全國約500座阿蘇神社的總本社。在阿蘇，火山口本身也被敬為神。每年6月，神職人員會向火山口獻上御幣，祈求火山平靜，稱為「火口鎮祭」。",["約500","座","全國阿蘇神社的總本社"]],["歷史","7世紀的中國史書中也記載了阿蘇。","阿蘇發現了約2萬年前舊石器時代人類生活的遺跡。中國的《隋書》中有關於阿蘇山之火的記載，可見這座山自古就為海外所知。","世代擔任阿蘇神社大宮司的阿蘇氏，中世時也是九州有實力的武家，其後代至今仍擔任宮司。建於江戶時代1849年的樓門在2016年熊本地震中倒塌，於2023年12月重建完成。",["7","世紀","《隋書》記載的火之山"]],["祭典與祈願","阿蘇的祭典隨著稻作的一年而舉行。","春天祈求豐收，夏天守望稻子生長，秋天感謝收成。以阿蘇神社為中心延續至今的這些儀式稱為「阿蘇的農耕祭事」，1982年被指定為國家重要無形民俗文化財。","3月的「火振神事」中，人們揮舞點燃的茅草束慶祝神的婚禮，夜色中火圈層層相疊。7月底的「御田祭」中，4座神轎和身穿白衣的女性「宇奈利」的隊伍巡行於青青稻田。9月的「田實祭」則會奉納流鏑馬(騎射)。",["1982","年","被指定為國家重要無形民俗文化財"]],["九州的中心","阿蘇幾乎位於九州的正中央。","江戶時代，連接熊本與大分的豐後街道經過阿蘇，熊本藩的參勤交代也走這條路。如今這裡仍是連接熊本、大分、宮崎的道路交會之處。","阿蘇還位於東西排列的火山(由布岳、鶴見岳、雲仙岳)與南北排列的火山(霧島山、櫻島)兩條火山帶的交會點。1934年被指定為國立公園(現為阿蘇九重國立公園)。",["1934","年","被指定為國立公園"]]],"sp":["值得一看",[["大觀峰","位於北外輪山、海拔936公尺的展望處，可一覽破火山口與阿蘇五岳。五岳的輪廓像釋迦牟尼的臥姿，被稱為「涅槃像」。"],["草千里濱","烏帽子岳山腳下的草原，是約3萬年前的火山口遺跡，有雨水匯成的水池。"],["米塚","約3千年前噴發形成的圓錐形火山，高約80公尺，山頂有凹陷。禁止攀登。"],["中岳火山口","至今仍在活動的火山口，會依火山狀況限制進入。"],["阿蘇神社","供奉開拓阿蘇之神的神社。可以參觀2023年重建的樓門，漫步泉水成排的門前街。"],["白川水源","位於南阿蘇的泉水，可以看到水從水底捲起沙子湧出的樣子。"]],"火山口周邊及道路可能因火山活動或天氣而無法通行，出發前請向工作人員詢問。"],"gl":["阿蘇的詞語",[["破火山口(Caldera)","噴發後地面塌陷形成的巨大窪地。"],["外輪山","環繞破火山口的環狀山脈。"],["Yona","中岳噴出的黑色沙狀火山灰在阿蘇當地的稱呼。"],["野燒","早春燒掉草原上的枯草，防止其變成森林的作業。"]]]},"ko":{"b":"아소에 대하여","t":"아소에 대하여","tag":"불과 풀과 신의 땅","toc":"목차","st":[["380","km²","칼데라 면적"],["27","만 년","첫 거대 분화로부터"],["5","만 명","칼데라 안의 인구"]],"ch":[["화산이 만든 땅","'아소산'이라는 이름의 산 하나가 있는 것은 아닙니다.","아소는 약 27만 년 전부터 9만 년 전까지 4번 일어난 거대 분화로 생긴 커다란 분지(칼데라)입니다. 크기는 동서 약 18km, 남북 약 25km입니다. 땅속 마그마가 한꺼번에 분출해 빈 공간이 생기고 지면이 내려앉아 지금의 모양이 되었습니다. 4번째 분화의 화쇄류는 규슈 북부를 덮고 바다 건너 야마구치현까지 닿은 것으로 추정됩니다.","칼데라 중앙에 늘어선 다카다케, 나카다케, 네코다케, 에보시다케, 기시마다케를 '아소 오악'이라 하며, 이를 통틀어 아소산이라 부릅니다. 가장 높은 봉우리는 다카다케(1,592m)이고, 나카다케는 지금도 활동 중인 화산입니다. 칼데라 안에는 약 5만 명이 살고 있으며, 2014년 유네스코 세계지질공원으로 인정받았습니다.",["4","회","칼데라를 만든 거대 분화"]],["초원과 삶","아소의 초원은 자연 그대로의 풍경이 아닙니다.","일본에서는 초원을 그대로 두면 머지않아 숲으로 바뀝니다. 아소의 초원(약 22,000헥타르)은 이른 봄 마른 풀을 태우는 '들불 놓기(노야키)', 소와 말의 방목, 풀베기를 사람들이 천 년 넘게 되풀이해 지켜 온 것입니다. 들불은 지표만 태우기 때문에 땅속 뿌리와 씨앗은 남아 한 달쯤이면 다시 푸르러집니다.","화산재 흙은 원래 농사에 맞지 않습니다. 사람들은 풀과 소·말의 분뇨로 퇴비를 만들어 흙을 가꾸어 왔습니다. 이 방식은 2013년 '세계농업유산'으로 인정받았습니다. 초원에서 보이는 갈색 소는 아소의 소 '아카우시'입니다.",["1000","년 이상","들불·방목·풀베기가 이어진 초원"]],["물의 땅","아소는 '규슈의 물독'이라 불립니다.","아소의 초원에는 일본 평균의 2배가 넘는 비가 내립니다. 풀이 빗물의 흐름을 늦추고, 물은 화산 땅에 스며들어 지하에 저장됩니다. 이 물은 6개의 1급 하천이 되어 규슈 각지로 흘러 500만 명이 넘는 사람들의 식수와 농업용수가 됩니다.","스며든 물은 산기슭에서 샘물로 솟아납니다. 미나미아소의 시라카와 수원에서는 수온 14도의 물이 1분에 약 60톤씩 솟습니다. 아소 신사 앞 거리에도 '미즈키'라 불리는 샘물 음수대가 늘어서 있습니다.",["60","톤/분","시라카와 수원의 용출량"]],["신화","옛날 아소의 칼데라는 큰 호수였다고 전해집니다.","아소를 개척한 신 다케이와타쓰노미코토는 진무 천황의 손자로 전해집니다. 신은 호수의 물을 빼고 논밭을 만들기 위해 외륜산을 발로 차서 무너뜨렸습니다. 물이 흘러나간 그곳이 지금의 다테노라고 합니다. 실제로 칼데라에는 과거 호수가 있었고, 물이 다테노 협곡으로 빠져나간 사실이 지질 조사로도 확인되었습니다.","이 신을 모시는 아소 신사는 일본 전국 약 500곳에 있는 아소 신사의 총본사입니다. 아소에서는 분화구 자체도 신으로 받들며, 매년 6월 신관들이 분화구에 고헤이(종이 장식을 단 막대)를 바치고 산이 잠잠하기를 비는 '화구 진제'를 지냅니다.",["약 500","곳","전국 아소 신사의 총본사"]],["역사","아소의 이름은 7세기 중국 역사서에도 기록되어 있습니다.","아소에서는 약 2만 년 전 구석기 시대부터 사람이 살았던 흔적이 발견됩니다. 중국의 『수서』에는 아소산의 불에 대한 기록이 있어, 예부터 바다 건너에도 알려진 산이었습니다.","아소 신사의 대궁사를 대대로 맡아 온 아소 가문은 중세에 규슈의 유력한 무가이기도 했으며, 그 후손이 지금도 궁사를 맡고 있습니다. 에도 시대인 1849년에 세워진 누문은 2016년 구마모토 지진으로 무너졌으나 2023년 12월에 재건되었습니다.",["7","세기","『수서』에 기록된 불의 산"]],["축제와 기원","아소의 축제는 벼농사의 한 해에 맞추어 열립니다.","봄에는 풍년을 빌고, 여름에는 벼의 성장을 살피며, 가을에는 수확에 감사합니다. 아소 신사를 중심으로 이어지는 이 행사들은 '아소의 농경 제사'로 1982년 국가 중요무형민속문화재로 지정되었습니다.","3월의 '히후리 신지(불 돌리기 신사)'에서는 신의 결혼을 축하하며 불붙인 억새 다발을 돌립니다. 밤에 불의 고리가 여러 겹으로 겹쳐 보이는 행사입니다. 7월 말 '온다 마쓰리'에서는 가마 4기와 흰옷을 입은 여성 '우나리'의 행렬이 푸른 논을 돕니다. 9월 '다노미사이'에서는 말 위에서 활을 쏘는 야부사메가 봉납됩니다.",["1982","년","국가 중요무형민속문화재 지정"]],["규슈의 중심","아소는 규슈의 거의 한가운데에 있습니다.","에도 시대에는 구마모토와 오이타를 잇는 분고 가도가 아소를 지났고, 구마모토번의 참근교대에도 쓰였습니다. 지금도 구마모토·오이타·미야자키를 잇는 길이 모이는 곳입니다.","아소는 동서로 늘어선 화산(유후다케·쓰루미다케·운젠다케)과 남북으로 늘어선 화산(기리시마산·사쿠라지마)의 줄이 만나는 자리이기도 합니다. 1934년 국립공원으로 지정되었습니다(현재의 아소쿠주 국립공원).",["1934","년","국립공원 지정"]]],"sp":["볼거리",[["다이칸보","북쪽 외륜산의 해발 936m 전망대. 칼데라와 아소 오악을 한눈에 볼 수 있습니다. 오악의 윤곽은 부처가 누운 모습 같아 '열반상'이라 불립니다."],["구사센리가하마","에보시다케 기슭에 펼쳐진 초원. 약 3만 년 전 분화구의 흔적으로, 빗물이 고인 연못이 있습니다."],["고메즈카","약 3천 년 전 분화로 생긴 높이 약 80m의 원뿔 모양 화산. 꼭대기가 움푹 패어 있습니다. 오를 수 없습니다."],["나카다케 분화구","지금도 활동 중인 분화구. 화산 상태에 따라 출입이 규제됩니다."],["아소 신사","아소를 개척한 신을 모시는 신사. 2023년에 재건된 누문과 샘물이 늘어선 신사 앞 거리를 걸을 수 있습니다."],["시라카와 수원","미나미아소에 있는 샘. 물이 바닥의 모래를 밀어 올리며 솟는 모습을 볼 수 있습니다."]],"분화구 주변과 도로는 화산 활동이나 날씨에 따라 통행할 수 없는 경우가 있습니다. 출발 전에 직원에게 문의해 주세요."],"gl":["아소의 말",[["칼데라","분화 뒤 지면이 내려앉아 생긴 커다란 분지."],["외륜산(가이린잔)","칼데라를 둘러싼 고리 모양의 산줄기."],["요나","나카다케가 내뿜는 검은 모래 같은 화산재를 아소에서 부르는 이름."],["노야키","이른 봄 초원의 마른 풀을 태워 숲이 되는 것을 막는 작업."]]]},"th":{"b":"เกี่ยวกับอะโซะ","t":"เกี่ยวกับอะโซะ","tag":"ดินแดนแห่งไฟ ทุ่งหญ้า และเทพเจ้า","toc":"สารบัญ","st":[["380","ตร.กม.","พื้นที่แอ่งภูเขาไฟ"],["270,000","ปี","นับจากการปะทุใหญ่ครั้งแรก"],["50,000","คน","อาศัยอยู่ในแอ่งภูเขาไฟ"]],"ch":[["แผ่นดินที่ภูเขาไฟสร้าง","ไม่มีภูเขาลูกเดียวที่ชื่อว่า \"ภูเขาอะโซะ\"","อะโซะคือแอ่งภูเขาไฟ (คาลเดรา) ขนาดใหญ่ ซึ่งเกิดจากการปะทุครั้งใหญ่ 4 ครั้ง เมื่อราว 270,000 ถึง 90,000 ปีก่อน มีขนาดประมาณ 18 กม. จากตะวันออกถึงตะวันตก และ 25 กม. จากเหนือถึงใต้ ทุกครั้งที่แมกมาพุ่งออกมา ใต้ดินจะเกิดโพรงและพื้นดินก็ยุบตัวลง กระแสเถ้าและก๊าซร้อนจากการปะทุครั้งที่ 4 ปกคลุมตอนเหนือของคิวชู และเชื่อว่าข้ามทะเลไปถึงจังหวัดยามากุจิ","ตรงกลางแอ่งมียอดเขา 5 ยอด ได้แก่ ทากาดาเกะ นากาดาเกะ เนโกะดาเกะ เอโบชิดาเกะ และคิชิมะดาเกะ เรียกรวมกันว่าภูเขาอะโซะ ยอดที่สูงที่สุดคือทากาดาเกะ (1,592 ม.) ส่วนนากาดาเกะยังคงเป็นภูเขาไฟที่มีพลัง มีผู้คนราว 50,000 คนอาศัยอยู่ในแอ่งนี้ และในปี 2014 อะโซะได้รับการรับรองเป็นอุทยานธรณีโลกของยูเนสโก",["4","ครั้ง","การปะทุใหญ่ที่สร้างแอ่งภูเขาไฟ"]],["ทุ่งหญ้ากับวิถีชีวิต","ทุ่งหญ้าของอะโซะไม่ใช่ธรรมชาติที่ปล่อยไว้ตามเดิม","ในญี่ปุ่น ทุ่งหญ้าที่ถูกปล่อยทิ้งไว้จะกลายเป็นป่า ทุ่งหญ้าของอะโซะ (ราว 22,000 เฮกตาร์) คงอยู่ได้เพราะผู้คนทำงาน 3 อย่างต่อเนื่องมากว่า 1,000 ปี คือ การเผาหญ้าแห้งช่วงต้นฤดูใบไม้ผลิ (โนยากิ) การปล่อยวัวและม้าเล็มหญ้า และการเกี่ยวหญ้า ไฟจะไหม้เฉพาะผิวดิน รากและเมล็ดในดินจึงยังอยู่ และหญ้าจะเขียวอีกครั้งในราวหนึ่งเดือน","ดินเถ้าภูเขาไฟไม่เหมาะกับการเพาะปลูก ผู้คนจึงปรับปรุงดินด้วยปุ๋ยหมักจากหญ้าและมูลสัตว์ ระบบนี้ได้รับการรับรองเป็นมรดกทางการเกษตรโลกในปี 2013 วัวสีน้ำตาลที่เห็นในทุ่งหญ้าคือ \"อากะอุชิ\" วัวพันธุ์พื้นเมืองของอะโซะ",["1,000+","ปี","ของการเผา เลี้ยงสัตว์ และเกี่ยวหญ้า"]],["ดินแดนแห่งน้ำ","อะโซะถูกเรียกว่า \"โอ่งน้ำของคิวชู\"","ทุ่งหญ้าของอะโซะมีฝนตกมากกว่าค่าเฉลี่ยของญี่ปุ่นกว่า 2 เท่า หญ้าช่วยชะลอน้ำฝน น้ำจึงซึมลงสู่ดินภูเขาไฟและเก็บสะสมอยู่ใต้ดิน น้ำนี้กลายเป็นแม่น้ำสายหลัก 6 สายที่ไหลไปทั่วคิวชู เป็นน้ำดื่มและน้ำเพื่อการเกษตรของผู้คนกว่า 5 ล้านคน","น้ำที่ซึมลงไปจะผุดขึ้นมาเป็นน้ำพุธรรมชาติที่เชิงเขา ที่แหล่งน้ำชิราคาวะในมินามิอะโซะ มีน้ำอุณหภูมิ 14 องศาผุดขึ้นมาราว 60 ตันต่อนาที ถนนหน้าศาลเจ้าอะโซะก็มีจุดดื่มน้ำพุที่เรียกว่า \"มิซุกิ\" เรียงรายอยู่",["60","ตัน/นาที","ปริมาณน้ำที่แหล่งน้ำชิราคาวะ"]],["ตำนาน","เล่ากันว่าแอ่งภูเขาไฟอะโซะเคยเป็นทะเลสาบขนาดใหญ่","ทาเกอิวะทัตสึ โนะ มิโกโตะ เทพผู้บุกเบิกอะโซะ เชื่อกันว่าเป็นหลานของจักรพรรดิจิมมุ เทพองค์นี้เตะขอบเขาด้านนอกให้แตกเพื่อระบายน้ำในทะเลสาบและสร้างไร่นา จุดที่น้ำไหลออกไปว่ากันว่าคือทาเตโนะในปัจจุบัน การสำรวจทางธรณีวิทยาก็พบเช่นกันว่าแอ่งนี้เคยเป็นทะเลสาบ และน้ำไหลออกทางหุบเขาทาเตโนะ","ศาลเจ้าอะโซะซึ่งบูชาเทพองค์นี้ เป็นศาลเจ้าหลักของศาลเจ้าอะโซะราว 500 แห่งทั่วญี่ปุ่น ที่อะโซะ ปากปล่องภูเขาไฟเองก็ได้รับการเคารพเป็นเทพเจ้า ทุกเดือนมิถุนายน นักบวชจะถวายไม้ประดับกระดาษศักดิ์สิทธิ์ลงในปากปล่อง และอธิษฐานให้ภูเขาสงบ",["~500","แห่ง","ศาลเจ้าอะโซะทั่วญี่ปุ่น"]],["ประวัติศาสตร์","ชื่ออะโซะปรากฏในบันทึกประวัติศาสตร์จีนสมัยศตวรรษที่ 7","ที่อะโซะพบร่องรอยการอยู่อาศัยของมนุษย์ย้อนไปราว 20,000 ปี ในยุคหินเก่า \"พงศาวดารราชวงศ์สุย\" ของจีนกล่าวถึงไฟของภูเขาอะโซะ แสดงว่าภูเขานี้เป็นที่รู้จักถึงอีกฟากทะเลมาแต่โบราณ","ตระกูลอะโซะซึ่งสืบทอดตำแหน่งหัวหน้านักบวชของศาลเจ้าอะโซะ ยังเป็นตระกูลซามูไรที่มีอำนาจในคิวชูยุคกลาง และลูกหลานยังคงเป็นหัวหน้านักบวชจนถึงทุกวันนี้ ประตูสองชั้นของศาลเจ้าซึ่งสร้างในปี 1849 พังลงในแผ่นดินไหวคุมาโมโตะปี 2016 และสร้างขึ้นใหม่เสร็จในเดือนธันวาคม 2023",["ศตวรรษที่ 7","","บันทึกในพงศาวดารราชวงศ์สุย"]],["เทศกาลและการอธิษฐาน","เทศกาลของอะโซะจัดขึ้นตามรอบปีของการปลูกข้าว","ฤดูใบไม้ผลิขอให้เก็บเกี่ยวได้ดี ฤดูร้อนเฝ้าดูต้นข้าวเติบโต ฤดูใบไม้ร่วงขอบคุณผลผลิต พิธีเหล่านี้ซึ่งมีศาลเจ้าอะโซะเป็นศูนย์กลาง ได้รับการขึ้นทะเบียนเป็นทรัพย์สินทางวัฒนธรรมพื้นบ้านที่จับต้องไม่ได้ที่สำคัญของญี่ปุ่นในปี 1982","ในพิธีแกว่งไฟ (ฮิฟุริ ชินจิ) เดือนมีนาคม ผู้คนจะแกว่งมัดหญ้าติดไฟเพื่อฉลองการแต่งงานของเทพเจ้า เกิดเป็นวงไฟซ้อนกันในยามค่ำคืน ในเทศกาลอนดะปลายเดือนกรกฎาคม ขบวนเกี้ยวศักดิ์สิทธิ์ 4 หลังและสตรีในชุดขาวที่เรียกว่า \"อุนาริ\" จะเดินผ่านทุ่งนาเขียว ส่วนเทศกาลทาโนมิในเดือนกันยายนมีการถวายการยิงธนูบนหลังม้า",["1982","ปี","ขึ้นทะเบียนเป็นมรดกวัฒนธรรมพื้นบ้านของชาติ"]],["ศูนย์กลางของคิวชู","อะโซะตั้งอยู่เกือบใจกลางเกาะคิวชู","ในสมัยเอโดะ ถนนบุงโงะที่เชื่อมคุมาโมโตะกับโออิตะผ่านอะโซะ และเจ้าเมืองคุมาโมโตะใช้เส้นทางนี้เดินทางไปเอโดะ ปัจจุบันที่นี่ยังเป็นจุดที่ถนนเชื่อมคุมาโมโตะ โออิตะ และมิยาซากิมาบรรจบกัน","อะโซะยังตั้งอยู่ตรงจุดตัดของแนวภูเขาไฟตะวันออก-ตะวันตก (ยูฟุ สึรุมิ อุนเซ็น) กับแนวเหนือ-ใต้ (คิริชิมะ ซากุระจิมะ) พื้นที่นี้ได้เป็นอุทยานแห่งชาติในปี 1934 ปัจจุบันคืออุทยานแห่งชาติอะโซะ-คุจู",["1934","ปี","ประกาศเป็นอุทยานแห่งชาติ"]]],"sp":["สถานที่น่าชม",[["ไดคันโบ","จุดชมวิวสูง 936 ม. บนขอบเขาด้านเหนือ มองเห็นแอ่งภูเขาไฟและยอดเขาทั้งห้า ซึ่งมีรูปร่างเหมือนพระพุทธรูปปางไสยาสน์"],["คุซะเซ็นริ","ทุ่งหญ้าที่เชิงเขาเอโบชิดาเกะ เป็นร่องรอยปากปล่องอายุราว 30,000 ปี มีสระน้ำฝน"],["โคเมะซึกะ","ภูเขาไฟรูปกรวยสูงราว 80 ม. เกิดเมื่อราว 3,000 ปีก่อน มีแอ่งบนยอด ไม่อนุญาตให้ขึ้น"],["ปากปล่องนากาดาเกะ","ปากปล่องที่ยังมีพลัง การเข้าชมถูกจำกัดตามสภาพภูเขาไฟ"],["ศาลเจ้าอะโซะ","ศาลเจ้าของเทพผู้บุกเบิกอะโซะ ชมประตูที่สร้างใหม่ในปี 2023 และเดินเล่นบนถนนที่มีจุดน้ำพุเรียงราย"],["แหล่งน้ำชิราคาวะ","น้ำพุธรรมชาติในมินามิอะโซะ มองเห็นน้ำดันทรายที่ก้นสระขึ้นมา"]],"ถนนและบริเวณปากปล่องอาจปิดเนื่องจากภูเขาไฟหรือสภาพอากาศ กรุณาสอบถามพนักงานก่อนออกเดินทาง"],"gl":["คำศัพท์ของอะโซะ",[["คาลเดรา","แอ่งขนาดใหญ่ที่เกิดจากพื้นดินยุบตัวหลังการปะทุ"],["ขอบเขาด้านนอก (ไกรินซัง)","แนวเขารูปวงแหวนที่ล้อมรอบคาลเดรา"],["โยนะ","ชื่อที่ชาวอะโซะเรียกเถ้าภูเขาไฟสีดำคล้ายทรายจากนากาดาเกะ"],["โนยากิ","การเผาหญ้าแห้งช่วงต้นฤดูใบไม้ผลิ เพื่อไม่ให้ทุ่งหญ้ากลายเป็นป่า"]]]},"fr":{"b":"À propos d'Aso","t":"À propos d'Aso","tag":"Terre de feu, d'herbe et de dieux","toc":"Sommaire","st":[["380","km²","Superficie de la caldeira"],["270 000","ans","Depuis la première grande éruption"],["50 000","","Habitants dans la caldeira"]],"ch":[["Une terre née des volcans","Il n'existe pas une seule montagne appelée « mont Aso ».","Aso est une caldeira, une immense cuvette formée par quatre éruptions géantes entre environ 270 000 et 90 000 ans avant notre époque. Elle mesure environ 18 km d'est en ouest et 25 km du nord au sud. À chaque fois, le magma a jailli, laissant un vide, et le sol s'est effondré. La nuée ardente de la quatrième éruption a recouvert le nord de Kyushu et aurait traversé la mer jusqu'à Yamaguchi.","Cinq sommets se dressent au centre : Takadake, Nakadake, Nekodake, Eboshidake et Kishimadake. Ensemble, on les appelle le mont Aso. Le Takadake est le plus haut (1 592 m) et le Nakadake est toujours actif. Environ 50 000 personnes vivent dans la caldeira. Aso est devenu Géoparc mondial UNESCO en 2014.",["4","","Éruptions géantes à l'origine de la caldeira"]],["Les prairies et la vie","Les prairies d'Aso ne sont pas une nature laissée à elle-même.","Au Japon, une prairie abandonnée devient une forêt. Les prairies d'Aso, environ 22 000 hectares, sont entretenues depuis plus de 1 000 ans par trois travaux : le brûlage des herbes sèches au début du printemps (noyaki), le pâturage des bœufs et des chevaux, et la fauche. Le feu ne brûle que la surface : racines et graines restent en vie et l'herbe reverdit en un mois environ.","Le sol de cendres volcaniques est pauvre pour l'agriculture. Les habitants l'ont amélioré avec un compost d'herbe et de fumier. Ce système a été reconnu « Système ingénieux du patrimoine agricole mondial » en 2013. Les bœufs bruns des collines sont des akaushi, la race locale.",["1 000+","ans","De brûlage, de pâturage et de fauche"]],["Le pays de l'eau","On appelle Aso « la jarre d'eau de Kyushu ».","Les prairies d'Aso reçoivent plus de deux fois la moyenne des pluies du Japon. L'herbe ralentit l'eau, qui s'infiltre dans le sol volcanique et y reste en réserve. Elle alimente six grands fleuves qui traversent Kyushu et fournissent eau potable et eau agricole à plus de cinq millions de personnes.","Cette eau ressort en sources au pied des montagnes. À la source de Shirakawa, à Minami-Aso, environ 60 tonnes d'eau à 14 °C jaillissent chaque minute. La rue devant le sanctuaire d'Aso est aussi bordée de fontaines d'eau de source appelées mizuki.",["60","t/min","Débit de la source de Shirakawa"]],["Mythologie","La légende dit que la caldeira d'Aso était autrefois un grand lac.","Takeiwatatsu-no-Mikoto, le dieu qui a ouvert Aso, serait un petit-fils de l'empereur Jimmu. Pour vider le lac et créer des champs, il a ouvert le rempart extérieur d'un coup de pied. L'endroit par où l'eau s'est écoulée serait l'actuel Tateno. Les études géologiques montrent elles aussi qu'un lac occupait la caldeira et s'est vidé par la gorge de Tateno.","Le sanctuaire d'Aso, qui lui est dédié, est à la tête d'environ 500 sanctuaires Aso dans tout le Japon. Le cratère lui-même est vénéré comme un dieu. Chaque année en juin, les prêtres offrent des baguettes de papier sacré dans le cratère et prient pour le calme de la montagne.",["~500","","Sanctuaires Aso au Japon"]],["Histoire","Aso figure dans une chronique chinoise du VIIe siècle.","On a trouvé à Aso des traces de vie humaine d'il y a environ 20 000 ans, au Paléolithique. Le Livre des Sui, chronique chinoise, mentionne le feu du mont Aso : la montagne était connue au-delà de la mer depuis longtemps.","Le clan Aso, grands prêtres héréditaires du sanctuaire, était aussi une puissante famille de samouraïs du Kyushu médiéval, et ses descendants en sont toujours les prêtres principaux. La porte à étage du sanctuaire, construite en 1849, s'est effondrée lors du séisme de Kumamoto en 2016 et a été reconstruite en décembre 2023.",["VIIe","siècle","Mentionné dans le Livre des Sui"]],["Fêtes et prières","Les fêtes d'Aso suivent l'année de la culture du riz.","Au printemps on prie pour une bonne récolte, en été on veille sur le riz qui pousse, en automne on remercie. Ces rites autour du sanctuaire d'Aso ont été classés Bien culturel folklorique immatériel important du Japon en 1982.","Lors du rite du feu (hifuri shinji) en mars, on fait tournoyer des bottes d'herbe enflammées pour célébrer le mariage d'un dieu : des cercles de feu se dessinent dans la nuit. À la fête Onda, fin juillet, quatre palanquins sacrés et des femmes vêtues de blanc, les unari, parcourent les rizières vertes. À la fête Tanomi, en septembre, on offre du tir à l'arc à cheval.",["1982","","Classement national des rites agricoles"]],["Le centre de Kyushu","Aso se trouve presque au centre de Kyushu.","À l'époque d'Edo, la route de Bungo entre Kumamoto et Oita passait par Aso et servait aux seigneurs de Kumamoto pour leurs voyages à Edo. Les routes reliant Kumamoto, Oita et Miyazaki s'y croisent encore.","Aso se situe aussi au croisement d'une ligne de volcans est-ouest (Yufu, Tsurumi, Unzen) et d'une ligne nord-sud (Kirishima, Sakurajima). La région est devenue parc national en 1934, aujourd'hui parc national d'Aso-Kuju.",["1934","","Classement en parc national"]]],"sp":["À voir",[["Daikanbo","Un belvédère à 936 m sur le rempart nord. On y voit toute la caldeira et les cinq sommets, dont la silhouette est appelée le « Bouddha couché »."],["Kusasenri","Une prairie au pied de l'Eboshidake. C'est le reste d'un cratère vieux d'environ 30 000 ans, avec un étang d'eau de pluie."],["Komezuka","Un volcan conique d'environ 80 m de haut, formé il y a environ 3 000 ans, avec un creux au sommet. L'ascension est interdite."],["Cratère du Nakadake","Un cratère actif. L'accès est limité selon l'activité volcanique."],["Sanctuaire d'Aso","Le sanctuaire du dieu qui a ouvert Aso. On peut voir la porte reconstruite en 2023 et se promener dans la rue des fontaines."],["Source de Shirakawa","Une source à Minami-Aso. On voit l'eau soulever le sable du fond en jaillissant."]],"Les routes et les abords du cratère peuvent être fermés selon l'activité volcanique ou la météo. Merci de demander à notre personnel avant de partir."],"gl":["Les mots d'Aso",[["Caldeira","Grande cuvette formée quand le sol s'effondre après une éruption."],["Rempart extérieur (gairinzan)","L'anneau de montagnes qui entoure la caldeira."],["Yona","Nom local de la cendre noire et sableuse du Nakadake."],["Noyaki","Brûlage des herbes sèches au début du printemps, pour que la prairie ne devienne pas forêt."]]]},"es":{"b":"Sobre Aso","t":"Sobre Aso","tag":"Tierra de fuego, hierba y dioses","toc":"Contenido","st":[["380","km²","Superficie de la caldera"],["270.000","años","Desde la primera gran erupción"],["50.000","","Habitantes dentro de la caldera"]],"ch":[["Una tierra hecha por volcanes","No existe una sola montaña llamada «monte Aso».","Aso es una caldera, una enorme cuenca formada por cuatro erupciones gigantes ocurridas hace entre unos 270.000 y 90.000 años. Mide unos 18 km de este a oeste y 25 km de norte a sur. Cada vez, el magma salió de golpe, dejó un hueco y el suelo se hundió. El flujo de ceniza y gas ardiente de la cuarta erupción cubrió el norte de Kyushu y se cree que cruzó el mar hasta Yamaguchi.","En el centro se alzan cinco picos: Takadake, Nakadake, Nekodake, Eboshidake y Kishimadake. Juntos reciben el nombre de monte Aso. El Takadake es el más alto (1.592 m) y el Nakadake sigue activo. Unas 50.000 personas viven dentro de la caldera. Aso fue declarado Geoparque Mundial de la UNESCO en 2014.",["4","","Erupciones gigantes que formaron la caldera"]],["Las praderas y la vida","Las praderas de Aso no son naturaleza intacta.","En Japón, una pradera abandonada se convierte en bosque. Las praderas de Aso, unas 22.000 hectáreas, se mantienen desde hace más de 1.000 años con tres trabajos: la quema de la hierba seca a comienzos de primavera (noyaki), el pastoreo de vacas y caballos, y la siega. El fuego solo quema la superficie; las raíces y semillas sobreviven y el verde vuelve en cerca de un mes.","El suelo de ceniza volcánica es pobre para cultivar. La gente lo mejoró con compost de hierba y estiércol. Este sistema fue reconocido como Sistema Importante del Patrimonio Agrícola Mundial en 2013. Las vacas pardas de las colinas son akaushi, la raza local.",["1.000+","años","De quema, pastoreo y siega"]],["El país del agua","A Aso se le llama «la tinaja de agua de Kyushu».","Las praderas de Aso reciben más del doble de la lluvia media de Japón. La hierba frena el agua, que se filtra en el suelo volcánico y queda almacenada. Alimenta seis grandes ríos que recorren Kyushu y dan agua potable y de riego a más de cinco millones de personas.","Esa agua vuelve a salir en manantiales al pie de las montañas. En el manantial de Shirakawa, en Minami-Aso, brotan unas 60 toneladas de agua a 14 °C cada minuto. La calle frente al santuario de Aso también tiene fuentes de agua de manantial llamadas mizuki.",["60","t/min","Caudal del manantial de Shirakawa"]],["Mitología","La leyenda dice que la caldera de Aso fue un gran lago.","Takeiwatatsu-no-Mikoto, el dios que abrió Aso, sería nieto del emperador Jimmu. Para vaciar el lago y crear campos, abrió de una patada el borde exterior. El lugar por donde salió el agua sería el actual Tateno. Los estudios geológicos también muestran que un lago llenó la caldera y se vació por el desfiladero de Tateno.","El santuario de Aso, dedicado a él, encabeza unos 500 santuarios Aso de todo Japón. El propio cráter se venera como un dios. Cada junio, los sacerdotes ofrecen varas de papel sagrado al cráter y rezan para que la montaña esté tranquila.",["~500","","Santuarios Aso en Japón"]],["Historia","Aso aparece en una crónica china del siglo VII.","En Aso hay huellas de vida humana de hace unos 20.000 años, en el Paleolítico. El Libro de Sui, una crónica china, menciona el fuego del monte Aso: la montaña se conocía al otro lado del mar desde antiguo.","El clan Aso, sumos sacerdotes hereditarios del santuario, fue también una poderosa familia samurái del Kyushu medieval, y sus descendientes siguen al frente del santuario. La puerta de dos pisos, construida en 1849, se derrumbó en el terremoto de Kumamoto de 2016 y fue reconstruida en diciembre de 2023.",["VII","siglo","Citado en el Libro de Sui"]],["Fiestas y oración","Las fiestas de Aso siguen el año del cultivo del arroz.","En primavera se pide una buena cosecha, en verano se cuida el arroz que crece y en otoño se da las gracias. Estos ritos en torno al santuario de Aso fueron declarados Bien Cultural Folclórico Inmaterial Importante de Japón en 1982.","En el rito del fuego (hifuri shinji), en marzo, se hacen girar haces de hierba encendidos para celebrar la boda de un dios, y los círculos de fuego se dibujan en la noche. En la fiesta Onda, a finales de julio, cuatro andas sagradas y mujeres vestidas de blanco, las unari, recorren los arrozales verdes. En la fiesta Tanomi, en septiembre, se ofrece tiro con arco a caballo.",["1982","","Declaración nacional de los ritos agrícolas"]],["El centro de Kyushu","Aso está casi en el centro de Kyushu.","En el periodo Edo, el camino de Bungo entre Kumamoto y Oita pasaba por Aso y lo usaban los señores de Kumamoto en sus viajes a Edo. Las carreteras que unen Kumamoto, Oita y Miyazaki aún se cruzan aquí.","Aso también está donde una línea de volcanes de este a oeste (Yufu, Tsurumi, Unzen) se cruza con otra de norte a sur (Kirishima, Sakurajima). La zona fue declarada parque nacional en 1934, hoy Parque Nacional Aso-Kuju.",["1934","","Declaración de parque nacional"]]],"sp":["Qué ver",[["Daikanbo","Un mirador a 936 m en el borde norte. Se ve toda la caldera y los cinco picos, cuya silueta se llama el «Buda reclinado»."],["Kusasenri","Una pradera al pie del Eboshidake. Es el resto de un cráter de unos 30.000 años, con un estanque de agua de lluvia."],["Komezuka","Un volcán cónico de unos 80 m de altura, formado hace unos 3.000 años, con un hueco en la cima. No se permite subir."],["Cráter del Nakadake","Un cráter activo. El acceso se limita según la actividad volcánica."],["Santuario de Aso","El santuario del dios que abrió Aso. Se puede ver la puerta reconstruida en 2023 y pasear por la calle de las fuentes."],["Manantial de Shirakawa","Un manantial en Minami-Aso. Se ve cómo el agua levanta la arena del fondo al brotar."]],"Las carreteras y la zona del cráter pueden cerrarse por la actividad volcánica o el tiempo. Pregunte a nuestro personal antes de salir."],"gl":["Palabras de Aso",[["Caldera","Gran cuenca que se forma cuando el suelo se hunde tras una erupción."],["Borde exterior (gairinzan)","El anillo de montañas que rodea la caldera."],["Yona","Nombre local de la ceniza negra y arenosa del Nakadake."],["Noyaki","Quema de la hierba seca a comienzos de primavera para que la pradera no se vuelva bosque."]]]},"de":{"b":"Über Aso","t":"Über Aso","tag":"Land des Feuers, des Grases und der Götter","toc":"Inhalt","st":[["380","km²","Fläche der Caldera"],["270.000","Jahre","Seit dem ersten großen Ausbruch"],["50.000","","Menschen leben in der Caldera"]],"ch":[["Ein Land, das Vulkane schufen","Einen einzelnen Berg namens „Aso“ gibt es nicht.","Aso ist eine Caldera, ein riesiger Kessel, den vier gewaltige Ausbrüche vor etwa 270.000 bis 90.000 Jahren formten. Sie misst etwa 18 km von Ost nach West und 25 km von Nord nach Süd. Jedes Mal schoss Magma heraus, hinterließ einen Hohlraum, und der Boden sank ein. Der Glutstrom des vierten Ausbruchs bedeckte den Norden Kyushus und erreichte vermutlich über das Meer hinweg Yamaguchi.","In der Mitte stehen fünf Gipfel: Takadake, Nakadake, Nekodake, Eboshidake und Kishimadake. Zusammen nennt man sie den Berg Aso. Der Takadake ist mit 1.592 m der höchste, der Nakadake ist bis heute aktiv. Etwa 50.000 Menschen leben in der Caldera. Seit 2014 ist Aso ein UNESCO Global Geopark.",["4","","Große Ausbrüche formten die Caldera"]],["Grasland und Leben","Das Grasland von Aso ist keine unberührte Natur.","In Japan wird offenes Grasland von selbst zu Wald. Die rund 22.000 Hektar Grasland in Aso werden seit über 1.000 Jahren durch drei Arbeiten erhalten: das Abbrennen des trockenen Grases im Vorfrühling (Noyaki), das Weiden von Rindern und Pferden und das Mähen. Das Feuer verbrennt nur die Oberfläche; Wurzeln und Samen überleben, und nach etwa einem Monat ist alles wieder grün.","Boden aus Vulkanasche eignet sich schlecht für den Ackerbau. Die Menschen verbesserten ihn mit Kompost aus Gras und Mist. Dieses System wurde 2013 als Weltagrarkulturerbe (GIAHS) anerkannt. Die braunen Rinder auf den Hügeln sind Akaushi, die heimische Rasse.",["1.000+","Jahre","Abbrennen, Weiden und Mähen"]],["Land des Wassers","Aso wird „der Wasserkrug Kyushus“ genannt.","Auf das Grasland von Aso fällt mehr als doppelt so viel Regen wie im japanischen Durchschnitt. Das Gras bremst das Wasser, es sickert in den Vulkanboden und wird dort gespeichert. Es speist sechs große Flüsse, die durch Kyushu fließen und mehr als fünf Millionen Menschen mit Trink- und Nutzwasser versorgen.","Am Fuß der Berge tritt das Wasser als Quelle wieder aus. An der Shirakawa-Quelle in Minami-Aso steigen jede Minute etwa 60 Tonnen 14 °C kaltes Wasser auf. Auch die Straße vor dem Aso-Schrein ist von Quellwasserbrunnen gesäumt, die Mizuki heißen.",["60","t/min","Schüttung der Shirakawa-Quelle"]],["Mythologie","Der Sage nach war die Caldera von Aso einst ein großer See.","Takeiwatatsu-no-Mikoto, der Gott, der Aso erschloss, gilt als Enkel des Kaisers Jimmu. Um den See abzulassen und Ackerland zu schaffen, trat er den Außenwall auf. Die Stelle, an der das Wasser abfloss, soll das heutige Tateno sein. Auch geologische Untersuchungen zeigen, dass ein See die Caldera füllte und durch die Tateno-Schlucht abfloss.","Der ihm geweihte Aso-Schrein ist der Hauptschrein von etwa 500 Aso-Schreinen in ganz Japan. Auch der Krater selbst wird als Gottheit verehrt. Jedes Jahr im Juni bringen Priester heilige Papierstäbe in den Krater und beten, dass der Berg ruhig bleibt.",["~500","","Aso-Schreine in Japan"]],["Geschichte","Aso wird in einer chinesischen Chronik des 7. Jahrhunderts erwähnt.","Spuren menschlichen Lebens in Aso reichen etwa 20.000 Jahre zurück in die Altsteinzeit. Das chinesische Buch der Sui erwähnt das Feuer des Aso; der Berg war also schon früh jenseits des Meeres bekannt.","Der Aso-Klan, erbliche Oberpriester des Aso-Schreins, war im mittelalterlichen Kyushu auch eine mächtige Samurai-Familie; seine Nachkommen leiten den Schrein bis heute. Das zweistöckige Tor von 1849 stürzte beim Kumamoto-Erdbeben 2016 ein und wurde im Dezember 2023 wiederaufgebaut.",["7.","Jh.","Im Buch der Sui erwähnt"]],["Feste und Gebete","Die Feste von Aso folgen dem Jahr des Reisanbaus.","Im Frühling bittet man um eine gute Ernte, im Sommer wacht man über den wachsenden Reis, im Herbst dankt man. Diese Riten rund um den Aso-Schrein wurden 1982 zum Wichtigen immateriellen Volkskulturgut Japans erklärt.","Beim Feuerschwingen (Hifuri Shinji) im März schwingt man brennende Grasbündel, um die Hochzeit einer Gottheit zu feiern; in der Nacht entstehen Ringe aus Feuer. Beim Onda-Fest Ende Juli ziehen vier tragbare Schreine und weiß gekleidete Frauen, die Unari, durch die grünen Reisfelder. Beim Tanomi-Fest im September wird Bogenschießen zu Pferd dargebracht.",["1982","","Agrarriten als nationales Kulturgut"]],["Die Mitte Kyushus","Aso liegt fast genau in der Mitte Kyushus.","In der Edo-Zeit führte die Bungo-Straße zwischen Kumamoto und Oita durch Aso; die Fürsten von Kumamoto nutzten sie auf ihren Reisen nach Edo. Noch heute treffen hier die Straßen zwischen Kumamoto, Oita und Miyazaki zusammen.","Aso liegt außerdem dort, wo sich eine Vulkanreihe von Ost nach West (Yufu, Tsurumi, Unzen) mit einer von Nord nach Süd (Kirishima, Sakurajima) kreuzt. 1934 wurde das Gebiet Nationalpark, heute Aso-Kuju-Nationalpark.",["1934","","Ernennung zum Nationalpark"]]],"sp":["Sehenswertes",[["Daikanbo","Ein Aussichtspunkt auf 936 m am nördlichen Außenwall. Man sieht die ganze Caldera und die fünf Gipfel, deren Umriss „liegender Buddha“ heißt."],["Kusasenri","Grasland am Fuß des Eboshidake. Es ist der Rest eines etwa 30.000 Jahre alten Kraters mit einem Regenwasserteich."],["Komezuka","Ein etwa 80 m hoher Vulkankegel, vor etwa 3.000 Jahren entstanden, mit einer Mulde am Gipfel. Das Besteigen ist nicht erlaubt."],["Nakadake-Krater","Ein aktiver Krater. Der Zugang wird je nach vulkanischer Aktivität gesperrt."],["Aso-Schrein","Der Schrein des Gottes, der Aso erschloss. Zu sehen sind das 2023 wiederaufgebaute Tor und die Straße mit den Quellbrunnen."],["Shirakawa-Quelle","Eine Quelle in Minami-Aso. Man sieht, wie das aufsteigende Wasser den Sand am Grund bewegt."]],"Straßen und das Kratergebiet können wegen vulkanischer Aktivität oder Wetter gesperrt sein. Bitte fragen Sie vor dem Ausflug unser Personal."],"gl":["Wörter aus Aso",[["Caldera","Ein großer Kessel, der entsteht, wenn der Boden nach einem Ausbruch einsinkt."],["Außenwall (Gairinzan)","Der Ring aus Bergen rund um die Caldera."],["Yona","Der örtliche Name für die schwarze, sandige Asche des Nakadake."],["Noyaki","Abbrennen des trockenen Grases im Vorfrühling, damit das Grasland nicht zu Wald wird."]]]},"pt":{"b":"Sobre Aso","t":"Sobre Aso","tag":"Terra de fogo, capim e deuses","toc":"Sumário","st":[["380","km²","Área da caldeira"],["270.000","anos","Desde a primeira grande erupção"],["50.000","","Moradores dentro da caldeira"]],"ch":[["Uma terra feita por vulcões","Não existe uma única montanha chamada \"monte Aso\".","Aso é uma caldeira, uma enorme bacia formada por quatro erupções gigantes entre cerca de 270.000 e 90.000 anos atrás. Mede cerca de 18 km de leste a oeste e 25 km de norte a sul. A cada vez, o magma saiu de uma só vez, deixou um vazio e o solo afundou. O fluxo de cinza e gás quente da quarta erupção cobriu o norte de Kyushu e acredita-se que tenha atravessado o mar até Yamaguchi.","No centro erguem-se cinco picos: Takadake, Nakadake, Nekodake, Eboshidake e Kishimadake. Juntos são chamados de monte Aso. O Takadake é o mais alto (1.592 m) e o Nakadake continua ativo. Cerca de 50.000 pessoas vivem dentro da caldeira. Aso tornou-se Geoparque Mundial da UNESCO em 2014.",["4","","Erupções gigantes que formaram a caldeira"]],["Os campos e a vida","Os campos de Aso não são natureza intocada.","No Japão, um campo abandonado vira floresta. Os campos de Aso, cerca de 22.000 hectares, são mantidos há mais de 1.000 anos por três trabalhos: a queima do capim seco no início da primavera (noyaki), o pastoreio de bois e cavalos e a ceifa. O fogo queima só a superfície; raízes e sementes sobrevivem e o verde volta em cerca de um mês.","O solo de cinza vulcânica é pobre para a agricultura. As pessoas o melhoraram com composto de capim e esterco. Esse sistema foi reconhecido como Sistema Importante do Patrimônio Agrícola Mundial em 2013. Os bois marrons das colinas são akaushi, a raça local.",["1.000+","anos","De queima, pastoreio e ceifa"]],["Terra da água","Aso é chamado de \"o pote de água de Kyushu\".","Os campos de Aso recebem mais que o dobro da chuva média do Japão. O capim desacelera a água, que penetra no solo vulcânico e fica armazenada. Ela alimenta seis grandes rios que cortam Kyushu e fornecem água para beber e para a lavoura a mais de cinco milhões de pessoas.","Essa água volta a sair em nascentes ao pé das montanhas. Na nascente de Shirakawa, em Minami-Aso, brotam cerca de 60 toneladas de água a 14 °C por minuto. A rua em frente ao santuário de Aso também tem fontes de água de nascente chamadas mizuki.",["60","t/min","Vazão da nascente de Shirakawa"]],["Mitologia","Diz a lenda que a caldeira de Aso já foi um grande lago.","Takeiwatatsu-no-Mikoto, o deus que abriu Aso, seria neto do imperador Jimmu. Para esvaziar o lago e criar lavouras, ele abriu a borda externa com um chute. O lugar por onde a água saiu seria a atual Tateno. Os estudos geológicos também mostram que um lago ocupou a caldeira e escoou pela garganta de Tateno.","O santuário de Aso, dedicado a ele, é a sede de cerca de 500 santuários Aso em todo o Japão. A própria cratera é venerada como um deus. Todo mês de junho, os sacerdotes oferecem varas de papel sagrado à cratera e rezam para que a montanha fique calma.",["~500","","Santuários Aso no Japão"]],["História","Aso aparece em uma crônica chinesa do século VII.","Em Aso há vestígios de vida humana de cerca de 20.000 anos atrás, no Paleolítico. O Livro de Sui, crônica chinesa, menciona o fogo do monte Aso: a montanha já era conhecida do outro lado do mar.","O clã Aso, sumos sacerdotes hereditários do santuário, foi também uma poderosa família samurai do Kyushu medieval, e seus descendentes ainda dirigem o santuário. O portão de dois andares, construído em 1849, desabou no terremoto de Kumamoto de 2016 e foi reconstruído em dezembro de 2023.",["VII","século","Citado no Livro de Sui"]],["Festas e orações","As festas de Aso seguem o ano do cultivo do arroz.","Na primavera pede-se uma boa colheita, no verão cuida-se do arroz que cresce e no outono agradece-se. Esses ritos em torno do santuário de Aso foram declarados Bem Cultural Folclórico Imaterial Importante do Japão em 1982.","No rito do fogo (hifuri shinji), em março, giram-se feixes de capim em chamas para celebrar o casamento de um deus, e os círculos de fogo se desenham na noite. Na festa Onda, no fim de julho, quatro andores sagrados e mulheres vestidas de branco, as unari, percorrem os arrozais verdes. Na festa Tanomi, em setembro, oferece-se o tiro com arco a cavalo.",["1982","","Ritos agrícolas declarados bem nacional"]],["O centro de Kyushu","Aso fica quase no centro de Kyushu.","No período Edo, a estrada de Bungo entre Kumamoto e Oita passava por Aso e era usada pelos senhores de Kumamoto em suas viagens a Edo. As estradas que ligam Kumamoto, Oita e Miyazaki ainda se encontram aqui.","Aso também fica onde uma linha de vulcões de leste a oeste (Yufu, Tsurumi, Unzen) cruza outra de norte a sul (Kirishima, Sakurajima). A região tornou-se parque nacional em 1934, hoje Parque Nacional Aso-Kuju.",["1934","","Criação do parque nacional"]]],"sp":["O que ver",[["Daikanbo","Um mirante a 936 m na borda norte. Vê-se toda a caldeira e os cinco picos, cuja silhueta é chamada de \"Buda deitado\"."],["Kusasenri","Um campo ao pé do Eboshidake. É o que restou de uma cratera de cerca de 30.000 anos, com um lago de água da chuva."],["Komezuka","Um vulcão em forma de cone com cerca de 80 m de altura, formado há cerca de 3.000 anos, com uma cavidade no topo. Não é permitido subir."],["Cratera do Nakadake","Uma cratera ativa. O acesso é limitado conforme a atividade vulcânica."],["Santuário de Aso","O santuário do deus que abriu Aso. Veja o portão reconstruído em 2023 e caminhe pela rua das fontes."],["Nascente de Shirakawa","Uma nascente em Minami-Aso. Dá para ver a água levantando a areia do fundo ao brotar."]],"As estradas e a área da cratera podem ser fechadas por causa da atividade vulcânica ou do tempo. Pergunte à nossa equipe antes de sair."],"gl":["Palavras de Aso",[["Caldeira","Grande bacia formada quando o solo afunda depois de uma erupção."],["Borda externa (gairinzan)","O anel de montanhas em volta da caldeira."],["Yona","Nome local da cinza preta e arenosa do Nakadake."],["Noyaki","Queima do capim seco no início da primavera para que o campo não vire floresta."]]]},"mn":{"b":"Асогийн тухай","t":"Асогийн тухай","tag":"Гал, өвс, бурхдын орон","toc":"Агуулга","st":[["380","км²","Кальдерын талбай"],["270,000","жил","Анхны том дэлбэрэлтээс хойш"],["50,000","хүн","Кальдер дотор амьдардаг"]],"ch":[["Галт уулын бүтээсэн газар","\"Асо уул\" гэдэг ганц уул байдаггүй.","Асо бол ойролцоогоор 270,000-аас 90,000 жилийн өмнө болсон 4 удаагийн асар том дэлбэрэлтээр үүссэн том хотгор буюу кальдер юм. Зүүнээс баруун тийш 18 км орчим, хойноос урагш 25 км орчим. Дэлбэрэх бүрд газрын доорх магма нэг дор гарч хөндий үүсэж, газар доош суусан. 4 дэх дэлбэрэлтийн халуун үнс, хийн урсгал Кюшюгийн хойд хэсгийг бүрхэж, далай гатлан Ямагүчи мужид хүрсэн гэж үздэг.","Кальдерын төвд Такадакэ, Накадакэ, Нэкодакэ, Эбошидакэ, Кишимадакэ гэсэн таван оргил зэрэгцэн байдаг бөгөөд эдгээрийг хамтад нь Асо уул гэнэ. Хамгийн өндөр нь Такадакэ (1,592 м), харин Накадакэ одоо ч идэвхтэй галт уул юм. Кальдер дотор 50,000 орчим хүн амьдардаг. 2014 онд Асо ЮНЕСКО-гийн Дэлхийн геопарк болсон.",["4","удаа","Кальдерыг үүсгэсэн том дэлбэрэлт"]],["Тал нутаг ба амьдрал","Асогийн тал нутаг бол хүний гар хүрээгүй байгаль биш.","Японд өвстэй талыг зүгээр орхивол аажмаар ой болдог. Асогийн тал нутаг (22,000 орчим га) нь хаврын эхээр хатсан өвсийг шатаах (нояки), үхэр адуу бэлчээх, өвс хадах гэсэн гурван ажлыг хүмүүс мянга гаруй жил давтан хийсээр хадгалагдаж ирсэн. Гал зөвхөн гадаргыг шатаадаг тул хөрсөн дэх үндэс, үр үлдэж, сар орчмын дараа дахин ногоордог.","Галт уулын үнстэй хөрс тариаланд тохиромжгүй. Хүмүүс өвс, малын өтөг бууцаар бордоо хийж хөрсөө сайжруулж ирсэн. Энэ тогтолцоо 2013 онд \"Дэлхийн хөдөө аж ахуйн өв\"-д бүртгэгдсэн. Тал дээр харагдах хүрэн үхрийг \"акауши\" гэдэг бөгөөд Асогийн нутгийн үүлдэр юм.",["1,000+","жил","Шатаах, бэлчээх, хадах ажил"]],["Усны орон","Асог \"Кюшюгийн усны сав\" гэж нэрлэдэг.","Асогийн тал нутагт Японы дунджаас 2 дахин их бороо ордог. Өвс борооны усны урсгалыг сааруулж, ус галт уулын хөрсөнд шингэн газрын доор хуримтлагдана. Тэр ус нь Кюшюгээр урсах 6 том гол болж, 5 сая гаруй хүний ундны болон тариалангийн ус болдог.","Шингэсэн ус уулын бэлд булаг болон оргилдог. Минами-Асогийн Ширакава булгаас 14 хэмийн ус минутад 60 орчим тонн оргилдог. Асо сүмийн өмнөх гудамжинд ч \"мизүки\" гэх булгийн ус уух цэгүүд эгнэн байдаг.",["60","т/мин","Ширакава булгийн ундарга"]],["Домог","Эрт цагт Асогийн кальдер том нуур байсан гэж ярьдаг.","Асог нээсэн бурхан Такэиватацү-но-Микото нь Жимму эзэн хааны ач гэж үздэг. Тэрээр нуурын усыг гаргаж тариалангийн газар болгохын тулд гадна хүрээ уулыг өшиглөн сэтэлжээ. Ус урсан гарсан тэр газар нь одоогийн Татэно гэдэг. Кальдерт үнэхээр нуур байсан бөгөөд ус Татэногийн хавцлаар гарсан нь геологийн судалгаагаар ч тогтоогдсон.","Энэ бурхныг тахидаг Асо сүм нь Япон даяар байх 500 орчим Асо сүмийн төв сүм юм. Асод галт уулын амыг ч бурхан хэмээн хүндэлдэг. Жил бүрийн 6-р сард санваартнууд аманд ариун цаасан чимэгтэй мод өргөж, уул тайван байхыг залбирдаг.",["~500","сүм","Япон даяарх Асо сүм"]],["Түүх","Асогийн нэр 7-р зууны Хятадын түүхийн сударт ч тэмдэглэгдсэн.","Асод 20,000 орчим жилийн өмнөх хуучин чулуун зэвсгийн үеэс хүн амьдарч байсан ул мөр олдсон. Хятадын \"Сүй улсын судар\"-т Асо уулын галын тухай бичсэн байдаг нь энэ уулыг эртнээс далайн чанадад мэддэг байсныг харуулна.","Асо сүмийн тэргүүн санваартны албыг үе дамжин хашсан Асо овог дундад зууны Кюшюд хүчирхэг самурай гэр бүл байсан бөгөөд үр удам нь одоо ч сүмийг тэргүүлдэг. 1849 онд баригдсан хоёр давхар хаалга 2016 оны Кумамотогийн газар хөдлөлтөөр нурсан ч 2023 оны 12-р сард сэргээн босгогдсон.",["7","-р зуун","\"Сүй улсын судар\"-т тэмдэглэгдсэн"]],["Наадам ба залбирал","Асогийн тахилга наадам будааны тариалангийн жилийн мөчлөгийг дагадаг.","Хавар арвин ургац гуйж, зун будааны ургалтыг харж хамгаалж, намар ургацад талархдаг. Асо сүмийг төв болгосон эдгээр зан үйл 1982 онд Японы улсын чухал биет бус ардын соёлын өвд бүртгэгдсэн.","3-р сарын гал эргүүлэх ёслол (хифүри шинжи)-д бурхны хуримыг тэмдэглэн асаасан өвсний боодлыг эргүүлдэг бөгөөд шөнө галын цагаригууд давхарлан харагдана. 7-р сарын сүүлчийн Онда наадамд 4 ариун жууз болон \"үнари\" гэх цагаан хувцастай эмэгтэйчүүдийн цуваа ногоон будааны талбайг тойрдог. 9-р сарын Таноми наадамд морин дээрээс нум сум харвах ёслол өргөдөг.",["1982","он","Улсын ардын соёлын өвд бүртгэгдсэн"]],["Кюшюгийн төв","Асо Кюшюгийн бараг яг төвд оршдог.","Эдогийн үед Кумамото, Оитаг холбосон Бүнго зам Асогоор дайрч, Кумамотогийн ноёд Эдо руу явахдаа ашигладаг байв. Одоо ч Кумамото, Оита, Миязакиг холбосон замууд энд нийлдэг.","Асо нь мөн зүүнээс баруун тийш цувсан галт уулс (Юфү, Цүрүми, Үнзэн) болон хойноос урагш цувсан галт уулсын (Киришима, Сакүражима) шугам огтлолцох цэгт байрладаг. 1934 онд үндэсний цэцэрлэгт хүрээлэн болсон (одоогийн Асо-Күжү үндэсний цэцэрлэгт хүрээлэн).",["1934","он","Үндэсний цэцэрлэгт хүрээлэн болсон"]]],"sp":["Үзэх газрууд",[["Дайканбо","Хойд хүрээ уулын 936 м өндөрт байх харах цэг. Кальдер болон таван оргилыг бүтнээр нь харна. Таван оргилын дүрс хэвтэж буй Буддатай төстэй."],["Күсасэнри","Эбошидакэ уулын бэл дэх тал. 30,000 орчим жилийн өмнөх галт уулын амны үлдэгдэл бөгөөд борооны уснаас тогтсон цөөрөмтэй."],["Комэзүка","3,000 орчим жилийн өмнө үүссэн, 80 орчим м өндөр конус хэлбэрийн галт уул. Орой дээрээ хонхортой. Авирахыг хориглоно."],["Накадакэ уулын ам","Одоо ч идэвхтэй галт уулын ам. Галт уулын байдлаас хамаарч нэвтрэхийг хязгаарладаг."],["Асо сүм","Асог нээсэн бурхныг тахидаг сүм. 2023 онд сэргээсэн хаалгыг үзэж, булгийн ус бүхий гудамжаар алхаж болно."],["Ширакава булаг","Минами-Асод байх булаг. Ус ёроолын элсийг хөөрөгдөн оргилж буйг харж болно."]],"Галт уулын идэвхжил, цаг агаараас шалтгаалан зам болон галт уулын амны орчим хаагдаж болно. Явахаасаа өмнө ажилтнаас асууна уу."],"gl":["Асогийн үгс",[["Кальдер","Дэлбэрэлтийн дараа газар доош сууж үүссэн том хотгор."],["Гадна хүрээ уул (гайринзан)","Кальдерыг тойрсон цагариг хэлбэрийн уулс."],["Ёна","Накадакэгаас гардаг хар элс шиг үнсийг Асод нэрлэдэг нэр."],["Нояки","Хаврын эхээр хатсан өвсийг шатааж, тал нутгийг ой болохоос сэргийлэх ажил."]]]}};
var KJ=["火","草","水","神","史","祭","央"],EN=["Land of Fire","Grasslands & Life","Land of Water","Myth","History","Festivals & Prayer","Heart of Kyushu"];
function nn(i){return (i<9?"0":"")+(i+1);}
function num(f){return '<b>'+esc(f[0])+(f[1]?'<i>'+esc(f[1])+'</i>':'')+'</b><small>'+esc(f[2])+'</small>';}
abOpen=function(){var A=D[LG]||D.en,ph=HPI+"video/hero-poster.webp",n=A.ch.length;
  var h='<div class="a2" lang="'+esc(LG)+'"><div class="a2-top"><div class="a2-img" style="background-image:url(\''+ph+'\')"></div><div class="a2-sh"></div><div class="a2-in"><span class="a2-eye">ASO · KUMAMOTO</span><h2>阿蘇</h2><div class="a2-tag">'+esc(A.tag)+'</div></div></div>';
  h+='<div class="a2-st">'+A.st.map(function(f){return '<div>'+num(f)+'</div>';}).join("")+'</div>';
  h+='<nav class="a2-idx"><span class="a2-eye">'+esc(A.toc)+'</span>'+A.ch.map(function(c,i){return '<button type="button" data-a2="c'+i+'"><span>'+nn(i)+'</span>'+esc(c[0])+'<em>↓</em></button>';}).join("")+'<button type="button" data-a2="sp"><span>'+nn(n)+'</span>'+esc(A.sp[0])+'<em>↓</em></button><button type="button" data-a2="gl"><span>'+nn(n+1)+'</span>'+esc(A.gl[0])+'<em>↓</em></button></nav>';
  h+=A.ch.map(function(c,i){return '<section class="a2-ch" id="a2-c'+i+'"><div class="a2-hd"><span class="a2-no">'+nn(i)+'</span><span class="a2-ln"></span><span class="a2-seal">'+KJ[i]+'</span></div><h3>'+esc(c[0])+'</h3>'+(LG==="en"?"":'<div class="a2-en">'+esc(EN[i])+'</div>')+'<p class="a2-lead">'+esc(c[1])+'</p><p>'+esc(c[2])+'</p><p>'+esc(c[3])+'</p><div class="a2-fact">'+num(c[4])+'</div></section>';}).join("");
  h+='<section class="a2-ch" id="a2-sp"><div class="a2-hd"><span class="a2-no">'+nn(n)+'</span><span class="a2-ln"></span><span class="a2-seal">景</span></div><h3>'+esc(A.sp[0])+'</h3><div class="a2-sp">'+A.sp[1].map(function(s,i){return '<div><span>'+(i+1)+'</span><b>'+esc(s[0])+'</b><p>'+esc(s[1])+'</p></div>';}).join("")+'</div><p class="a2-note">'+esc(A.sp[2])+'</p></section>';
  h+='<section class="a2-ch" id="a2-gl"><div class="a2-hd"><span class="a2-no">'+nn(n+1)+'</span><span class="a2-ln"></span><span class="a2-seal">言</span></div><h3>'+esc(A.gl[0])+'</h3><dl class="a2-gl">'+A.gl[1].map(function(g){return '<dt>'+esc(g[0])+'</dt><dd>'+esc(g[1])+'</dd>';}).join("")+'</dl></section>';
  h+='<div class="a2-end"><i></i>鳴鳳堂<small>MEIHODO · ASO</small></div></div>';
  var w=ov(A.t,h);w.classList.remove("ab-mode");
  w.querySelector(".a2").addEventListener("click",function(e){var b=e.target.closest&&e.target.closest("[data-a2]");if(!b)return;var el=document.getElementById("a2-"+b.getAttribute("data-a2"));if(!el)return;var y=el.getBoundingClientRect().top-w.getBoundingClientRect().top+w.scrollTop-64;try{w.scrollTo({top:y,behavior:"smooth"});}catch(x){w.scrollTop=y;}});
};})();

(function(){
var G3T={ja:{s:["お部屋のこと","ご予約","周辺のご案内"],d:{cl:"清掃のご希望をお知らせください",dn:"清掃が不要なとき・お休み中のとき",dv:"必要なものと数をお選びください",ex:"弓道・剣道・茶道・太鼓など",ms:"お部屋でお受けいただけます",tx:"行き先と日時をお選びください",rs:"お食事・買い物・薬局・温泉",ss:"阿蘇の見どころ"},n:"スタッフが確認し、このページのメッセージでお返事します。"},
en:{s:["Your room","Reservations","Around Meihodo"],d:{cl:"Tell us when you would like cleaning",dn:"No cleaning today, or while you rest",dv:"Choose the items and how many",ex:"Kyudo, kendo, tea ceremony, taiko and more",ms:"Available in your room",tx:"Choose the destination, date and time",rs:"Dining, shopping, pharmacy, hot springs",ss:"Places to see in Aso"},n:"Our staff will check and reply in the messages on this page."},
zh:{s:["客房服务","预约","周边指南"],d:{cl:"请告知您希望的清扫安排",dn:"今日无需清扫或休息中时",dv:"请选择所需物品和数量",ex:"弓道・剑道・茶道・太鼓等",ms:"可在客房内进行",tx:"请选择目的地与日期时间",rs:"餐饮・购物・药店・温泉",ss:"阿苏的景点"},n:"工作人员确认后，将在本页面的消息中回复。"},
"zh-TW":{s:["客房服務","預約","周邊指南"],d:{cl:"請告知您希望的清掃安排",dn:"今日無需清掃或休息中時",dv:"請選擇所需物品和數量",ex:"弓道・劍道・茶道・太鼓等",ms:"可在客房內進行",tx:"請選擇目的地與日期時間",rs:"餐飲・購物・藥局・溫泉",ss:"阿蘇的景點"},n:"工作人員確認後，將在本頁面的訊息中回覆。"},
ko:{s:["객실","예약","주변 안내"],d:{cl:"원하시는 청소 내용을 알려 주세요",dn:"청소가 필요 없거나 쉬고 계실 때",dv:"필요한 물품과 수량을 선택해 주세요",ex:"궁도・검도・다도・다이코 등",ms:"객실에서 받으실 수 있습니다",tx:"목적지와 일시를 선택해 주세요",rs:"식사・쇼핑・약국・온천",ss:"아소의 볼거리"},n:"직원이 확인한 뒤 이 페이지의 메시지로 답변드립니다."}};
var AL={am:"cl",cl:"cl",bd:"dn",dn:"dn",tw:"dv",dv:"dv",ex:"ex",ms:"ms",tx:"tx",rs:"rs",ss:"ss"},GR={cl:0,dn:0,dv:0,ex:1,ms:1,tx:1,rs:2,ss:2},OR=["cl","dn","dv","ex","ms","tx","rs","ss"];
function T(){return G3T[LG]||G3T.en;}
function key(b){return b.getAttribute("data-q")||b.getAttribute("data-i")||b.getAttribute("data-x")||"";}
function dress(b,k){var t=b.querySelector(".g3-t");if(!t){t=document.createElement("span");t.className="g3-t";var ql=b.querySelector(".ql");if(!ql){ql=document.createElement("span");ql.className="ql";ql.textContent=b.textContent;b.textContent="";}
    var qi=b.querySelector(".qi");if(qi)b.insertBefore(t,qi.nextSibling);else b.appendChild(t);t.appendChild(ql);var d=document.createElement("span");d.className="g3-d";t.appendChild(d);var c=document.createElement("span");c.className="g3-c";c.textContent="›";b.appendChild(c);}
  var d2=b.querySelector(".g3-d");if(d2)d2.textContent=(T().d[k]||"");}
var G3IN={ja:["ご滞在中のご用件やご質問を、\nこちらからスタッフへお送りいただけます。","スタッフが確認しだいお返事いたします。返信はこのページに表示されます（このページを開いたままにするか、後でもう一度QRコードを読み込んでください）。"],
 en:["For any requests or questions during your stay,\nyou are welcome to message our staff here.","Our staff will reply as soon as possible. Replies appear on this page (keep this page open, or scan the QR code again later)."],
 zh:["住宿期间如有任何需要或疑问，\n欢迎通过此页面联系工作人员。","工作人员确认后会尽快回复。回复将显示在此页面（请保持此页面打开，或稍后再次扫描二维码）。"],
 "zh-TW":["住宿期間如有任何需要或疑問，\n歡迎透過此頁面聯絡工作人員。","工作人員確認後會盡快回覆。回覆將顯示在此頁面（請保持此頁面開啟，或稍後再次掃描QR碼）。"],
 ko:["머무시는 동안의 용건이나 질문은\n이 페이지에서 직원에게 보내실 수 있습니다.","직원이 확인하는 대로 답장드립니다. 답장은 이 페이지에 표시됩니다(이 페이지를 열어 두시거나, 나중에 QR 코드를 다시 읽어 주세요)."],
 th:["คุณสามารถส่งข้อความถึงพนักงานได้จากหน้านี้","คำตอบจะแสดงในหน้านี้"],
 fr:["Vous pouvez envoyer un message au personnel depuis cette page.","Les réponses s'affichent sur cette page."],
 es:["Puede enviar un mensaje al personal desde esta página.","Las respuestas aparecen en esta página."],
 pt:["Você pode enviar uma mensagem à equipe por esta página.","As respostas aparecem nesta página."],
 mn:["Энэ хуудаснаас ажилтанд мессеж илгээх боломжтой.","Хариу энэ хуудсанд харагдана."],
 de:["Sie können unserem Personal über diese Seite eine Nachricht senden.","Antworten erscheinen auf dieser Seite."]};
function g3intro(){var el=document.querySelector(".intro");if(!el)return;var t=G3IN[LG]||G3IN.en,k=LG+"|"+t[0];if(el.getAttribute("data-g3i")===k)return;el.setAttribute("data-g3i",k);el.style.textAlign="center";el.innerHTML=esc(t[0]).replace(/\n/g,"<br>")+"<small>"+esc(t[1])+"</small>";}
/* 緊急時のご案内はホームのいちばん下(Instagramの上)へ */
function g3em(box){var e=document.querySelector(".em-card");if(!e||!e.querySelector("#emb"))return;e.classList.add("g3-emc");var ig=box.querySelector(".g3-ig");if(e.parentNode!==box||(ig?e.nextSibling!==ig:box.lastChild!==e)){if(ig)box.insertBefore(e,ig);else box.appendChild(e);}}
setInterval(function(){try{g3intro();}catch(e){}},1500);
function g3ig(box){var c=box.querySelector(".g3-ig"),o=box.querySelector(".g3-igs");if(o)o.remove();
  if(!c){c=document.createElement("a");c.className="g3-ig";c.href="https://www.instagram.com/meihodo_manor";c.target="_blank";c.rel="noopener";c.setAttribute("aria-label","Instagram @meihodo_manor");
    c.innerHTML='<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17" cy="7" r=".6" fill="currentColor"/></svg><span>Instagram</span><i>@meihodo_manor</i>';box.appendChild(c);}
  if(box.lastChild!==c)box.appendChild(c);}
function g3(){var qk=$("qk");if(!qk)return;var bs=[].slice.call(qk.querySelectorAll("button")).filter(function(b){return !b.classList.contains("qk-ab")&&!b.closest(".qk-feat");});if(!bs.length)return;
  var box=qk.querySelector(".g3");if(!box){box=document.createElement("div");box.className="g3";qk.appendChild(box);}
  var cards=[];for(var i=0;i<3;i++){var s=box.querySelector('[data-g3s="'+i+'"]'),c=box.querySelector('[data-g3c="'+i+'"]');if(!s){s=document.createElement("div");s.className="g3-sec";s.setAttribute("data-g3s",i);box.appendChild(s);c=document.createElement("div");c.className="qk-b g3-card";c.setAttribute("data-g3c",i);box.appendChild(c);}s.textContent=T().s[i];cards.push(c);}
  bs.sort(function(a,b){var x=OR.indexOf(AL[key(a)]),y=OR.indexOf(AL[key(b)]);return (x<0?99:x)-(y<0?99:y);});
  bs.forEach(function(b){var k=AL[key(b)],g=(k in GR)?GR[k]:2;if(b.parentNode!==cards[g]||b.nextSibling)cards[g].appendChild(b);dress(b,k);});
  for(var j=0;j<3;j++){var e=!cards[j].querySelector("button");cards[j].style.display=e?"none":"";box.querySelector('[data-g3s="'+j+'"]').style.display=e?"none":"";}
  [].slice.call(qk.querySelectorAll(".qk-b:not(.g3-card):not(.qk-feat)")).forEach(function(x){if(!x.querySelector("button"))x.style.display="none";});
  g3em(box);g3ig(box);g3intro();
  qk.classList.add("g3on");}
function g3ov(w){if(!w)return;var plain=!w.classList.contains("ab-mode")&&!w.querySelector(".a2")&&!w.querySelector(".mh-map")&&!!w.querySelector(".em-hd.inf");w.classList.toggle("g3p",plain);if(!plain)return;
  var f=w.querySelector(".em-s");if(f&&!f.querySelector("select,input,textarea,button,img,a")&&f.querySelector("p"))f.classList.add("g3-lead");
  var p=w.querySelector("select#f-p");if(p&&p.options.length<=6&&!w.querySelector(".g3-chips")){var ch=document.createElement("div");ch.className="g3-chips";[].forEach.call(p.options,function(o){var b=document.createElement("button");b.type="button";b.textContent=o.text;if(o.selected)b.className="on";b.onclick=function(){p.value=o.value;[].forEach.call(ch.children,function(x){x.className="";});b.className="on";try{p.dispatchEvent(new Event("change",{bubbles:true}));}catch(e){}};ch.appendChild(b);});p.style.display="none";p.parentNode.insertBefore(ch,p.nextSibling);}
  try{g3map(w);}catch(e){}try{g3ms(w);}catch(e){}
  var go=w.querySelector("#f-go");if(go&&!w.querySelector(".g3-nt")){var n=document.createElement("p");n.className="g3-nt";n.textContent=T().n;go.parentNode.insertBefore(n,go.nextSibling);}}

var G3S=true;
var MEI=[32.9235488,131.0129356],CO={"菊池渓谷":[33.0029089,130.9451381],"上色見熊野座神社":[32.8537942,131.1585205],"黒川温泉":[33.0780191,131.1416136],"ごはん屋OKAGE":[32.9349649,131.0319785],"あおい食堂":[32.9348575,131.0313948],"Shokuzen家(植前家)":[32.9154431,130.9936631],"おべんとうのヒライ 阿蘇坊中店":[32.9335167,131.0706344],"阿蘇ファームランド":[32.8983225,131.006757],"道の駅阿蘇":[32.9370003,131.0808584],"内牧温泉":[32.9753412,131.0515682],"阿蘇神社":[32.9480572,131.1156802],"大観峰":[32.9963701,131.0673096],"米塚":[32.9055361,131.0445091],"草千里ヶ浜":[32.8818249,131.0533279],"阿蘇山 中岳火口":[32.8847,131.085],"白川水源":[32.8253719,131.0953099],"押戸石の丘":[33.0307871,131.0505631],"黒川温泉":[33.0780191,131.1416136],"鍋ヶ滝公園":[33.1375704,131.035374],"熊本城":[32.8061859,130.7058335],"湯布院":[33.2666644,131.3690272],"高千穂峡":[32.7012777,131.3007272],"別府":[33.3168115,131.4687384],"らーめん ぎゃん。":[32.9361786,131.0791762],"大阿蘇ラーメン 火の国":[32.9338754,131.0787488],"チュンチュンラーメン":[32.9689063,131.0459599],"乙姫ラーメン":[32.9346088,131.0420583],"尺間ラーメン":[32.9379457,131.1013958],"しんちゃんうどん":[32.9658878,131.1148076],"文吾うどん":[32.9371466,131.0967871],"馬方そば屋":[32.9303953,131.0207654],"産庵(うぶあん)":[32.9392845,131.1470732],"久木野庵":[32.8236053,131.0288927],"古民家レストラン 阿蘇はなびし":[32.9493332,131.1168692],"和み食堂":[32.9381111,131.1111874],"創作料理 いちの川":[32.9275265,131.0125392],"梅くら":[32.942616,131.0799096],"日本料理 さか本":[32.934656,131.032904],"あそ路":[32.9281206,131.0081247],"阿蘇料理 ひめ路":[32.9344804,131.0414745],"いまきん食堂":[32.9749614,131.0392853],"めしのやまいち":[32.9750637,131.0395015],"高森田楽保存会":[32.8563516,131.1579253],"高森田楽の里":[32.8363077,131.1360712],"大衆焼肉 月":[32.9746725,131.0395237],"田子山":[32.966868,131.031188],"よかよか亭 あか牛館 宮地店":[32.9378917,131.1161978],"よかよか亭 坂梨本店":[32.9413142,131.1450351],"レストラン 藤屋":[32.9376361,131.1177],"あか牛の館":[32.818265,131.0405076],"スーパーセンター トライアル 阿蘇店":[32.9400707,131.0812487],"えびすぱーな 阿蘇店":[32.9371393,131.0876149],"ホームワイド 阿蘇店":[32.9372259,131.086946],"スーパーマーケット みやはら 内牧店":[32.969159,131.04162],"ダイレックス 阿蘇店":[32.9695449,131.0503172],"道の駅 阿蘇":[32.9370003,131.0808584],"ドラッグストアコスモス 内牧店":[32.9711069,131.0478177],"ドラッグストアコスモス 阿蘇一の宮店":[32.938448,131.108797],"ドラッグストアモリ 阿蘇一の宮店":[32.9386637,131.1082419],"阿蘇坊中温泉 夢の湯":[32.9364798,131.0789391],"コスギリゾート 湯ら癒ら":[32.9334069,131.0413542],"火の山温泉 どんどこ湯":[32.9044506,130.9901239],"阿蘇内牧温泉 湯巡追荘":[32.973533,131.0371207]};
var MT={ja:{h:"鳴鳳堂からの位置",a:"阿蘇エリア",w:"広く見る",n:"「鳴」が鳴鳳堂です。番号を押すと、その場所のご案内に移ります。地図は2本の指で動かせます。",go:"ご案内を見る",loc:"鳴鳳堂からの道のりを見る",cl:"地図を閉じる"},
en:{h:"Where it is from Meihodo",a:"Aso area",w:"Wider view",n:"The dark pin is Meihodo. Tap a number to jump to that place. Use two fingers to move the map.",go:"See details",loc:"Show the route from Meihodo",cl:"Hide map"},
zh:{h:"从鸣凤堂看的位置",a:"阿苏地区",w:"更大范围",n:"深色标记为鸣凤堂。点击编号可跳转到该地点的介绍。请用两指移动地图。",go:"查看介绍",loc:"查看从鸣凤堂出发的路线",cl:"关闭地图"},
"zh-TW":{h:"從鳴鳳堂看的位置",a:"阿蘇地區",w:"更大範圍",n:"深色標記為鳴鳳堂。點擊編號可跳至該地點的介紹。請用兩指移動地圖。",go:"查看介紹",loc:"查看從鳴鳳堂出發的路線",cl:"關閉地圖"},
ko:{h:"메이호도에서 본 위치",a:"아소 지역",w:"넓게 보기",n:"짙은 색 핀이 메이호도입니다. 번호를 누르면 해당 장소 안내로 이동합니다. 지도는 두 손가락으로 움직일 수 있습니다.",go:"안내 보기",loc:"메이호도에서 가는 길 보기",cl:"지도 닫기"}};
function M(){return MT[LG]||MT.en;}
function lf(cb){if(window.L&&L.map)return cb();if(lf.q){lf.q.push(cb);return;}lf.q=[cb];var c=document.createElement("link");c.rel="stylesheet";c.href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css";document.head.appendChild(c);var s=document.createElement("script");s.src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js";s.onload=function(){var q=lf.q;lf.q=null;q.forEach(function(f){try{f();}catch(e){}});};document.head.appendChild(s);}
function nmOf(c){if(c._g3n)return c._g3n;var j=c.querySelector(".pl-j"),b=c.querySelector(".pl-hd b");return (c._g3n=((j||b||{}).textContent||"").trim());}
function g3map(w){if(!G3S||w.querySelector(".g3-map-w"))return;var cards=[].slice.call(w.querySelectorAll(".pl")),pts=[];cards.forEach(function(c){var p=CO[nmOf(c)];if(p)pts.push({c:c,p:p});});if(pts.length<2)return;
  pts.forEach(function(x){var b=x.c.querySelector(".pl-hd b");if(b&&!x.c.querySelector(".g3-no")){var s=document.createElement("span");s.className="g3-no";b.insertBefore(s,b.firstChild);}
    var a=x.c.querySelector(".pl-a");if(a&&!a.querySelector(".g3-loc")){var bt=document.createElement("button");bt.type="button";bt.className="g3-loc";bt.textContent=M().loc;bt.onclick=function(e){e.stopPropagation();var g=x.c.querySelector(".g3-gm");if(g){g.remove();bt.textContent=M().loc;return;}g=document.createElement("div");g.className="g3-gm";g.innerHTML='<iframe loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?saddr='+MEI[0]+","+MEI[1]+"&daddr="+x.p[0]+","+x.p[1]+"&hl="+encodeURIComponent(LG==="zh"?"zh-CN":LG)+'&dirflg=d&output=embed"></iframe>';x.c.appendChild(g);bt.textContent=M().cl;};a.insertBefore(bt,a.firstChild);}});
  var box=document.createElement("div");box.className="g3-map-w";box.innerHTML='<div class="g3-map-h"><b>'+esc(M().h)+'</b><button type="button" class="on" data-z="a">'+esc(M().a)+'</button><button type="button" data-z="w">'+esc(M().w)+'</button></div><div class="g3-map"></div><p class="g3-map-n">'+esc(M().n)+'</p>';
  var anchor=w.querySelector(".gn-f")||w.querySelector(".rs-note")||w.querySelector(".em-s");if(anchor&&anchor.parentNode)anchor.parentNode.insertBefore(box,anchor.nextSibling);else cards[0].parentNode.insertBefore(box,cards[0]);
  function vis(){return pts.filter(function(x){return x.c.offsetParent!==null;});}
  function renum(){vis().forEach(function(x,i){x.n=i+1;var s=x.c.querySelector(".g3-no");if(s)s.textContent=x.n;});}
  renum();
  lf(function(){var el=box.querySelector(".g3-map");if(!el||el._g3)return;el._g3=1;var touch=("ontouchstart" in window)||navigator.maxTouchPoints>0;
    var mp=L.map(el,{dragging:!touch,scrollWheelZoom:false,tap:false,zoomControl:true,attributionControl:true,zoomSnap:0.25,zoomDelta:0.5});L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png",{maxZoom:17,attribution:"&copy; OpenStreetMap contributors"}).addTo(mp);
    var lay=L.layerGroup().addTo(mp),near=[MEI],all=[MEI],mode="a";
    function dist(p){var dx=(p[1]-MEI[1])*93.4,dy=(p[0]-MEI[0])*110.6;return Math.sqrt(dx*dx+dy*dy);}
    function fit(){var b=(mode==="w"||near.length<3)?all:near;mp.invalidateSize();if(b.length<2)mp.setView(MEI,13);else mp.fitBounds(b,{padding:[22,22],maxZoom:15});}
    function draw(){renum();lay.clearLayers();near=[MEI];all=[MEI];var V=vis();
      box.querySelector('[data-z="w"]').style.display="";
      V.forEach(function(x){all.push(x.p);if(dist(x.p)<16)near.push(x.p);
        var m=L.marker(x.p,{icon:L.divIcon({className:"",html:'<div class="g3-pin">'+x.n+"</div>",iconSize:[26,26],iconAnchor:[13,13]})}).addTo(lay);
        var d=x.c.querySelector(".pl-dist"),b=x.c.querySelector(".pl-hd b"),nm=b?b.textContent.replace(/^\d+/,""):"",pop=document.createElement("div");pop.className="g3-pop";pop.innerHTML="<b>"+x.n+". "+esc(nm)+"</b><small>"+esc(d?d.textContent.replace(/\s+/g," "):"")+'</small><button type="button">'+esc(M().go)+"</button>";
        pop.querySelector("button").onclick=function(){mp.closePopup();var y=x.c.getBoundingClientRect().top-w.getBoundingClientRect().top+w.scrollTop-90;try{w.scrollTo({top:y,behavior:"smooth"});}catch(e){w.scrollTop=y;}x.c.classList.add("g3-hl");setTimeout(function(){x.c.classList.remove("g3-hl");},2200);};m.bindPopup(pop,{offset:[0,-8]});});
      L.marker(MEI,{zIndexOffset:1000,icon:L.divIcon({className:"",html:'<div class="g3-pin h">鳴</div>',iconSize:[34,34],iconAnchor:[17,17]})}).addTo(lay).bindPopup("<b>鳴鳳堂 Meihodo</b>");
      if(near.length===all.length||near.length<3){box.querySelector('[data-z="w"]').style.display="none";}
      fit();}
    draw();[300,900,2000].forEach(function(t){setTimeout(function(){if(!mp._g3u)fit();},t);});el.addEventListener("pointerdown",function(){mp._g3u=1;});
    box.querySelector(".g3-map-h").addEventListener("click",function(e){var b=e.target.closest("button");if(!b)return;[].forEach.call(this.querySelectorAll("button"),function(x){x.classList.toggle("on",x===b);});mode=b.getAttribute("data-z");fit();});
    w.addEventListener("click",function(e){var t=e.target.closest&&e.target.closest(".gn-f button");if(!t||!document.body.contains(box))return;setTimeout(function(){mp._g3u=0;draw();},30);});});}

var MSD=[["bw",[[40,5000,""],[60,7000,"a"],[90,10000,"b"],[120,13000,""]]],["ol",[[60,10000,"c"],[90,13000,"d"],[120,16000,"e"]]],["dh",[[30,4000,""],[45,5500,""],[60,7000,""]]],["ft",[[30,4500,""],[45,6000,""],[60,7500,""]]]];
var MST={ja:{n:"外部の提携店「COCORIRACU」のセラピストが、お部屋で施術いたします。ご希望の日時とコースをお知らせください。鳴鳳堂が代わりに予約をお取りします。",h:"【マッサージのリクエスト(COCORIRACU)】",p:"コース・料金",min:"分",g:{bw:"もみほぐし",ol:"オイルリンパ",dh:"ドライヘッド",ft:"フットケア"},d:{a:"全身+気になる部分",b:"コリや疲れがつらい方に",c:"背面のみ",d:"全身+重点部位",e:"ゆっくり全身"},ask:"相談したい",f:["延長は10分ごとに+¥1,000です。","オイルリンパはホホバオイルを使用します。アロマは+¥1,000です。","営業時間は10:00〜26:00、受付は23:00までです。","お支払いは現金またはクレジットカードです。","妊娠中の方は、安定期で、事前にお知らせいただいた場合のみお受けできます。"],wt:"ご予約の確定ではありません",w:"外部のお店のサービスのため、こちらはご希望(リクエスト)の受付です。混み合っているときは、ご希望の日時にお取りできない場合があります。ご予約から施術まで1時間ほどかかることもあります。結果は、このページのメッセージでお知らせします。",go:"この内容でリクエストする",nt:"予約が取れたかどうかを、このページのメッセージでお知らせします。"},
en:{n:"A therapist from our outside partner, COCORIRACU, gives the treatment in your room. Tell us the date, time and course you would like, and Meihodo will make the booking for you.",h:"[Massage request (COCORIRACU)]",p:"Courses & prices",min:" min",g:{bw:"Bodywork",ol:"Oil lymphatic",dh:"Dry head",ft:"Foot care"},d:{a:"Full body + areas of concern",b:"For stiffness and fatigue",c:"Back only",d:"Full body + focus areas",e:"Full body, unhurried"},ask:"Please advise",f:["Extensions are +¥1,000 per 10 minutes.","Oil lymphatic uses jojoba oil. Aroma add-on is +¥1,000.","Open 10:00–26:00; requests are accepted until 23:00.","Payment is by cash or credit card.","Guests who are pregnant can be treated only in the stable period and when we are told in advance."],wt:"This is not a confirmed booking",w:"The service is provided by an outside business, so this form is a request. When they are busy, we may not be able to get the date and time you asked for. It can also take about one hour from booking to treatment. We will tell you the result in the messages on this page.",go:"Send this request",nt:"We will let you know in the messages on this page whether the booking was made."},
zh:{n:"由外部合作店“COCORIRACU”的理疗师到您的客房提供服务。请告知您希望的日期、时间和项目，鸣凤堂将代您预约。",h:"【按摩预约申请(COCORIRACU)】",p:"项目与费用",min:"分钟",g:{bw:"揉捏按摩",ol:"精油淋巴按摩",dh:"干式头部按摩",ft:"足部护理"},d:{a:"全身+重点部位",b:"适合肌肉僵硬或疲劳的客人",c:"仅背面",d:"全身+重点部位",e:"全身慢速护理"},ask:"希望咨询",f:["每延长10分钟加收¥1,000。","精油淋巴按摩使用荷荷巴油。香薰选项加收¥1,000。","营业时间10:00〜26:00，受理至23:00。","支付方式为现金或信用卡。","孕妇仅限处于稳定期且事先告知的情况。"],wt:"此申请并非预约确认",w:"本服务由外部店铺提供，此处仅受理您的预约申请。繁忙时可能无法按您希望的日期时间预约。从预约到开始服务可能需要约1小时。结果将通过本页面的消息通知您。",go:"发送此申请",nt:"是否预约成功，将通过本页面的消息通知您。"},
"zh-TW":{n:"由外部合作店「COCORIRACU」的理療師到您的客房提供服務。請告知您希望的日期、時間和項目，鳴鳳堂將代您預約。",h:"【按摩預約申請(COCORIRACU)】",p:"項目與費用",min:"分鐘",g:{bw:"揉捏按摩",ol:"精油淋巴按摩",dh:"乾式頭部按摩",ft:"足部護理"},d:{a:"全身+重點部位",b:"適合肌肉僵硬或疲勞的客人",c:"僅背面",d:"全身+重點部位",e:"全身慢速護理"},ask:"希望諮詢",f:["每延長10分鐘加收¥1,000。","精油淋巴按摩使用荷荷巴油。香薰選項加收¥1,000。","營業時間10:00〜26:00，受理至23:00。","付款方式為現金或信用卡。","孕婦僅限處於穩定期且事先告知的情況。"],wt:"此申請並非預約確認",w:"本服務由外部店家提供，此處僅受理您的預約申請。繁忙時可能無法依您希望的日期時間預約。從預約到開始服務可能需要約1小時。結果將透過本頁面的訊息通知您。",go:"傳送此申請",nt:"是否預約成功，將透過本頁面的訊息通知您。"},
ko:{n:"외부 제휴점 'COCORIRACU'의 테라피스트가 객실에서 시술해 드립니다. 원하시는 일시와 코스를 알려 주시면 메이호도가 대신 예약해 드립니다.",h:"[마사지 예약 요청(COCORIRACU)]",p:"코스・요금",min:"분",g:{bw:"마사지",ol:"오일 림프 마사지",dh:"드라이 헤드",ft:"발 관리"},d:{a:"전신 + 신경 쓰이는 부위",b:"근육통이나 피로가 심하신 분께",c:"뒷면만",d:"전신 + 주요 부위",e:"천천히 전신"},ask:"상담하고 싶습니다",f:["연장은 10분마다 +¥1,000입니다.","오일 림프는 호호바 오일을 사용합니다. 아로마 옵션은 +¥1,000입니다.","영업시간은 10:00〜26:00, 접수는 23:00까지입니다.","결제는 현금 또는 신용카드입니다.","임산부는 안정기이며 사전에 알려 주신 경우에만 가능합니다."],wt:"예약 확정이 아닙니다",w:"외부 업체의 서비스이므로 이 양식은 예약 요청 접수입니다. 혼잡할 때는 원하시는 일시에 예약되지 않을 수 있습니다. 예약부터 시술까지 1시간 정도 걸릴 수 있습니다. 결과는 이 페이지의 메시지로 알려 드립니다.",go:"이 내용으로 요청하기",nt:"예약 여부를 이 페이지의 메시지로 알려 드립니다."}};
function MS(){return MST[LG]||MST.en;}
function yen(n){return "¥"+String(n).replace(/\B(?=(\d{3})+$)/g,",");}
var E2T={ja:"居合道(1時間)",en:"Iaido swordsmanship (1 hr)",zh:"居合道(1小时)","zh-TW":"居合道(1小時)",ko:"거합도(1시간)"};
var _nt3=NT;NT=function(k){if(k==="gn10")return G3GN[LG]||G3GN.en;if(k==="msH")return MS().h;if(k==="msN")return MS().n;if(k==="e2")return E2T[LG]||E2T.en;return _nt3.apply(this,arguments);};
function g3ms(w){var c=w.querySelector("select#f-c"),pr=w.querySelector("#ms-pr");if(!c||!pr||w.querySelector(".g3-pr"))return;var t=MS();
  var h='<div class="g3-pr"><h3 style="margin:0;font-size:13px;letter-spacing:.2em;color:#8a6f2c;font-weight:500">'+esc(t.p)+"</h3>",o="";
  MSD.forEach(function(g){h+="<h4>"+esc(t.g[g[0]])+"</h4><table>";o+='<optgroup label="'+esc(t.g[g[0]])+'">';g[1].forEach(function(r){var lb=t.g[g[0]]+" "+r[0]+t.min+" "+yen(r[1]);h+="<tr><td>"+r[0]+esc(t.min)+"</td><td>"+esc(r[2]?t.d[r[2]]:"")+"</td><td>"+yen(r[1])+"</td></tr>";o+="<option>"+esc(lb)+"</option>";});h+="</table>";o+="</optgroup>";});
  h+='<ul class="g3-fn">'+t.f.map(function(x){return "<li>※"+esc(x)+"</li>";}).join("")+"</ul></div>";
  var box=document.createElement("div");box.innerHTML=h;pr.parentNode.insertBefore(box.firstChild,pr);
  c.innerHTML=o+"<option>"+esc(t.ask)+"</option>";c.selectedIndex=1;
  var lb=c.closest(".tx-l"),row=lb&&lb.closest(".tx-r");if(row&&lb){row.parentNode.insertBefore(lb,row.nextSibling);}
  var go=w.querySelector("#f-go");if(go){var wn=document.createElement("div");wn.className="g3-warn";wn.innerHTML="<b>"+esc(t.wt)+"</b>"+esc(t.w);go.parentNode.insertBefore(wn,go);go.textContent=t.go;var n=w.querySelector(".g3-nt");if(!n){n=document.createElement("p");n.className="g3-nt";go.parentNode.insertBefore(n,go.nextSibling);}n.textContent=t.nt;}}
var _u3=ui;ui=function(){_u3.apply(this,arguments);try{g3();}catch(e){}};
var _o3=ov;ov=function(){var w=_o3.apply(this,arguments);try{g3ov(w);}catch(e){}return w;};
try{new MutationObserver(function(){var w=document.getElementById("em");if(w&&w.classList.contains("on")){var plain=!w.classList.contains("ab-mode")&&!w.querySelector(".a2")&&!w.querySelector(".mh-map")&&!!w.querySelector(".em-hd.inf");if(plain!==w.classList.contains("g3p")||(plain&&w.querySelector("#f-go")&&!w.querySelector(".g3-nt"))||(plain&&G3S&&w.querySelector(".pl")&&!w.querySelector(".g3-map-w")&&!w._g3t)){w._g3t=1;setTimeout(function(){w._g3t=0;},400);g3ov(w);}}}).observe(document.body,{childList:true,subtree:true});}catch(e){}
})();


/* ---- 2026-12-02 施設長の指示: 観光案内とお食事の並びの見直し(翻訳は番号で引くので、既存の並びは動かさず「隠す・末尾に足す」) ---- */
(function(){try{
  if(SS.some(function(o){return o.n==="菊池渓谷";}))return;
  SS.forEach(function(o){if(["道の駅阿蘇","内牧温泉","阿蘇ファームランド","黒川温泉"].indexOf(o.n)>=0)o.x=1;});
  SS.push({n:"菊池渓谷",ne:"Kikuchi Gorge",d:"阿蘇外輪山の北西にある渓谷。遊歩道に沿って滝や淵が続きます。入場時に清掃協力金が必要です。",de:"A gorge north-west of the Aso caldera rim, with a walking path past waterfalls and pools. A small maintenance fee is charged at the entrance.",m:40,k:24,q:"菊池渓谷"});
  SS.push({n:"上色見熊野座神社",ne:"Kamishikimi Kumanoimasu Shrine",d:"杉木立の中に、石灯籠の並ぶ石段の参道が続く神社。奥には大きな穴の開いた岩「穿戸岩」があります。",de:"A shrine reached by a stone stairway lined with lanterns through a cedar forest. Beyond it is Ugeto-iwa, a huge rock with a hole through it.",m:45,k:30,q:"上色見熊野座神社"});
  RS.push({c:9,n:"黒川温泉",ne:"Kurokawa Onsen",a:"南小国町",ae:"Minamioguni Town",d:"川沿いに旅館が並ぶ温泉郷。「入湯手形」で露天風呂の湯めぐりができます。",de:"A riverside hot-spring village. With a Nyuto-tegata pass you can visit the open-air baths of several inns.",m:51,k:37.8,q:"黒川温泉"});
  RS.push({c:10,n:"ごはん屋OKAGE",ne:"Gohan-ya OKAGE",a:"阿蘇市 永草(鳴鳳堂の近く)",ae:"Nagakusa, Aso City (near Meihodo)",d:"チキン南蛮などの定食のお店です。",de:"A set-meal restaurant; chicken nanban is one of the regular dishes.",m:5,k:2.9,q:"ごはん屋OKAGE 熊本県阿蘇市永草2567"});
  RS.push({c:10,n:"あおい食堂",ne:"Aoi Shokudo",a:"阿蘇市 永草(鳴鳳堂の近く)",ae:"Nagakusa, Aso City (near Meihodo)",d:"定食やハンバーガーなどが食べられる食堂です(昼の営業)。",de:"A diner serving set meals and burgers (open for lunch).",m:5,k:2.8,q:"あおい食堂 熊本県阿蘇市永草2659-1"});
  RS.push({c:10,n:"Shokuzen家(植前家)",ne:"Shokuzen-ya",a:"阿蘇市 赤水(鳴鳳堂の近く)",ae:"Akamizu, Aso City (near Meihodo)",d:"定食や丼ものが食べられる食堂です。",de:"A small diner serving set meals and rice bowls.",m:6,k:2.8,q:"Shokuzen家 植前家 熊本県阿蘇市赤水810-11"});
  RS.push({c:10,n:"おべんとうのヒライ 阿蘇坊中店",ne:"Obento no Hirai (Aso Bochu)",a:"阿蘇市 黒川(JR阿蘇駅の近く)",ae:"Kurokawa, Aso City (near JR Aso Station)",d:"お弁当とお惣菜のお店。店内でうどん・ラーメン・丼ものなどの食事もできます。24時間営業です。",de:"A bento and deli shop where you can also eat in: udon, ramen and rice bowls. Open 24 hours.",m:12,k:6.5,q:"おべんとうのヒライ 阿蘇坊中店 熊本県阿蘇市黒川2126"});
}catch(e){}})();
var G3GN={ja:"定食・食堂",en:"Set meals & diners",zh:"定食・食堂","zh-TW":"定食・食堂",ko:"정식・식당"};
rsCat=function(k){var G={0:[3,4,5,0,10,1,2],1:[6,7],3:[8],4:[9]}[k],HD={6:"ct1",7:"ct2",8:"ct3",9:"ct4"};
  var tabs=k===0?'<div class="gn-t gn-f"><button type="button" class="on" data-g="-1">'+esc(NT("all"))+'</button>'+G.map(function(g){return '<button type="button" data-g="'+g+'">'+esc(NT("gn"+g))+'</button>';}).join("")+'</div>':"";
  var sec=G.map(function(g){var L=[];RS.forEach(function(o,i){if(o.c===g)L.push([o,i]);});L.sort(function(a,b){return a[0].m-b[0].m;});var c=L.map(function(x){return cardH(x[0],x[1],"r",(g===3||g===5)?'<button type="button" data-r="'+x[1]+'">'+esc(NT("rsA"))+'</button>':"");}).join("");return '<section class="gn-s" data-g="'+g+'">'+((k===0||G.length>1)?'<h4 class="gn-h">'+esc(NT(HD[g]||("gn"+g)))+'</h4>':"")+c+'</section>';}).join("");
  var w=ov(NT("rc"+k),'<p class="rs-note">'+esc(NT("rn"+k))+'</p>'+tabs+sec+'<button type="button" class="rs-bk">‹ '+esc(NT("rsB"))+'</button>');
  if(tabs)w.querySelector(".gn-f").onclick=function(e){var b=e.target.closest("button");if(!b)return;var gen=b.getAttribute("data-g");this.querySelectorAll("button").forEach(function(x){x.classList.toggle("on",x===b);});w.querySelectorAll(".gn-s").forEach(function(s){s.style.display=(gen==="-1"||s.getAttribute("data-g")===gen)?"":"none";});};
  w.querySelectorAll("[data-r]").forEach(function(b){b.onclick=function(){rsBook(Number(b.getAttribute("data-r")));};});
  w.querySelector(".rs-bk").onclick=function(){rsOpen();};
  setTimeout(function(){var x=$("em-x");if(x)x.onclick=function(e){if(e){e.preventDefault();e.stopPropagation();}rsOpen();};},60);};
ssOpen=function(){var w=ov(NT("ss"),'<div class="em-s">'+VOLH()+'<p>'+esc(NT("ssN"))+'</p></div>'+SS.map(function(o,i){return [o,i];}).filter(function(x){return !x[0].x;}).sort(function(a,b){return a[0].m-b[0].m;}).map(function(x){var o=x[0],i=x[1];return cardH(o,i,"s",'<button type="button" data-s="'+i+'">'+esc(NT("ssA"))+'</button>');}).join(""));
  w.querySelectorAll("[data-s]").forEach(function(b){b.onclick=function(){var i=Number(b.getAttribute("data-s"));txOpen2(FD(SS[i],i,"s","n")+(LG!=="ja"?" ("+SS[i].n+")":""));};});};

ui();poll(true);
/* 迎賓館(b01) 設備の使い方: 本体は meihodo.com/guest/eq-b01.js (GitHub で管理) */
try{if(typeof B!=="undefined"&&(B==="b01"||B==="b02")){var s=document.createElement("script");s.src="https://www.meihodo.com/guest/eq-"+B+".js?v=20261207a";document.head.appendChild(s);}}catch(e){}
/* 清静舎 設備の使い方(2026-12-15): 本体は meihodo.com/guest/eq-seiseisha.js (GitHub で管理)。棟の名前で読む。EQSS_PUB が false の間は、住所に eqp=ss を付けた見本でだけ出す */
try{(function(){var EQSS_PUB=true,done=0;function go(){if(done)return;done=1;window.__eqSS=1;var s=document.createElement("script");s.src="https://www.meihodo.com/guest/eq-seiseisha.js?v=20261216a";document.head.appendChild(s);}function chk(n){if(n==="清静舎"&&EQSS_PUB)go();}chk(typeof NM!=="undefined"?NM:"");try{if(window.__gInfo)window.__gInfo.then(function(r){if(r&&r.ok)chk(r.nm);});}catch(e){}try{google.script.url.getLocation(function(l){if(l&&l.parameter&&l.parameter.eqp==="ss")go();});}catch(e){}})();}catch(e){}
/* ビラC〜F 設備の使い方(2026-12-19): 本体は meihodo.com/guest/eq-villa.js。EQVL_PUB が false の間は、住所に eqp=vl を付けた見本でだけ出す。true にするとビラ(b07〜b10)で写真だけの案内と入れ替わる */
try{(function(){var EQVL_PUB=true,done=0;function go(){if(done)return;done=1;window.__eqVL=1;var s=document.createElement("script");s.src="https://www.meihodo.com/guest/eq-villa.js?v=20261219b";document.head.appendChild(s);}if(EQVL_PUB&&typeof B!=="undefined"&&/^b(07|08|09|10)$/.test(B))go();try{google.script.url.getLocation(function(l){if(l&&l.parameter&&l.parameter.eqp==="vl")go();});}catch(e){}})();}catch(e){}
/* 文心館 設備の使い方(2026-12-23): 本体は meihodo.com/guest/eq-bunshinkan.js。棟の名前で読む。EQBK_PUB が false の間は、住所に eqp=bk を付けた見本でだけ出す */
try{(function(){var EQBK_PUB=false,done=0;function go(){if(done)return;done=1;window.__eqBK=1;var s=document.createElement("script");s.src="https://www.meihodo.com/guest/eq-bunshinkan.js?v=20261223a";document.head.appendChild(s);}function chk(n){if(n==="文心館"&&EQBK_PUB)go();}chk(typeof NM!=="undefined"?NM:"");try{if(window.__gInfo)window.__gInfo.then(function(r){if(r&&r.ok)chk(r.nm);});}catch(e){}try{google.script.url.getLocation(function(l){if(l&&l.parameter&&l.parameter.eqp==="bk")go();});}catch(e){}})();}catch(e){}
/* 檜の間 設備の使い方(2026-12-16): 本体は meihodo.com/guest/eq-hinokinoma.js (GitHub で管理)。棟の名前で読む。EQHN_PUB が false の間は、住所に eqp=hn を付けた見本でだけ出す */
try{(function(){var EQHN_PUB=false,done=0;function go(){if(done)return;done=1;window.__eqHN=1;var s=document.createElement("script");s.src="https://www.meihodo.com/guest/eq-hinokinoma.js?v=20261216a";document.head.appendChild(s);}function chk(n){if(n==="檜の間"&&EQHN_PUB)go();}chk(typeof NM!=="undefined"?NM:"");try{if(window.__gInfo)window.__gInfo.then(function(r){if(r&&r.ok)chk(r.nm);});}catch(e){}try{google.script.url.getLocation(function(l){if(l&&l.parameter&&l.parameter.eqp==="hn")go();});}catch(e){}})();}catch(e){}
setInterval(function(){if(!document.hidden)poll(false);},20000);
document.addEventListener("visibilitychange",function(){if(!document.hidden)poll(false);});
</script>
<? } ?>
<style>
.m .rq{display:block;margin:0 0 6px;padding:5px 9px;border-left:3px solid #c9a227;background:rgba(0,0,0,.05);border-radius:6px;font-size:12px;line-height:1.45;color:#5a5346;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:100%}
.m.g .rq{background:rgba(255,255,255,.18);color:inherit;opacity:.9}
.m .rpb{display:inline-block;margin-left:8px;padding:2px 10px;border:1px solid #d9cfba;border-radius:999px;font-size:12px;line-height:1.4;color:#7a5c12;background:#fff;cursor:pointer;vertical-align:middle}
#rebar{display:none;align-items:center;gap:8px;margin:0 0 8px;padding:7px 10px;border-left:3px solid #c9a227;background:#faf6ea;border-radius:8px;font-size:13px;color:#5a5346}
#rebar.on{display:flex!important;background:#faf6ea!important;color:#3d372c!important;border:0!important;border-left:3px solid #c9a227!important}#rebar.on span{color:#3d372c!important}#rebar.on button{color:#7a7264!important;background:none!important}#rebar span{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#rebar button{border:0;background:none;font-size:18px;line-height:1;color:#7a7264;cursor:pointer;padding:2px 6px}
</style>
<script>
(function(){
 var RE=0,W={ja:["返信","返信先"],en:["Reply","Replying to"],zh:["回复","回复"],"zh-TW":["回覆","回覆"],ko:["답장","답장 대상"],th:["ตอบกลับ","ตอบกลับถึง"],fr:["Répondre","Réponse à"],es:["Responder","Respuesta a"],de:["Antworten","Antwort auf"],pt:["Responder","Resposta a"],mn:["Хариулах","Хариулт"]};
 function w(i){var a=W[LG]||W.en;return a[i];}
 function find(at){for(var i=0;i<MS.length;i++)if(String(MS[i].at)===String(at))return MS[i];return null;}
 function cut(s){s=String(s||"").replace(/\s+/g," ");return s.length>60?s.slice(0,60)+"…":s;}
 window.draw=function(){
  var el=$("list");if(!el)return;
  if(!MS.length){el.innerHTML='<div class="empty">'+esc(T("empty"))+"</div>";return;}
  el.innerHTML=MS.map(function(m){var q=m.re?find(m.re):null;
   return '<div class="m '+m.d+'" data-at="'+m.at+'">'+(m.d==="s"?'<span class="who">'+esc(T("staff"))+"</span>":"")+(q?'<span class="rq">↩ '+esc(cut(q.t))+"</span>":"")+esc(m.t)+'<span class="t">'+tm(m.at)+(m.d==="s"?'<span class="rpb" data-rp="'+m.at+'">'+esc(w(0))+"</span>":"")+"</span></div>";}).join("");
 };
 function bar(){var b=$("rebar");if(!b){var tx=$("tx");if(!tx)return;b=document.createElement("div");b.id="rebar";var host=tx.parentNode;host.parentNode.insertBefore(b,host);}
  var q=RE?find(RE):null;if(!q){b.className="";b.innerHTML="";return;}
  b.className="on";[["background","#faf6ea"],["color","#3d372c"],["border","0"],["border-left","3px solid #c9a227"],["box-shadow","none"]].forEach(function(p){b.style.setProperty(p[0],p[1],"important");});b.innerHTML="<span style=\"color:#3d372c!important\">↩ "+esc(w(1))+": "+esc(cut(q.t))+'</span><button type="button" data-rpx="1" aria-label="×">×</button>';}
 document.addEventListener("click",function(e){var t=e.target;if(!t||!t.closest)return;var r=t.closest("[data-rp]");if(r){RE=r.getAttribute("data-rp");bar();var tx=$("tx");if(tx)tx.focus();return;}if(t.closest("[data-rpx]")){RE=0;bar();}});
 window.send=function(){
  var v=$("tx").value.trim();if(!v||busy)return;busy=true;$("send").disabled=true;var re=RE;
  google.script.run.withSuccessHandler(function(r){busy=false;$("send").disabled=false;if(r&&r.err){got(r);return;}$("tx").value="";RE=0;bar();fit();toast(T("sent"));got(r,true);})
   .withFailureHandler(function(){busy=false;$("send").disabled=false;toast(T("fail"));})
   .guestSend({b:B,k:K,text:v,lang:LG,re:re||0});
 };
 try{$("send").onclick=window.send;}catch(e){}
 try{draw();}catch(e){}
})();
</script><style>#gco{margin:16px 0 0;width:100%;background:#fff;border-radius:14px;padding:18px 18px 16px;box-shadow:0 1px 3px rgba(0,0,0,.08);color:#2f2a22;font-size:14px;line-height:1.7;box-sizing:border-box}#gco.gco-top{margin:0 0 16px;border:1.5px solid #c9a227}#gco .gco-h{font-weight:600;letter-spacing:.12em;font-size:15px;margin-bottom:8px;padding-bottom:8px;border-bottom:1px solid #eee4cf}#gco p{margin:0 0 8px}#gco .gco-s{font-size:13px;color:#6b6252}#gco .gco-b{display:block;width:100%;margin-top:6px;padding:12px;border:0;border-radius:999px;background:#c9a227;color:#fff;font:inherit;font-weight:600;letter-spacing:.06em;cursor:pointer}#gco .gco-b[disabled]{opacity:.6}#gco .gco-rv{margin:16px 0 0;padding-top:12px;border-top:1px solid #eee4cf;font-size:12.5px}#gco .gco-rv a{color:#8a7a5c;text-decoration:underline;text-underline-offset:3px}#gco .gco-q{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:6px}#gco .gco-q span{flex:1 1 100%;font-weight:600}#gco .gco-q button{flex:1;padding:11px;border-radius:999px;font:inherit;cursor:pointer}#gco .gco-y{border:0;background:#c9a227;color:#fff;font-weight:600}#gco .gco-n{border:1px solid #d9cfba;background:#fff;color:#5a5346}#gco .gco-note{margin-top:8px;font-size:13px;color:#8a5a12}#gco .gco-done{font-weight:600;color:#7a5c12}#gco .gco-th{font-size:15px;line-height:1.9;margin:0 0 12px;padding-bottom:12px;border-bottom:1px solid #eee4cf}#gco .gco-done{text-align:center;line-height:1.9;padding:6px 0}#gco{text-align:center;padding:28px 24px 24px}#gco.gco-top{margin:14px 0 14px;border:1px solid #c9a227;box-shadow:0 2px 10px rgba(150,120,40,.10)}#gco .gco-h{display:block;border:0;margin:0 0 18px;padding:0;font-size:13px;font-weight:600;letter-spacing:.28em;color:#9a7a1e}#gco .gco-h::after{content:"";display:block;width:36px;height:1px;background:#c9a227;margin:14px auto 0}#gco .gco-th{border:0;margin:0 0 20px;padding:0;font-size:16px;line-height:2.05;letter-spacing:.04em;color:#2a251d}#gco .gco-th::after{content:"";display:block;width:36px;height:1px;background:#e3d6b4;margin:20px auto 0}#gco p{font-size:13px;line-height:1.95;color:#5a5346}#gco .gco-s{margin-top:14px;font-size:12px;color:#8a8170;letter-spacing:.04em}#gco .gco-b{max-width:320px;margin:14px auto 0;padding:13px 20px;letter-spacing:.14em}#gco .gco-q{justify-content:center;max-width:340px;margin:14px auto 0}#gco .gco-q span{text-align:center}#gco .gco-done{font-size:15px;line-height:2.1;letter-spacing:.04em;color:#7a5c12}</style><script>(function(){var CO=false,DONE=false,ASK=false,BUSY=false,NOTE="",LL="";var W={"ja":{"t":"本日はご出発の日です","th":"このたびは鳴鳳堂にご滞在いただき、誠にありがとうございました。|阿蘇で過ごされた時間が、心に残るひとときとなりましたら幸いです。|またのお越しを、スタッフ一同心よりお待ちしております。","b":"チェックアウトは11時です。お手続きは不要ですので、お支度が整いましたら、そのままご出発ください。|追加のお支払いがある場合のみ、ご出発前にフロントへお立ち寄りください。","n":"ご出発の際は、こちらのボタンからお知らせください。","btn":"チェックアウトしました","q":"チェックアウトしてよろしいですか？","y":"はい","no":"いいえ","done":"ご滞在いただき、ありがとうございました。|どうぞお気をつけてお帰りください。|またのお越しを、スタッフ一同心よりお待ちしております。","day":"このボタンはご出発の日（11時頃まで）に押せます。","f":"送れませんでした。もう一度お試しください。"},"en":{"t":"Today is your departure day","th":"Thank you very much for staying with us at Meihodo.|We hope your time in Aso will stay with you as a fond memory.|All of our staff look forward to welcoming you again.","b":"Check-out is at 11:00. No check-out procedure is needed — when you are ready, please feel free to depart.|Only if you have additional charges to pay, please stop by the front desk before you leave.","n":"When you leave, please let us know with this button.","btn":"I have checked out","q":"Check out now?","y":"Yes","no":"No","done":"Thank you for staying with us.|Please have a safe journey home.|All of our staff look forward to welcoming you again.","day":"This button works on your departure day (until about 11:00).","f":"Could not send. Please try again."},"zh":{"t":"今天是您的退房日","th":"衷心感谢您此次入住鸣凤堂。|愿在阿苏度过的时光，成为您心中美好的回忆。|全体员工期待您的再次光临。","b":"退房时间为11:00。无需办理退房手续，准备好后即可直接出发。|如有需要额外支付的费用，请在出发前到前台办理。","n":"出发时，请通过此按钮告知我们。","btn":"我已退房","q":"确定退房吗？","y":"是","no":"否","done":"感谢您的入住。|祝您一路平安。|全体员工期待您的再次光临。","day":"此按钮可在退房当天（约11:00前）使用。","f":"发送失败，请重试。"},"zh-TW":{"t":"今天是您的退房日","th":"衷心感謝您此次入住鳴鳳堂。|願在阿蘇度過的時光，成為您心中美好的回憶。|全體員工期待您再次光臨。","b":"退房時間為11:00。無需辦理退房手續，準備好後即可直接出發。|如有需要額外支付的費用，請在出發前到櫃檯辦理。","n":"出發時，請透過此按鈕告知我們。","btn":"我已退房","q":"確定退房嗎？","y":"是","no":"否","done":"感謝您的入住。|祝您一路平安。|全體員工期待您再次光臨。","day":"此按鈕可在退房當天（約11:00前）使用。","f":"傳送失敗，請再試一次。"},"ko":{"t":"오늘은 출발하시는 날입니다","th":"이번에 메이호도에 머물러 주셔서 진심으로 감사드립니다.|아소에서 보내신 시간이 마음에 남는 추억이 되었기를 바랍니다.|다시 찾아 주시기를 직원 일동 진심으로 기다리겠습니다.","b":"체크아웃은 11:00입니다. 별도의 절차는 필요 없으니 준비가 되시면 그대로 출발하셔도 됩니다.|추가로 결제하실 금액이 있는 경우에만 출발 전에 프런트에 들러 주세요.","n":"출발하실 때 이 버튼으로 알려 주세요.","btn":"체크아웃했습니다","q":"체크아웃하시겠습니까?","y":"예","no":"아니요","done":"머물러 주셔서 감사합니다.|조심히 돌아가세요.|다시 찾아 주시기를 직원 일동 진심으로 기다리겠습니다.","day":"이 버튼은 출발 당일(11:00경까지) 누를 수 있습니다.","f":"보내지 못했습니다. 다시 시도해 주세요."},"th":{"t":"วันนี้เป็นวันเดินทางกลับของท่าน","th":"ขอขอบพระคุณเป็นอย่างยิ่งที่เลือกพักกับเมโฮโด|หวังว่าช่วงเวลาที่อาโสะจะเป็นความทรงจำที่ดีของท่าน|พนักงานทุกคนหวังว่าจะได้ต้อนรับท่านอีกครั้ง","b":"เวลาเช็กเอาต์คือ 11:00 น. ไม่ต้องทำขั้นตอนเช็กเอาต์ เมื่อพร้อมแล้วสามารถออกเดินทางได้เลย|หากมีค่าใช้จ่ายเพิ่มเติมที่ต้องชำระ กรุณาแวะที่เคาน์เตอร์ต้อนรับก่อนออกเดินทาง","n":"เมื่อออกเดินทาง กรุณากดปุ่มนี้เพื่อแจ้งให้เราทราบ","btn":"เช็กเอาต์แล้ว","q":"ยืนยันการเช็กเอาต์?","y":"ใช่","no":"ไม่","done":"ขอบคุณที่มาพักกับเรา|ขอให้เดินทางกลับโดยสวัสดิภาพ|พนักงานทุกคนหวังว่าจะได้ต้อนรับท่านอีกครั้ง","day":"ปุ่มนี้ใช้ได้ในวันเดินทางกลับ (จนถึงประมาณ 11:00 น.)","f":"ส่งไม่สำเร็จ กรุณาลองอีกครั้ง"}};function w(k){var a=W[LG]||W.en;return a[k];}var RVT={"ja":"ご滞在の思い出をGoogleのレビューでお聞かせください。スタッフ一同の励みになります","en":"We would love to hear about your stay in a Google review — it encourages our whole staff","zh":"欢迎在Google评价中分享您的入住回忆，这将是全体员工的鼓励","zh-TW":"歡迎在Google評價中分享您的入住回憶，這將是全體員工的鼓勵","ko":"머무르신 추억을 Google 리뷰로 들려주세요. 직원 모두에게 큰 힘이 됩니다","th":"ยินดีรับฟังความทรงจำจากการเข้าพักของท่านผ่านรีวิวบน Google ซึ่งเป็นกำลังใจให้พนักงานทุกคน"};function rv(){return '<p class="gco-rv"><a href="https://search.google.com/local/writereview?placeid=ChIJT6rBIanfQDURDlUGnWXQybI" target="_blank" rel="noopener">'+esc(RVT[LG]||RVT.en)+" ›</a></p>";}function br(s){return String(s).split("|").map(function(x){return esc(x);}).join("<br>");}function card(){var c=document.getElementById("gco");if(c)return c;var a=$("list"),b=$("tx");if(!a||!b)return null;var p=a;while(p&&!p.contains(b))p=p.parentElement;if(!p||!p.parentElement)return null;window._gcoP=p;c=document.createElement("div");c.id="gco";p.parentElement.insertBefore(c,p.nextSibling);c.onclick=click;return c;}function render(){var c=card();if(!c)return;LL=LG;if(!CO&&!DONE){c.style.display="none";c.innerHTML="";return;}c.style.display="";if(CO&&!DONE){var mc=window._gcoP;if(mc&&mc.parentElement){var it=document.querySelector(".intro"),tg=(it&&it.parentElement===mc.parentElement)?it:mc;if(c.nextSibling!==tg)mc.parentElement.insertBefore(c,tg);}c.className="gco-top";}else{c.className="";}var h='<div class="gco-h">'+esc(w("t"))+"</div>";if(DONE){c.innerHTML=h+'<p class="gco-done">'+br(w("done"))+"</p>"+rv();return;}h+='<p class="gco-th">'+br(w("th"))+"</p><p>"+br(w("b"))+'</p><p class="gco-s">'+esc(w("n"))+"</p>";if(ASK)h+='<div class="gco-q"><span>'+esc(w("q"))+'</span><button type="button" data-co="yes" class="gco-y">'+esc(w("y"))+'</button><button type="button" data-co="no" class="gco-n">'+esc(w("no"))+"</button></div>";else h+='<button type="button" data-co="go" class="gco-b"'+(BUSY?" disabled":"")+">"+esc(w("btn"))+"</button>";if(NOTE)h+='<p class="gco-note">'+esc(NOTE)+"</p>";c.innerHTML=h+rv();}function click(ev){var t=ev.target.closest("[data-co]");if(!t)return;var a=t.getAttribute("data-co");if(a==="go"){NOTE="";if(!CO){NOTE=w("day");render();return;}ASK=true;render();return;}if(a==="no"){ASK=false;render();return;}if(a==="yes"){ASK=false;BUSY=true;render();google.script.run.withSuccessHandler(function(r){BUSY=false;if(r&&r.ok){DONE=true;NOTE="";}else if(r&&r.err==="day"){NOTE=w("day");}else{NOTE=w("f");}render();}).withFailureHandler(function(){BUSY=false;NOTE=w("f");render();}).guestCheckout({b:B,k:K});}}var og=window.got;window.got=function(r){if(r&&!r.err&&("co" in r)){var n=!!r.co||!!window.__coT;if(n!==CO){CO=n;render();}}if(r&&!r.err&&r.past&&!DONE){DONE=true;render();}return og.apply(this,arguments);};setInterval(function(){if(LG!==LL||!document.getElementById("gco"))render();},600);render();try{google.script.url.getLocation(function(l){if(l&&l.parameter&&l.parameter.cotest==="1"){window.__coT=1;CO=true;render();}});}catch(e9){}})();</script><style>
.mh-sns a{white-space:nowrap;font-size:clamp(12px,3.4vw,14px)!important;gap:10px!important}
.mh-sns .ig-i{width:22px;height:22px;border-radius:6px;background:radial-gradient(circle at 30% 107%,#fdf497 0%,#fdf497 5%,#fd5949 45%,#d6249f 60%,#285aeb 90%);display:inline-flex;align-items:center;justify-content:center;flex:0 0 22px}
.mh-sns .yt-i{width:28px;height:20px;border-radius:6px;background:#ff0000;display:inline-flex;align-items:center;justify-content:center;flex:0 0 28px}
#mh-ms-ph{display:block;width:100%;aspect-ratio:3/2;object-fit:cover;border-radius:12px;margin:0 0 14px}
</style><script>
(function(){
 function sns(){document.querySelectorAll('.mh-sns a').forEach(function(a){if(a.getAttribute('data-sk'))return;var h=a.getAttribute('href')||'',sv=a.querySelector('svg');if(!sv)return;var s=document.createElement('span');if(h.indexOf('instagram')>=0){s.className='ig-i';s.innerHTML='<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.6" cy="6.4" r="1.2" fill="#fff" stroke="none"/></svg>';}else if(h.indexOf('youtube')>=0){s.className='yt-i';s.innerHTML='<svg width="12" height="12" viewBox="0 0 12 12"><path d="M3 1.5l7.5 4.5L3 10.5z" fill="#fff"/></svg>';}else return;sv.parentNode.replaceChild(s,sv);a.setAttribute('data-sk','1');});}
 function ms(){if(document.getElementById('mh-ms-ph'))return;if((document.body.textContent||'').indexOf('COCORIRACU')<0)return;var all=document.querySelectorAll('p,div,span'),el=null;for(var i=0;i<all.length;i++){var x=all[i];if(!x.children.length&&/COCORIRACU/.test(x.textContent||'')&&x.offsetParent){el=x;break;}}if(!el)return;var im=document.createElement('img');im.id='mh-ms-ph';im.src='https://www.meihodo.com/images/guest/massage.webp';im.alt='';im.decoding='async';el.parentNode.insertBefore(im,el);}
 setInterval(function(){try{sns();ms();}catch(e){}},700);
})();
</script><style>.mhab-fig{display:grid;grid-template-columns:repeat(3,1fr);margin:4px 0 22px;border-top:1px solid #d8c9a3;border-bottom:1px solid #d8c9a3}.mhab-fig>div{padding:14px 4px 12px;text-align:center}.mhab-fig>div+div{border-left:1px solid #e6dcc3}.mhab-fig b{display:block;font-size:clamp(21px,6.2vw,30px);font-weight:500;color:#8a6a1e;letter-spacing:.02em;line-height:1.2}.mhab-fig b small{font-size:.48em;margin-left:3px;letter-spacing:0}.mhab-fig span{display:block;margin-top:6px;font-size:11px;line-height:1.4;color:#7a7060;letter-spacing:.04em}.mhab p{margin:0 0 16px;font-size:clamp(15px,4vw,16px);line-height:2}.mhab .mhab-lead{font-size:clamp(16.5px,4.6vw,18px);line-height:1.95;color:#2a251d;letter-spacing:.02em}.mhab-exp{font-size:clamp(14.5px,3.9vw,15.5px)}.mhab-exp{margin:4px 0 18px;padding:14px 16px;border-left:3px solid #c9a227;background:rgba(201,162,39,.08);border-radius:0 10px 10px 0;line-height:1.95;color:#3a342a}.mhab .mhab-end{color:#6b6252}.mhab-h{text-align:center!important;letter-spacing:.12em}.mhab .mhab-exp{margin:0 0 16px;padding:0;border:0;background:none;border-radius:0;color:inherit;font-size:clamp(15px,4vw,16px);line-height:2}.mhab-h:after{content:"";display:block;width:28px;height:1px;background:#c9a227;margin:12px auto 0}.mhab .mhab-p{margin:0 0 16px}.mhab .mhab-p,.mhab .mhab-exp{font-size:clamp(15px,4vw,16px)!important;letter-spacing:.04em;line-height:2.1;text-align:justify;color:#3a342a}.mhab .mhab-lead{text-align:center!important;font-size:clamp(16.5px,4.6vw,18.5px)!important;line-height:2;letter-spacing:.08em;color:#2a251d;margin:18px 0 26px}.mhab .mhab-lead:after{content:"";display:block;width:6px;height:6px;margin:22px auto 0;border:1px solid #c9a227;transform:rotate(45deg)}.mhab .mhab-end{text-align:center!important;color:#6b6252;letter-spacing:.06em;margin:26px 0 22px}.mhab-h:after,.mhab .mhab-lead:after{display:none}.mhab .mhab-lead,.mhab .mhab-end{text-align:justify!important;font-size:clamp(15px,4vw,16px)!important;letter-spacing:.04em;line-height:2.1;color:#3a342a;margin:0 0 16px}</style><script>(function(){var F={"ja":[["56,000","㎡","敷地面積（約）"],["37","棟","日本建築"],["40","年","築いてきた歳月（約）"]],"en":[["56,000","m²","Site area (approx.)"],["37","","Japanese buildings"],["40","yrs","In the making (approx.)"]],"zh":[["56,000","㎡","占地面积（约）"],["37","栋","日式建筑"],["40","年","建造岁月（约）"]],"zh-TW":[["56,000","㎡","占地面積（約）"],["37","棟","日式建築"],["40","年","建造歲月（約）"]],"ko":[["56,000","㎡","부지 면적(약)"],["37","동","일본 건축"],["40","년","조성 기간(약)"]],"th":[["56,000","ตร.ม.","พื้นที่ (ประมาณ)"],["37","หลัง","อาคารญี่ปุ่น"],["40","ปี","ปีแห่งการสร้าง (ประมาณ)"]]};function lg(){try{return (typeof LG!=="undefined"&&F[LG])?LG:"en";}catch(e){return "en";}}function e(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");}function split(t){var p=t.split(/(?<=[。])/);if(p.length<4)p=t.split(/(?<![M][t][.])(?<=[.!?])[ ]+/);return p.map(function(x){return x.trim();}).filter(Boolean);}function run(){var all=document.querySelectorAll("p,div");for(var i=0;i<all.length;i++){var x=all[i];if(x.children.length||x.getAttribute("data-mhab")||x.closest(".mhab"))continue;var t=x.textContent||"";if(t.length<120||t.indexOf("41")<0||!/(56,000|5万6千)/.test(t))continue;var s=split(t),cl=x.className||"",f=F[lg()],box=document.createElement("div");box.className="mhab";var h0='<div class="mhab-fig">'+f.map(function(a){return "<div><b>"+e(a[0])+(a[1]?"<small>"+e(a[1])+"</small>":"")+"</b><span>"+e(a[2])+"</span></div>";}).join("")+"</div>";var h="";if(s.length>=5){h+='<div class="mhab-p mhab-lead">'+e(s[0])+'</div><div class="mhab-p">'+e(s[1]+" "+s[2]).replace(/。 /g,"。")+'</div><div class="mhab-exp">'+e(s[3])+'</div><div class="mhab-p mhab-end">'+e(s.slice(4).join(" "))+"</div>";}else{h+='<div class="mhab-p mhab-lead">'+e(t)+"</div>";}box.innerHTML=h;box.setAttribute("data-mhab","1");x.setAttribute("data-mhab","1");x.style.display="none";x.parentNode.insertBefore(box,x);var hd=box.previousElementSibling;if(hd&&!hd.getAttribute("data-mhab")&&(hd.textContent||"").trim().length<30)hd.classList.add("mhab-h");}}setInterval(function(){try{run();}catch(err){}},600);})();</script><style>#gpt{margin:4px 0 14px;padding:14px 12px;border:1px solid #e8dcc0;border-radius:12px;background:#fbf7ec;text-align:center}#gpt p{margin:0 0 10px;font-size:14px;line-height:1.7}#gpt .gpt-b{display:flex;flex-wrap:wrap;gap:6px;justify-content:center}#gpt button{min-width:64px;padding:8px 10px;border:1px solid #c9a227;border-radius:999px;background:#fff;color:#7a5c12;font:inherit;font-size:14px;cursor:pointer}#gpt button.on{background:#c9a227;color:#fff}#gpt .gpt-ok{font-weight:600;color:#7a5c12;margin:0}#gpt .gpt-ch{margin-top:6px;background:none;border:0;min-width:0;padding:4px;color:#8a7a5c;text-decoration:underline;font-size:13px}</style><script>(function(){
var W={"ja":["お支払いがございます。フロントにお越しになる時間をお選びください。","{t}頃にフロントでお待ちしております。","変更する"],"en":["You have a payment to make. Please choose when you will come to the front desk.","We will be waiting for you at the front desk around {t}.","Change"],"zh":["您有需要支付的费用，请选择来前台的时间。","我们将在{t}左右于前台等候您。","更改"],"zh-TW":["您有需要支付的費用，請選擇來櫃檯的時間。","我們將在{t}左右於櫃檯等候您。","更改"],"ko":["결제하실 금액이 있습니다. 프런트에 오실 시간을 선택해 주세요.","{t}경 프런트에서 기다리겠습니다.","변경"],"th":["ท่านมีค่าใช้จ่ายที่ต้องชำระ กรุณาเลือกเวลาที่จะมาที่เคาน์เตอร์ต้อนรับ","เราจะรอท่านที่เคาน์เตอร์ประมาณ {t} น.","เปลี่ยน"]};
var TS=["7:00","7:30","8:00","8:30","9:00","9:30","10:00","10:30","11:00"],ST=null,ED=false,BZ=false,ASKED=false;
function w(i){var a=W[typeof LG!=="undefined"?LG:"en"]||W.en;return a[i];}
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;");}
function html(){if(ST.t&&!ED)return '<p class="gpt-ok">'+esc(w(1).replace("{t}",ST.t))+'</p><button type="button" class="gpt-ch" data-gpt="ch">'+esc(w(2))+'</button>';return '<p>'+esc(w(0))+'</p><div class="gpt-b">'+TS.map(function(t){return '<button type="button" data-gpt="'+t+'"'+(t===ST.t?' class="on"':'')+'>'+t+'</button>';}).join("")+'</div>';}
function put(){var c=document.getElementById("gco");if(!c||c.style.display==="none"||!ST||!ST.due)return;var b=c.querySelector(".gco-b,.gco-q");if(!b)return;var g=document.getElementById("gpt");if(g&&g.__lg===(typeof LG!=="undefined"?LG:"")&&g.__v===(ST.t+"|"+ED)&&c.contains(g))return;if(!g||!c.contains(g)){g=document.createElement("div");g.id="gpt";g.onclick=click;}b.parentNode.insertBefore(g,b);g.innerHTML=html();g.__lg=(typeof LG!=="undefined"?LG:"");g.__v=ST.t+"|"+ED;}
function click(ev){var t=ev.target.closest("[data-gpt]");if(!t||BZ)return;var v=t.getAttribute("data-gpt");if(v==="ch"){ED=true;put();return;}BZ=true;google.script.run.withSuccessHandler(function(r){BZ=false;if(r&&r.due){ST=r;ED=false;}put();}).withFailureHandler(function(){BZ=false;}).guestPayTime({b:B,k:K,t:v});}
function ask(){if(ASKED)return;var c=document.getElementById("gco");if(!c||c.style.display==="none")return;ASKED=true;google.script.run.withSuccessHandler(function(r){ST=r||{};put();}).withFailureHandler(function(){ASKED=false;}).guestPayTime({b:B,k:K});}
setInterval(function(){ask();put();},700);})();</script><style>.em-tel.em-h{flex-wrap:wrap}.em-tel.em-h .em-d{order:-1;flex:1 1 100%;margin:0 0 4px}.em-tel.em-h .em-n{flex:1 1 auto}</style><script>(function(){function fx(){try{[].forEach.call(document.querySelectorAll("#em .em-tel:not(.em-h)"),function(a){var n=a.querySelector(".em-n"),d=a.querySelector(".em-d");if(n&&d&&(n.textContent||"").length>8)a.classList.add("em-h");});}catch(e){}}try{new MutationObserver(fx).observe(document.body,{childList:true,subtree:true});}catch(e){}fx();})();</script><script>(function(){var keep=null;function snap(){try{var x=window.L;if(x&&!x.version&&!x.map)keep=x;}catch(e){}}function fix(){try{var x=window.L;if(x&&x.version&&keep&&x!==keep){for(var k in keep){if(!(k in x))x[k]=keep[k];}}}catch(e){}}snap();try{new MutationObserver(function(ms){ms.forEach(function(m){[].forEach.call(m.addedNodes||[],function(n){if(n&&n.tagName==="SCRIPT"&&/leaflet/i.test(n.src||"")){snap();n.addEventListener("load",fix);}});});}).observe(document.documentElement,{childList:true,subtree:true});}catch(e){}setInterval(function(){snap();fix();},400);})();</script><style>.toast{top:auto!important;bottom:calc(84px + env(safe-area-inset-bottom,0px))!important;font-size:15px!important;padding:12px 20px!important;border-radius:24px!important;max-width:86vw;text-align:center;line-height:1.5}.toast.on{opacity:.96!important}</style><script>(function(){var st={k:null,g:"-1"};function em(){return document.getElementById("em");}function back(fn){setTimeout(function(){var x=document.getElementById("em-x");if(x)x.onclick=function(e){if(e){e.preventDefault();e.stopPropagation();}try{fn();}catch(_){var w=em();if(w)w.classList.remove("on");}};},160);}function sy(y){[60,260].forEach(function(t){setTimeout(function(){var w=em();if(w)w.scrollTop=y;},t);});}try{var _c=rsCat;rsCat=function(k){st.k=k;st.g="-1";return _c.apply(this,arguments);};var _b=rsBook;rsBook=function(i){var w=em(),y=w?w.scrollTop:0,k=st.k,g=st.g;var r=_b.apply(this,arguments);if(k!==null)back(function(){rsCat(k);var w2=em();if(g!=="-1"&&w2){var b=w2.querySelector(".gn-t button[data-g=\""+g+"\"]");if(b){b.click();}}st.g=g;sy(y);});return r;};var _t=txOpen2;txOpen2=function(d){var w=em(),y=w?w.scrollTop:0,on=!!(d&&w&&w.classList.contains("on")&&w.querySelector("[data-s]"));var r=_t.apply(this,arguments);if(on)back(function(){ssOpen();sy(y);});return r;};}catch(e){}document.addEventListener("click",function(e){var b=e.target&&e.target.closest?e.target.closest(".gn-t button[data-g]"):null;if(!b)return;st.g=b.getAttribute("data-g");setTimeout(function(){var w=em();if(!w)return;var ss=w.querySelectorAll(".gn-s"),f=null;for(var n=0;n<ss.length;n++){if(ss[n].style.display!=="none"){f=ss[n];break;}}if(!f)return;var top=f.getBoundingClientRect().top-w.getBoundingClientRect().top+w.scrollTop-130;if(w.scrollTop>top)w.scrollTop=Math.max(0,top);},40);},true);})();</script><style>#qk.g3on{display:flex;flex-direction:column}#qk.g3on>.g3{display:contents}#qk.g3on [data-g3s="0"]{order:-2}#qk.g3on [data-g3c="0"]{order:-1}#qk.g3on>.qk-feat{margin-top:24px!important}</style><style>.m .dn{display:block;margin-top:7px;padding-top:6px;border-top:1px solid rgba(128,128,128,.35);font-size:13px;font-weight:700;letter-spacing:.04em}</style><script>(function GDN(){try{var DL={ja:"✓ 完了しました",en:"✓ Done",zh:"✓ 已完成","zh-TW":"✓ 已完成",ko:"✓ 완료",th:"✓ เสร็จแล้ว",fr:"✓ Terminé",es:"✓ Hecho",de:"✓ Erledigt",pt:"✓ Concluído",mn:"✓ Дууссан"};var _d=draw;draw=function(){_d.apply(this,arguments);try{var els=document.getElementById("list").querySelectorAll(".m");if(els.length!==MS.length)return;for(var i=0;i<MS.length;i++){if(MS[i].d==="g"&&MS[i].dn&&!els[i].querySelector(".dn")){var sp=document.createElement("span");sp.className="dn";sp.textContent=DL[LG]||DL.en;els[i].appendChild(sp);}}}catch(e){}};try{draw();}catch(e){}}catch(e){}})();</script><style>#qk.gm5.g3on>.qk-feat{display:contents!important}#qk.gm5.g3on [data-g3s="0"]{order:10!important}#qk.gm5>.gm5-cap1{order:11}#qk.gm5.g3on [data-g3c="0"]{order:12!important}#qk.gm5>.gm5-cap2{order:13}#qk.gm5 .qk-feat>[data-i="eq"],#qk.gm5 .qk-feat>[data-i="vl"]{order:14!important}#qk.gm5>.gm5-sec{order:20}#qk.gm5 .qk-feat>button.qk-ab{order:22}#qk.gm5 .qk-feat>button.qk-ab[data-i="ab"]{order:21}#qk.gm5 .qk-feat>button.qk-ab.mp-card{order:23}#qk.gm5.g3on [data-g3s="1"]{order:30!important}#qk.gm5>.gm5-exp{order:31}#qk.gm5.g3on [data-g3c="1"]{order:32!important}#qk.gm5.g3on [data-g3s="2"]{order:40!important}#qk.gm5.g3on [data-g3c="2"]{order:41!important}#qk.gm5 .g3>.em-card{order:50}#qk.gm5 .g3>.g3-ig{order:60}#qk.gm5 .qk-feat>button.qk-ab{margin:0 0 10px!important}#qk.gm5 .qk-feat>button.qk-ab[data-i="vl"],#qk.gm5 .qk-feat>button.qk-ab[data-i="eq"]{min-height:80px!important;height:auto!important;padding-top:8px!important;padding-bottom:8px!important}#qk.gm5 .qk-feat>button.qk-ab .ql{font-size:21px!important}#qk.gm5 .qk-feat>button.qk-ab .qi{width:52px!important;height:52px!important;flex:none!important}#qk.gm5 .qk-feat>button.qk-ab .qi svg{width:25px!important;height:25px!important}#qk.gm5>.gm5-cap{font:700 11.5px/1.4 -apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP",sans-serif;color:#8a7a52;margin:2px 4px 7px;letter-spacing:.04em}#qk.gm5>.gm5-cap2{margin-top:12px}body #qk.gm5 .g3-card[data-g3c="0"]{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:8px!important;width:auto!important;max-width:none!important;background:none!important;border:0!important;box-shadow:none!important;overflow:visible!important;border-radius:0!important}body #qk.gm5 .g3-card[data-g3c="0"] button{flex-direction:column!important;justify-content:flex-start!important;gap:9px!important;padding:14px 4px 12px!important;border:1.5px solid #d9c79a!important;border-radius:14px!important;background:#fff!important;box-shadow:0 2px 0 #e6dcc0!important}body #qk.gm5 .g3-card[data-g3c="0"] button .qi{width:50px!important;height:50px!important}body #qk.gm5 .g3-card[data-g3c="0"] button .g3-t{flex:none;width:100%}body #qk.gm5 .g3-card[data-g3c="0"] button .ql{font-size:13.5px!important;line-height:1.4!important;letter-spacing:0!important;text-align:center!important;overflow-wrap:anywhere;white-space:normal!important;text-wrap:balance!important}body #qk.gm5.gm5-ja .g3-card[data-g3c="0"] button .ql{word-break:keep-all!important}body #qk.gm5 .g3-card[data-g3c="0"] button .g3-d,body #qk.gm5 .g3-card[data-g3c="0"] button .g3-c{display:none!important}body #qk.gm5 .g3-card button.gm5-hide{display:none!important}body #qk.gm5 .g3-card button.gm5-hide+button{border-top:0!important}#qk.gm5>.gm5-exp{display:flex;align-items:center;gap:14px;box-sizing:border-box;min-height:102px;padding:0 18px;margin:0 0 10px;border-radius:16px;color:#fff;cursor:pointer;overflow:hidden;-webkit-tap-highlight-color:transparent;background-color:#05070a;background-image:linear-gradient(90deg,rgba(5,7,10,1) 0%,rgba(5,7,10,.96) 34%,rgba(5,7,10,.35) 50%,rgba(5,7,10,0) 62%),url("https://www.meihodo.com/images/guest/iaido-g.webp");background-size:auto,100% auto;background-position:0 0,center 22%;background-repeat:no-repeat}#qk.gm5>.gm5-exp:active{opacity:.85}#qk.gm5 .gm5-qi{flex:none;width:52px;height:52px;border-radius:50%;border:1px solid rgba(201,168,90,.75);background:rgba(0,0,0,.35);color:#e3c877;display:grid;place-items:center}#qk.gm5 .gm5-qi svg{width:25px;height:25px}#qk.gm5 .gm5-t{flex:1;min-width:0;text-align:left}#qk.gm5 .gm5-t b{display:block;font-family:"Noto Serif JP","Hiragino Mincho ProN","Yu Mincho",serif;font-size:22px;font-weight:600;letter-spacing:.12em;line-height:1.4}#qk.gm5 .gm5-t small{display:block;font:12px/1.6 -apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP",sans-serif;color:#e8dfc8;margin-top:2px}#qk.gm5 .gm5-c{flex:none;color:#e3c877;font:20px Georgia,serif}</style><script>(function GM5(){var TX={ja:["スタッフに頼む","ご自分で調べる","阿蘇と鳴鳳堂"],en:["Ask our staff","Look it up yourself","Aso & Meihodo"],zh:["请工作人员协助","自行查看","阿苏与鸣凤堂"],"zh-TW":["請工作人員協助","自行查看","阿蘇與鳴鳳堂"],ko:["직원에게 요청","직접 확인","아소와 메이호도"],th:["ขอให้พนักงานช่วย","ดูด้วยตนเอง","อาโสะและเมโฮโด"],fr:["Demander au personnel","Consulter vous-même","Aso et Meihodo"],es:["Pedir al personal","Consultar usted mismo","Aso y Meihodo"],de:["Personal bitten","Selbst nachsehen","Aso und Meihodo"],pt:["Pedir à equipe","Consultar por conta própria","Aso e Meihodo"],mn:["Ажилтнаас хүсэх","Өөрөө харах","Асо ба Мэйходо"]};
var ASO='linear-gradient(90deg,rgba(8,14,20,.72) 0%,rgba(8,14,20,.40) 42%,rgba(8,14,20,0) 75%),url("https://www.meihodo.com/images/guest/btn-aso.webp")';
function mk(qk,cls,cn){var e=qk.querySelector(":scope > ."+cls);if(!e){e=document.createElement("div");e.className=cn+" "+cls;qk.appendChild(e);}return e;}
function run(){try{var qk=document.getElementById("qk");if(!qk||!qk.classList.contains("g3on"))return;var f=qk.querySelector(".qk-feat"),box=qk.querySelector(".g3");if(!f||!box)return;var lg="en";try{lg=LG;}catch(e0){}var t=TX[lg]||TX.en;if(!qk.classList.contains("gm5"))qk.classList.add("gm5");
var c0=box.querySelector('[data-g3c="0"]'),c1=box.querySelector('[data-g3c="1"]'),vlx=(function(){var v=f.querySelector('[data-i="vl"]');if(v){try{v.classList.remove("mp-card");v.removeAttribute("data-p");var EP={b03:["bunsinkan/DSC04894-HDR.w800.webp","center 60%"],b04:["seiseisya/DSC02702-HDR.w800.webp","center 60%"],b05:["edokan/DSC03029-HDR.w800.webp","center 100%"]}[typeof B!=="undefined"?B:""]||["guest/btn-eq.webp","center"];/* 2026-12-16 設備の使い方の帯は棟ごとの写真(施設長の指示)。ない棟は今の写真 */if((v.style.backgroundImage||"").indexOf(EP[0])<0){v.style.setProperty("background-image",'linear-gradient(90deg,rgba(20,20,20,.80) 0%,rgba(20,20,20,.42) 60%,rgba(20,20,20,.20) 100%),url("https://www.meihodo.com/images/'+EP[0]+'")',"important");v.style.setProperty("background-size","cover","important");v.style.setProperty("background-position",EP[1],"important");}var qi=v.querySelector(".qi");if(qi&&!qi.querySelector(".gm5-rc"))qi.innerHTML='<svg class="gm5-rc" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="7" y="2.5" width="10" height="19" rx="2.5"/><circle cx="12" cy="7" r="1.6"/><path d="M9.5 12h5M9.5 15h5M9.5 18h5"/></svg>';}catch(ev){}}return v;})(),eq=f.querySelector('[data-i="eq"]')||vlx,has0=!!(c0&&c0.style.display!=="none"&&c0.querySelector("button"));
var a=mk(qk,"gm5-cap1","gm5-cap");if(a.textContent!==t[0])a.textContent=t[0];var da=(has0&&eq)?"":"none";if(a.style.display!==da)a.style.display=da;
var b=mk(qk,"gm5-cap2","gm5-cap");if(b.textContent!==t[1])b.textContent=t[1];var db=eq?"":"none";if(b.style.display!==db)b.style.display=db;
var s=mk(qk,"gm5-sec","g3-sec");if(s.textContent!==t[2])s.textContent=t[2];
var ja=lg==="ja";if(qk.classList.contains("gm5-ja")!==ja)qk.classList.toggle("gm5-ja",ja);if(ja&&c0){var qs=c0.querySelectorAll(".ql");for(var w=0;w<qs.length;w++){if(qs[w].querySelector("wbr"))continue;var tt=qs[w].textContent;if(tt==="起こさないでください")qs[w].innerHTML="起こさないで<wbr>ください";else if(tt==="タオル・アメニティのお届け")qs[w].innerHTML="タオル・<wbr>アメニティの<wbr>お届け";}}
var ab=f.querySelector('button.qk-ab[data-i="ab"]');if(ab&&String(ab.style.backgroundImage||"").indexOf("btn-aso")<0){ab.style.setProperty("background-image",ASO,"important");ab.style.setProperty("background-size","cover","important");ab.style.setProperty("background-position","center","important");}
var ex=null;if(c1){var bs=c1.querySelectorAll("button");for(var i=0;i<bs.length;i++){var k=bs[i].getAttribute("data-q")||bs[i].getAttribute("data-i")||bs[i].getAttribute("data-x")||"";if(k==="ex")ex=bs[i];}}
var eb=qk.querySelector(":scope > .gm5-exp");
if(ex){if(!eb){eb=document.createElement("div");eb.className="gm5-exp";eb.setAttribute("role","button");eb.setAttribute("tabindex","0");eb.innerHTML='<span class="gm5-qi"></span><span class="gm5-t"><b></b><small></small></span><span class="gm5-c">›</span>';eb.addEventListener("click",function(){var q=document.getElementById("qk"),x=q&&q.querySelector(".g3-card button.gm5-hide");if(x)x.click();});eb.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();this.click();}});qk.appendChild(eb);var sv=ex.querySelector("svg");if(sv)eb.firstChild.appendChild(sv.cloneNode(true));}
var ql=ex.querySelector(".ql"),gd=ex.querySelector(".g3-d"),tb=eb.querySelector("b"),ts=eb.querySelector("small"),v1=ql?ql.textContent:"",v2=gd?gd.textContent:"";if(tb.textContent!==v1)tb.textContent=v1;if(ts.textContent!==v2)ts.textContent=v2;if(!ex.classList.contains("gm5-hide"))ex.classList.add("gm5-hide");if(eb.style.display!=="")eb.style.display="";
var mh=f.querySelector("button.qk-ab:not([data-i=eq])");if(mh){var hh=Math.round(mh.getBoundingClientRect().height);if(hh>40&&eb.style.minHeight!==hh+"px")eb.style.minHeight=hh+"px";}}
else if(eb&&eb.style.display!=="none"){eb.style.display="none";}}catch(e){}}
try{var _u=ui;ui=function(){_u.apply(this,arguments);run();};}catch(e1){}
setInterval(run,700);run();})();</script><style>body #gco,body #gco.gco-top{position:relative;overflow:hidden;background:#141b2b!important;color:#f4ecd8!important;border:0!important;border-radius:20px!important;box-shadow:0 14px 34px rgba(20,27,43,.28)!important;padding:0 22px 26px!important;text-align:center}body #gco::before{content:"";display:block;height:200px;margin:0 -22px;background:linear-gradient(180deg,rgba(20,27,43,0) 0%,rgba(20,27,43,.12) 55%,#141b2b 100%),url("https://www.meihodo.com/images/guest/departure.webp") center 30%/cover no-repeat}body #gco::after{content:"";position:absolute;left:8px;right:8px;top:8px;bottom:8px;border:1px solid rgba(201,168,90,.55);border-radius:14px;pointer-events:none}body #gco .gco-h{position:relative;display:block!important;border:0!important;margin:0 0 18px!important;padding:0!important;font-size:13px!important;font-weight:500!important;letter-spacing:.42em!important;color:#e3c877!important}body #gco .gco-h::before{content:"";display:block;width:150px;height:60px;margin:-6px auto 16px;background:url(https://www.meihodo.com/images/guest/logo-seal.webp) center/contain no-repeat}body #gco .gco-h::after{content:"\25c6"!important;display:block!important;width:150px!important;height:auto!important;margin:14px auto 0!important;font-size:9px;line-height:12px;letter-spacing:0;color:#c9a85a;background:linear-gradient(90deg,transparent 0,#c9a85a 36%,transparent 36%,transparent 64%,#c9a85a 64%,transparent 100%) center/100% 1px no-repeat!important}body #gco .gco-th{border:0!important;margin:0 0 20px!important;padding:0!important;font-size:17px!important;line-height:2.05!important;letter-spacing:.05em!important;color:#fff!important}body #gco .gco-th::after{display:none!important}body #gco p{color:#dcd5c3!important}body #gco p:not([class]){background:rgba(255,255,255,.06);border:1px solid rgba(201,168,90,.35);border-radius:14px;padding:14px 14px 15px!important;margin:0 0 16px!important;text-align:left;font-size:13px!important;line-height:1.9!important}body #gco .gco-s{margin:0 0 10px!important;font-size:12px!important;color:#b9b2a0!important}body #gco .gco-b{position:relative;z-index:1;display:block!important;width:100%!important;max-width:none!important;box-sizing:border-box;margin:0!important;padding:15px 10px!important;border:0!important;border-radius:999px!important;background:linear-gradient(100deg,#a8842c,#c9a54a 48%,#a8842c)!important;color:#fff!important;font-weight:700!important;font-size:15px!important;letter-spacing:.3em!important;box-shadow:0 6px 16px rgba(0,0,0,.35)!important}body #gco .gco-q{position:relative;z-index:1;justify-content:center}body #gco .gco-q span{color:#fff!important}body #gco .gco-q button{position:relative;z-index:1}body #gco .gco-y{background:linear-gradient(100deg,#a8842c,#c9a54a 48%,#a8842c)!important;color:#fff!important;border:0!important}body #gco .gco-n{background:transparent!important;color:#e8dfc8!important;border:1px solid rgba(201,168,90,.6)!important}body #gco .gco-note{color:#f0c97a!important}body #gco .gco-done{color:#fff!important;font-size:16px!important;line-height:2.05!important;letter-spacing:.04em}body #gco .gco-rv{position:relative;z-index:1;margin:20px 0 0!important;padding-top:16px!important;border-top:1px solid rgba(201,168,90,.3)!important;font-size:12.5px!important;line-height:1.9}body #gco .gco-rv a{color:#e3c877!important}body #gco .gco-rv::after{content:"\9cf4\9cf3\5802  MEIHODO";display:block;margin-top:18px;font-size:12px;letter-spacing:.3em;color:#b9b2a0}body #gco #gpt{position:relative;z-index:1;background:rgba(255,255,255,.06)!important;border:1px solid rgba(201,168,90,.35)!important;border-radius:14px!important;margin:0 0 16px!important}body #gco #gpt p{background:none!important;border:0!important;padding:0!important;margin:0 0 10px!important;text-align:center!important;color:#f4ecd8!important;font-size:14px!important;line-height:1.7!important}body #gco #gpt .gpt-ok{color:#e3c877!important;margin:0!important}body #gco #gpt button{background:transparent!important;color:#e8dfc8!important;border:1px solid rgba(201,168,90,.6)!important}body #gco #gpt button.on{background:#c9a54a!important;color:#fff!important;border-color:#c9a54a!important}body #gco #gpt .gpt-ch{border:0!important;color:#b9b2a0!important}body #gco:not([style*="display: none"]):not([style*="display:none"])+.intro{margin-top:16px!important}</style><script>(function TOUR_CLIENT_() {
  var TT = {
    ja: { t: "鳴鳳堂 施設案内ツアー", s: "スタッフがご案内します・約30分・お申し込みはこちら ›", bk: "‹ 戻る", pg: "施設案内ツアー", d: "スタッフが敷地内をご一緒に歩き、大太鼓・弓道場・武道場などの建物をご案内します。", du: "所要時間 約30分", fd: "ご希望の日", ft: "ご希望の時間", fp: "人数", fm: "ご要望・メモ(任意)", nt: "当日の体験やご予約の状況によっては、ご希望の時間にご案内できない場合がございます。その際は、このページのメッセージで別の時間をご相談させてください。", go: "この内容で申し込む", ftn: "スタッフが確認し、このページのメッセージでお返事します。", ok: "お申し込みを送りました", ng: "送信できませんでした。もう一度お試しください。", mt: "【施設案内ツアーのお申し込み】", pu: "名", lc: "ja-JP" },
    en: { t: "Meihodo Facility Tour", s: "A staff member shows you around · about 30 min · Request here ›", bk: "‹ Back", pg: "Facility Tour", d: "A staff member will walk the grounds with you and show you buildings such as the Great Drum, the kyudo hall and the martial arts hall.", du: "About 30 minutes", fd: "Preferred date", ft: "Preferred time", fp: "Number of guests", fm: "Requests / notes (optional)", nt: "Depending on the day's experiences and bookings, we may not be able to guide you at your preferred time. If so, we will suggest another time through the messages on this page.", go: "Send request", ftn: "Our staff will check and reply through the messages on this page.", ok: "Your request has been sent", ng: "Could not send. Please try again.", mt: "[Facility tour request]", pu: "", lc: "en-US" },
    zh: { t: "鸣凤堂 设施导览", s: "由工作人员带您参观・约30分钟・点此申请 ›", bk: "‹ 返回", pg: "设施导览", d: "工作人员将陪同您在园区内步行，介绍大太鼓、弓道场、武道场等建筑。", du: "所需时间 约30分钟", fd: "希望日期", ft: "希望时间", fp: "人数", fm: "需求・备注（选填）", nt: "根据当天的体验及预约情况，可能无法在您希望的时间为您导览。届时我们会通过本页面的消息与您商量其他时间。", go: "提交申请", ftn: "工作人员确认后，将通过本页面的消息回复您。", ok: "申请已发送", ng: "发送失败，请再试一次。", mt: "【设施导览申请】", pu: "人", lc: "zh-CN" },
    "zh-TW": { t: "鳴鳳堂 設施導覽", s: "由工作人員帶您參觀・約30分鐘・點此申請 ›", bk: "‹ 返回", pg: "設施導覽", d: "工作人員將陪同您在園區內步行，介紹大太鼓、弓道場、武道場等建築。", du: "所需時間 約30分鐘", fd: "希望日期", ft: "希望時間", fp: "人數", fm: "需求・備註（選填）", nt: "根據當天的體驗及預約情況，可能無法在您希望的時間為您導覽。屆時我們會透過本頁面的訊息與您商量其他時間。", go: "提交申請", ftn: "工作人員確認後，將透過本頁面的訊息回覆您。", ok: "申請已送出", ng: "傳送失敗，請再試一次。", mt: "【設施導覽申請】", pu: "人", lc: "zh-TW" },
    ko: { t: "메이호도 시설 안내 투어", s: "직원이 안내해 드립니다・약 30분・신청하기 ›", bk: "‹ 뒤로", pg: "시설 안내 투어", d: "직원이 함께 부지를 걸으며 대태고, 궁도장, 무도장 등의 건물을 안내해 드립니다.", du: "소요 시간 약 30분", fd: "희망 날짜", ft: "희망 시간", fp: "인원", fm: "요청 사항(선택)", nt: "당일 체험 및 예약 상황에 따라 희망하시는 시간에 안내해 드리지 못할 수 있습니다. 그런 경우 이 페이지의 메시지로 다른 시간을 상의드리겠습니다.", go: "신청하기", ftn: "직원이 확인 후 이 페이지의 메시지로 답변드립니다.", ok: "신청을 보냈습니다", ng: "보내지 못했습니다. 다시 시도해 주세요.", mt: "[시설 안내 투어 신청]", pu: "명", lc: "ko-KR" },
    th: { t: "ทัวร์ชมสถานที่เมโฮโด", s: "พนักงานพาชม・ประมาณ 30 นาที・ขอจองที่นี่ ›", bk: "‹ กลับ", pg: "ทัวร์ชมสถานที่", d: "พนักงานจะเดินชมพื้นที่พร้อมคุณ และแนะนำอาคารต่าง ๆ เช่น กลองใหญ่ ลานยิงธนูคิวโด และโรงฝึกศิลปะการต่อสู้", du: "ใช้เวลาประมาณ 30 นาที", fd: "วันที่ต้องการ", ft: "เวลาที่ต้องการ", fp: "จำนวนคน", fm: "คำขอเพิ่มเติม (ไม่บังคับ)", nt: "ขึ้นอยู่กับกิจกรรมและการจองในวันนั้น เราอาจไม่สามารถพาชมในเวลาที่คุณต้องการได้ หากเป็นเช่นนั้น เราจะเสนอเวลาอื่นผ่านข้อความในหน้านี้", go: "ส่งคำขอ", ftn: "พนักงานจะตรวจสอบและตอบกลับผ่านข้อความในหน้านี้", ok: "ส่งคำขอแล้ว", ng: "ส่งไม่สำเร็จ กรุณาลองอีกครั้ง", mt: "[คำขอทัวร์ชมสถานที่]", pu: " คน", lc: "th-TH" }
  };
  function L() { var l = "en"; try { l = LG; } catch (e) {} return TT[l] || TT[String(l).slice(0, 2)] || TT.en; }
  function E(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  var cs = document.createElement("style");
  cs.textContent = ".tour-bn{display:flex;gap:12px;align-items:center;width:100%;box-sizing:border-box;margin:4px 0 14px;padding:16px;border:0;border-radius:14px;background:#1c2540;color:#fff;text-align:left;cursor:pointer;font:inherit}" +
    ".tour-bn .ti{flex:0 0 42px;height:42px;border-radius:50%;border:1.5px solid #c9a45c;display:flex;align-items:center;justify-content:center;color:#c9a45c}" +
    ".tour-bn b{display:block;font-size:18px;font-weight:500;letter-spacing:.08em}.tour-bn small{display:block;margin-top:3px;font-size:12.5px;color:#ddd3bb;line-height:1.5}" +
    "#tourw{position:fixed;inset:0;z-index:70;background:#f6f3ec!important;color:#2a2a2a;color-scheme:light;overflow:auto;-webkit-overflow-scrolling:touch;display:none}#tourw.on{display:block}" +
    "#tourw .tw-in{max-width:640px;margin:0 auto;padding:14px 14px 60px}#tourw .tw-hd{display:flex;justify-content:space-between;align-items:center;padding:4px 2px 14px;border-bottom:1px solid #ddd2bd}" +
    "#tourw .tw-hd b{letter-spacing:.25em;font-weight:500;font-size:17px}#tourw .tw-x{border:1.5px solid #c8b58c;background:transparent;border-radius:20px;padding:5px 14px;font:inherit;font-size:14px;color:#333}" +
    "#tourw .tw-c{margin-top:14px;background:#fffdf8;border:1px solid #e3d8c2;border-radius:14px;padding:18px}#tourw h2{margin:0 0 6px;font-size:20px;font-weight:500;letter-spacing:.08em}" +
    "#tourw .tw-d{font-size:14px;line-height:1.8;color:#555}#tourw .tw-p{display:inline-block;margin-top:8px;background:#f3ead6;color:#8a6a2a;border-radius:12px;padding:3px 11px;font-size:13px}" +
    "#tourw label{display:block;font-size:13px;color:#8a6a2a;font-weight:700;margin:14px 0 6px}#tourw select,#tourw textarea{width:100%;box-sizing:border-box;border:1px solid #dccfb4;border-radius:10px;padding:11px 12px;font:inherit;font-size:16px;background:#fff;color:#222}" +
    "#tourw textarea{min-height:70px;resize:vertical}#tourw .tw-n{margin-top:16px;background:#f7f1e3;border-radius:10px;padding:11px 13px;font-size:13px;line-height:1.75;color:#6b5a35}" +
    "#tourw .tw-go{display:block;width:100%;margin-top:16px;border:0;border-radius:12px;background:#1c2540;color:#fff;padding:15px;font:inherit;font-size:16px;letter-spacing:.15em}#tourw .tw-go:disabled{opacity:.5}" +
    "#tourw .tw-f{margin-top:9px;text-align:center;font-size:12px;color:#777}";
  document.head.appendChild(cs);
  var ICO = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 6c3 1 15 1 18 0M5 9h14M7 9v11M17 9v11M3 6l1-2h16l1 2"/></svg>';
  function dOpts(T) {
    var o = [], now = new Date(), cut = now.getHours() * 60 + now.getMinutes() + 30;
    for (var i = 0; i < 4; i++) {
      var d = new Date(now.getFullYear(), now.getMonth(), now.getDate() + i);
      if (i === 0 && cut > 17 * 60) continue;
      var lb; try { lb = d.toLocaleDateString(T.lc, { month: "short", day: "numeric", weekday: "short" }); } catch (e) { lb = (d.getMonth() + 1) + "/" + d.getDate(); }
      o.push([i, lb]);
    }
    return o;
  }
  function tOpts(today) {
    var o = [], now = new Date(), cut = now.getHours() * 60 + now.getMinutes() + 30;
    for (var m = 9 * 60; m <= 17 * 60; m += 30) { if (today && m < cut) continue; o.push(Math.floor(m / 60) + ":" + (m % 60 ? "30" : "00")); }
    return o;
  }
  function fillT(w, T) {
    var ds = w.querySelector("#tw-d"), ts = w.querySelector("#tw-t"), cur = ts.value;
    var dl = ds.options[ds.selectedIndex], today = dl && dl.getAttribute("data-i") === "0";
    ts.innerHTML = tOpts(today).map(function (t) { return '<option' + (t === cur ? " selected" : "") + ">" + t + "</option>"; }).join("");
  }
  function open() {
    var T = L(), w = document.getElementById("tourw");
    if (!w) { w = document.createElement("div"); w.id = "tourw"; document.body.appendChild(w); }
    var ps = ""; for (var n = 1; n <= 12; n++) ps += '<option value="' + n + '"' + (n === 2 ? " selected" : "") + ">" + n + E(T.pu) + "</option>";
    w.innerHTML = '<div class="tw-in"><div class="tw-hd"><b>' + E(T.pg) + '</b><button type="button" class="tw-x">' + E(T.bk) + '</button></div><div class="tw-c"><h2>' + E(T.t) + '</h2><div class="tw-d">' + E(T.d) + '</div><span class="tw-p">' + E(T.du) + "</span>" +
      '<label for="tw-d">' + E(T.fd) + '</label><select id="tw-d">' + dOpts(T).map(function (x) { return '<option data-i="' + x[0] + '">' + E(x[1]) + "</option>"; }).join("") + "</select>" +
      '<label for="tw-t">' + E(T.ft) + '</label><select id="tw-t"></select>' +
      '<label for="tw-p">' + E(T.fp) + '</label><select id="tw-p">' + ps + "</select>" +
      '<label for="tw-m">' + E(T.fm) + '</label><textarea id="tw-m" maxlength="400"></textarea>' +
      '<div class="tw-n">' + E(T.nt) + '</div><button type="button" class="tw-go">' + E(T.go) + '</button><div class="tw-f">' + E(T.ftn) + "</div></div></div>";
    fillT(w, T);
    w.querySelector("#tw-d").onchange = function () { fillT(w, T); };
    w.querySelector(".tw-x").onclick = function () { w.classList.remove("on"); };
    var go = w.querySelector(".tw-go");
    go.onclick = function () {
      var ds = w.querySelector("#tw-d"), ts = w.querySelector("#tw-t");
      if (!ds.value || !ts.value) return;
      var m = w.querySelector("#tw-m").value.trim();
      var txt = T.mt + "\n" + T.fd + ": " + ds.value + "\n" + T.ft + ": " + ts.value + "\n" + T.fp + ": " + w.querySelector("#tw-p").value + T.pu + (m ? "\n" + T.fm + ": " + m : "");
      var bb, kk, lg; try { bb = B; kk = K; lg = LG; } catch (e) { return; }
      go.disabled = true;
      google.script.run.withSuccessHandler(function (r) {
        go.disabled = false;
        if (r && r.err) { try { toast(T.ng); } catch (e) {} return; }
        w.classList.remove("on");
        try { toast(T.ok); } catch (e) {}
        try { got(r, true); } catch (e) {}
      }).withFailureHandler(function () { go.disabled = false; try { toast(T.ng); } catch (e) {} }).guestSend({ b: bb, k: kk, text: txt, lang: lg });
    };
    w.classList.add("on"); w.scrollTop = 0;
  }
  function run() {
    try {
      var em = document.getElementById("em"); if (!em) return;
      var host = em.querySelector(".mp-host"), bn = em.querySelector(".tour-bn"), T = L();
      if (!host) return;
      if (!bn) { bn = document.createElement("button"); bn.type = "button"; bn.className = "tour-bn"; bn.onclick = open; host.parentNode.insertBefore(bn, host); }
      if (bn.getAttribute("data-l") !== T.lc) { bn.setAttribute("data-l", T.lc); bn.innerHTML = '<span class="ti">' + ICO + "</span><span><b>" + E(T.t) + "</b><small>" + E(T.s) + "</small></span>"; }
    } catch (e) {}
  }
  setInterval(run, 700); run();
})();</script><script>(function GAL_CLIENT_() {
  var TT = {
    ja: { wt: "今日の阿蘇", tm: "明日", rp: "降水", gh: "横にめくって見られます・押すと大きく表示", lc: "ja-JP" },
    en: { wt: "Aso today", tm: "Tomorrow", rp: "Rain", gh: "Swipe to see more · tap to enlarge", lc: "en-US" },
    zh: { wt: "今日阿苏", tm: "明天", rp: "降水", gh: "左右滑动浏览・点击放大", lc: "zh-CN" },
    "zh-TW": { wt: "今日阿蘇", tm: "明天", rp: "降雨", gh: "左右滑動瀏覽・點擊放大", lc: "zh-TW" },
    ko: { wt: "오늘의 아소", tm: "내일", rp: "강수", gh: "옆으로 넘겨 보세요・누르면 크게 보기", lc: "ko-KR" },
    th: { wt: "อาโซวันนี้", tm: "พรุ่งนี้", rp: "ฝน", gh: "ปัดเพื่อดูเพิ่ม・แตะเพื่อขยาย", lc: "th-TH" }
  };
  var WX = {
    ja: [["快晴", "☀️"], ["晴れ", "🌤️"], ["くもり", "☁️"], ["霧", "🌫️"], ["小雨", "🌦️"], ["雨", "🌧️"], ["雪", "❄️"], ["にわか雨", "🌦️"], ["にわか雪", "🌨️"], ["雷雨", "⛈️"]],
    en: ["Clear", "Mostly clear", "Cloudy", "Fog", "Drizzle", "Rain", "Snow", "Showers", "Snow showers", "Thunderstorm"],
    zh: ["晴", "晴间多云", "多云", "雾", "小雨", "雨", "雪", "阵雨", "阵雪", "雷雨"],
    "zh-TW": ["晴", "晴時多雲", "多雲", "霧", "毛毛雨", "雨", "雪", "陣雨", "陣雪", "雷雨"],
    ko: ["맑음", "대체로 맑음", "흐림", "안개", "이슬비", "비", "눈", "소나기", "눈 소나기", "뇌우"],
    th: ["แจ่มใส", "มีเมฆบางส่วน", "มีเมฆมาก", "หมอก", "ฝนปรอย", "ฝน", "หิมะ", "ฝนตกเป็นช่วง", "หิมะตกเป็นช่วง", "พายุฝนฟ้าคะนอง"]
  };
  function lg() { var l = "en"; try { l = LG; } catch (e) {} return TT[l] ? l : (TT[String(l).slice(0, 2)] ? String(l).slice(0, 2) : "en"); }
  function E(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function wi(c) { c = Number(c); return c === 0 ? 0 : c <= 2 ? 1 : c === 3 ? 2 : c <= 48 ? 3 : c <= 57 ? 4 : c <= 67 ? 5 : c <= 77 ? 6 : c <= 82 ? 7 : c <= 86 ? 8 : 9; }
  function wl(c) { var i = wi(c), l = lg(), a = WX[l] || WX.en; return { ic: SV[i], tx: l === "ja" ? WX.ja[i][0] : a[i] }; }
  var cs = document.createElement("style");
  cs.textContent = ".gx-wx+.intro{margin-top:12px!important}.gx-wx>div:nth-child(2){flex:1 1 auto;min-width:0}.gx-wx .m small{white-space:nowrap}.gx-wx{display:flex;align-items:center;gap:12px;margin:-64px 0 0;position:relative;z-index:3;box-shadow:0 6px 18px rgba(0,0,0,.12)!important;background:#fff;border:1px solid #e6dcc6;border-radius:14px;padding:12px 14px;box-shadow:0 3px 10px rgba(0,0,0,.05);color:#2a2a2a}" +
    ".gx-wx .ic{font-size:30px;line-height:1}.gx-wx .t{font-size:12px;color:#8a7a55;letter-spacing:.08em}.gx-wx .m{font-size:18px}.gx-wx .m small{font-size:13px;color:#555;margin-left:6px}" +
    ".gx-wx .tm{margin-left:auto;border-left:1px solid #eee3cc;padding-left:12px;font-size:12.5px;color:#555;text-align:center;line-height:1.6;white-space:nowrap}" +
    ".gx-gl{margin:26px 0 6px}" +
    ".gx-sc{display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;padding:2px 2px 8px;scrollbar-width:none}.gx-sc::-webkit-scrollbar{display:none}" +
    ".gx-it{flex:0 0 78%;max-width:300px;scroll-snap-align:start;border-radius:12px;overflow:hidden;background:#fff;box-shadow:0 2px 8px rgba(0,0,0,.08);border:0;padding:0;text-align:left;font:inherit;cursor:pointer}" +
    ".gx-it .im{height:190px;background:#e9e2d2 center/cover no-repeat}.gx-it p{margin:0;padding:9px 11px;font-size:14px;color:#2a2a2a}" +
    ".gx-h{text-align:center;font-size:12px;color:#8a8a8a;margin-top:4px}" +
    "#gx-lb{position:fixed;inset:0;z-index:80;background:rgba(10,12,20,.92);display:none;align-items:center;justify-content:center;flex-direction:column}#gx-lb.on{display:flex}" +
    "#gx-lb img{max-width:96vw;max-height:78vh;border-radius:8px}#gx-lb p{color:#eee;font-size:15px;margin:12px 0 0}#gx-lb button{position:absolute;top:14px;right:14px;background:rgba(255,255,255,.15);color:#fff;border:0;border-radius:20px;padding:6px 14px;font-size:18px}";
  /* 2026-12-05 施設長: 品格のある見た目に(紺地・金の細線・明朝・線画の天気マーク) */
  cs.textContent += ".gx-wx{background:var(--paper,#fffdf8)!important;border:1px solid var(--line,#e6dcc6)!important;border-radius:18px!important;color:#2a2a2a!important;box-shadow:0 10px 30px -18px rgba(26,29,38,.35)!important;font-family:'Shippori Mincho','Hiragino Mincho ProN','Yu Mincho',serif}" +
    ".gx-wx .ic{color:#b8924a;line-height:0}.gx-wx svg{width:34px;height:34px}.gx-wx .t{color:#8a6a2a!important;letter-spacing:.22em!important;font-size:11.5px!important}.gx-wx .m{font-size:21px!important;letter-spacing:.04em;margin-top:2px}.gx-wx .m small{color:#6b6252!important;font-size:12.5px!important;letter-spacing:.08em;margin-left:10px!important}" +
    ".gx-wx .tm{border-left:1px solid rgba(201,164,92,.5)!important;color:#6b6252!important;padding-left:16px!important;letter-spacing:.12em;font-size:12px!important;line-height:1.9!important}.gx-wx .tm svg{width:16px;height:16px;vertical-align:-3px;color:#b8924a;margin-right:3px}" +
    ".gx-wx{align-items:center!important;gap:16px!important;padding:12px 18px 13px!important}.gx-wx .t{line-height:1.4}.gx-wx .m{line-height:1.25!important}.gx-wx .m small{display:block;margin:4px 0 0!important;line-height:1.3}.gx-wx .tm{align-self:stretch;display:flex;flex-direction:column;justify-content:center}" +
    ".gx-gl{margin:34px 0 4px!important}.gx-gl:before{content:'';display:block;width:36px;height:1px;background:#c9a45c;margin:0 auto 22px}.gx-sc{gap:14px!important}" +
    ".gx-it{background:transparent!important;box-shadow:none!important;border-radius:0!important;flex-basis:80%!important}.gx-it .im{height:200px!important;border-radius:3px;box-shadow:0 0 0 1px rgba(201,164,92,.55),0 10px 22px -14px rgba(26,29,38,.55)}" +
    ".gx-it p{text-align:center;padding:12px 4px 2px!important;font-size:13.5px!important;letter-spacing:.24em;color:#3a3427!important;font-family:'Shippori Mincho','Hiragino Mincho ProN','Yu Mincho',serif}" +
    ".gx-h{font-size:11px!important;letter-spacing:.14em;color:#a59a80!important;margin-top:10px!important}";
  var SVa = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round">', CL = '<path d="M7 15h10a3.5 3.5 0 0 0 .4-6.98A5.5 5.5 0 0 0 6.2 7.6 3.8 3.8 0 0 0 7 15z"/>';
  var SV = [
    SVa + '<circle cx="12" cy="12" r="4"/><path d="M12 3v2.2M12 18.8V21M3 12h2.2M18.8 12H21M5.6 5.6l1.6 1.6M16.8 16.8l1.6 1.6M5.6 18.4l1.6-1.6M16.8 7.2l1.6-1.6"/></svg>',
    SVa + '<circle cx="8" cy="8" r="2.6"/><path d="M8 2.6v1.2M2.6 8h1.2M4.2 4.2l.9.9M11.8 4.2l-.9.9"/><path d="M9 19h8.5a3.3 3.3 0 0 0 .4-6.58A5.2 5.2 0 0 0 8.3 12 3.6 3.6 0 0 0 9 19z"/></svg>',
    SVa + '<path d="M7 18h10a4 4 0 0 0 .5-7.97A6 6 0 0 0 6 9.5 4.3 4.3 0 0 0 7 18z"/></svg>',
    SVa + CL + '<path d="M5 18h14M7 21h10"/></svg>',
    SVa + CL + '<path d="M9 18l-.6 1.6M13 18l-.6 1.6"/></svg>',
    SVa + CL + '<path d="M8 17.5l-1 3M12 17.5l-1 3M16 17.5l-1 3"/></svg>',
    SVa + CL + '<path d="M8 18.5h.01M12 18.5h.01M16 18.5h.01M10 21h.01M14 21h.01"/></svg>',
    SVa + CL + '<path d="M9 17.5l-1 3M14 17.5l-1 3"/></svg>',
    SVa + CL + '<path d="M9 18.5h.01M14 18.5h.01M11.5 21h.01"/></svg>',
    SVa + CL + '<path d="M12.5 16l-2 3h3l-2 3"/></svg>'
  ];
  document.head.appendChild(cs);
  var D = null, IMG = {};
  /* 2026-12-05 施設長: ギャラリーを速く。ページを開いたらすぐ最初の6枚をまとめて先に読み込み、ギャラリーが近づいたら残りも数枚ずつまとめて読み込む */
  var PEND = {}, PQ = null, PP = 0, PW = 0, PLIM = 6;
  function got(id, v) { IMG[id] = v; var q = PEND[id] || []; delete PEND[id]; q.forEach(function (f) { try { f(v); } catch (e) {} }); }
  function one(id) { google.script.run.withSuccessHandler(function (v) { if (v) got(id, v); else delete PEND[id]; }).withFailureHandler(function () { delete PEND[id]; }).guestGalImg(id); }
  function nx() {
    var b = [], mx = PP < 2 ? 2 : 3;
    while (PP < PLIM && b.length < mx) { var id = PQ[PP++]; if (!IMG[id] && !PEND[id]) { PEND[id] = []; b.push(id); } }
    if (!b.length) return false;
    PW++;
    var done = function () { PW--; while (PW < 2 && nx()) { } };
    google.script.run.withSuccessHandler(function (o) { o = o || {}; b.forEach(function (id) { if (o[id]) got(id, o[id]); else one(id); }); done(); }).withFailureHandler(function () { b.forEach(one); done(); }).guestGalImgs(b);
    return true;
  }
  function pre(all) {
    if (!D || !D.g) return;
    if (!PQ) { PQ = []; D.g.forEach(function (x) { if (x.u) return; var id = x.t || x.d; if (id) PQ.push(id); }); }
    if (all) PLIM = PQ.length;
    while (PW < 2 && nx()) { }
  }
  function src(x, cb, small) {
    if (x.u) return cb(x.u);
    var id = small && x.t ? x.t : x.d;
    if (IMG[id]) return cb(IMG[id]);
    if (PEND[id]) { PEND[id].push(cb); return; }
    PEND[id] = [cb]; one(id);
  }
  function cap(x) { return lg() === "ja" ? (x.ja || x.en) : (x.en || x.ja); }
  /* 2026-12-05 施設長: 大きな画面でも横にスライドして次の写真へ。写真は見える位置に来てから読み込む(ページを重くしない) */
  function lb(x) {
    var w = document.getElementById("gx-lb"), G = D.g, i0 = G.indexOf(x);
    if (!w) {
      w = document.createElement("div"); w.id = "gx-lb"; document.body.appendChild(w);
      var st = document.createElement("style");
      st.textContent = "#gx-lb .lb-sc{display:flex;width:100vw;height:100%;overflow-x:auto;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;scrollbar-width:none}#gx-lb .lb-sc::-webkit-scrollbar{display:none}" +
        "#gx-lb .lb-it{flex:0 0 100vw;height:100%;scroll-snap-align:center;display:flex;flex-direction:column;align-items:center;justify-content:center}#gx-lb .lb-it img{max-width:96vw;max-height:80vh;border-radius:6px;opacity:0;transition:opacity .25s}#gx-lb .lb-it img.on{opacity:1}" +
        "#gx-lb .lb-n{position:absolute;bottom:22px;left:0;right:0;text-align:center;color:#d9d0bb;font-size:13px;letter-spacing:.2em}#gx-lb .lb-x{z-index:2}";
      document.head.appendChild(st);
    }
    w.innerHTML = '<button type="button" class="lb-x">×</button><div class="lb-sc">' + G.map(function (g2, i) { var c = cap(g2); return '<div class="lb-it" data-i="' + i + '"><img alt="">' + (c ? '<p>' + E(c) + '</p>' : '') + '</div>'; }).join("") + '</div><div class="lb-n"></div>';
    var sc = w.querySelector(".lb-sc"), n = w.querySelector(".lb-n");
    function load(i) { if (i < 0 || i >= G.length) return; var im = sc.children[i].querySelector("img"); if (im.getAttribute("data-s")) return; im.setAttribute("data-s", "1"); var x9 = G[i]; if (!x9.u && x9.t && IMG[x9.t]) { im.onload = function () { im.classList.add("on"); }; im.src = IMG[x9.t]; } src(x9, function (s0) { im.onload = function () { im.classList.add("on"); }; im.src = s0; }); }
    function cur() { var i = Math.round(sc.scrollLeft / (sc.clientWidth || 1)); n.textContent = (i + 1) + " / " + G.length; load(i); load(i + 1); load(i - 1); }
    sc.addEventListener("scroll", function () { clearTimeout(sc._t); sc._t = setTimeout(cur, 80); });
    w.querySelector(".lb-x").onclick = function (e) { e.stopPropagation(); w.classList.remove("on"); };
    sc.onclick = function (e) { if (e.target.tagName !== "IMG") w.classList.remove("on"); };
    w.onclick = null;
    w.classList.add("on");
    setTimeout(function () { sc.scrollLeft = i0 * sc.clientWidth; cur(); }, 0);
  }
  var IO = null;
  function lazy(b, x) {
    var go = function () { pre(true); src(x, function (s) { b.querySelector(".im").style.backgroundImage = 'url("' + s + '")'; }, true); };
    if (!("IntersectionObserver" in window)) return go();
    if (!IO) IO = new IntersectionObserver(function (es) { es.forEach(function (en) { if (en.isIntersecting) { IO.unobserve(en.target); en.target._go && en.target._go(); } }); }, { root: null, rootMargin: "1200px 2000px 1200px 2000px" });
    b._go = go; IO.observe(b);
  }
  function wxH() {
    var w = D && D.w; if (!w || !w.a) return "";
    var T = TT[lg()], a = wl(w.a.c), d = new Date(w.t + "T00:00:00"), ds;
    try { ds = d.toLocaleDateString(T.lc, { month: "numeric", day: "numeric", weekday: "short" }); } catch (e) { ds = w.t; }
    var h = '<div class="ic">' + a.ic + '</div><div><div class="t">' + E(T.wt) + " " + E(ds) + '</div><div class="m">' + w.a.hi + "° / " + w.a.lo + "°<small>" + E(a.tx) + (w.a.p != null ? "・" + E(T.rp) + " " + w.a.p + "%" : "") + "</small></div></div>";
    if (w.b) { var b = wl(w.b.c); h += '<div class="tm">' + E(T.tm) + "<br>" + b.ic + w.b.hi + "° / " + w.b.lo + "°</div>"; }
    return h;
  }
  function foot() {
    var all = document.querySelectorAll("a,span,div,p,footer"), i, a = null;
    for (i = all.length - 1; i >= 0; i--) { a = all[i]; if (/meihodo_manor/.test(a.textContent || "") && (a.textContent || "").length < 80 && !a.closest("#em") && !a.closest(".gx-gl") && !a.closest("#tourw")) break; a = null; }
    if (!a) return null;
    var el = a;
    while (el.parentNode && el.parentNode !== document.body && (el.parentNode.textContent || "").replace(/\s+/g, "").length < 80) el = el.parentNode;
    return el.parentNode ? el : null;
  }
  function run() {
    try {
      if (!D) return;
      var l = lg(), intro = document.getElementById("intro");
      if (intro && intro.parentNode) {
        var wx = document.querySelector(".gx-wx"), wh = wxH();
        if (wh && !wx) { wx = document.createElement("div"); wx.className = "gx-wx"; intro.parentNode.insertBefore(wx, intro); }
        if (wx && wx.getAttribute("data-l") !== l) { wx.setAttribute("data-l", l); wx.innerHTML = wh; }
      }
      if (D.g && D.g.length) {
        /* お客様の操作を優先: 先読みはページが出て少し経ってから、同時に2件まで */ if (!window._gxp) { window._gxp = 1; setTimeout(function () { pre(); }, 1500); } var gl = document.querySelector(".gx-gl");
        if (!gl) {
          var ft = foot(); if (!ft) return;
          gl = document.createElement("div"); gl.className = "gx-gl"; try { var od = getComputedStyle(ft).order; if (od && od !== "0") gl.style.order = od; gl.style.gridColumn = "1 / -1"; gl.style.width = "100%"; gl.style.minWidth = "0"; } catch (e2) {} ft.parentNode.insertBefore(gl, ft);
        }
        if (gl.getAttribute("data-l") !== l) {
          gl.setAttribute("data-l", l);
          var T = TT[l];
          gl.innerHTML = '<div class="gx-sc">' + D.g.map(function (x, i) { return '<button type="button" class="gx-it" data-i="' + i + '"><div class="im"></div>' + (cap(x) ? '<p>' + E(cap(x)) + '</p>' : '') + "</button>"; }).join("") + '</div><div class="gx-h">' + E(T.gh) + "</div>";
          var its = gl.querySelectorAll(".gx-it");
          Array.prototype.forEach.call(its, function (b) {
            var x = D.g[Number(b.getAttribute("data-i"))];
            b.onclick = function () { lb(x); };
            lazy(b, x);
          });
        }
      }
    } catch (e) {}
  }
  function load() {
    var bb = "", kk = ""; try { bb = B; kk = K; } catch (e) {}
    google.script.run.withSuccessHandler(function (r) { D = r || { w: null, g: [] }; run(); }).guestExtras({ b: bb, k: kk });
  }
  load(); setInterval(run, 800);
})();</script><style id="gh1">body .hd .langs button{background:transparent!important;border:0!important;border-bottom:1px solid transparent!important;border-radius:0!important;color:#d8d2c2!important;padding:5px 2px 4px!important;margin:0 5px!important;letter-spacing:.12em!important;box-shadow:none!important;min-width:0!important}body .hd .langs button.on{color:#fff!important;border-bottom-color:#c9a45c!important;background:transparent!important}body .hd .brand{letter-spacing:.42em!important}body .hd .sub{letter-spacing:.42em!important}body .wrap .intro{background:transparent!important;border:0!important;box-shadow:none!important;text-align:center!important;letter-spacing:.08em!important;line-height:2!important;padding:22px 6px 20px!important}body .wrap .intro small{letter-spacing:.04em!important;color:#857c69!important}body .wrap .msg-card{border:1px solid #e3d9c2!important;border-radius:16px!important;box-shadow:none!important;background:#fffdf8!important;overflow:hidden}body .wrap .msg-card .mc-hd{border-bottom:1px solid #ece3cf!important;background:#fffdf8!important}body .wrap .msg-card .mc-hd .mc-i{display:none!important}body .wrap .msg-card .mc-hd b{font-weight:400!important;letter-spacing:.2em!important;font-size:15px!important}body .wrap .msg-card .mc-bd{background:#fffdf8!important}body .wrap .msg-card .mc-ft{border-top:1px solid #ece3cf!important;background:#fffdf8!important}body .wrap #tx{border:1px solid #e3d9c2!important;background:#fff!important}body .wrap #send{background:#1c2540!important;color:#f3ecdc!important;border-radius:999px!important;letter-spacing:.26em!important;font-weight:400!important;padding-left:20px!important;padding-right:16px!important;box-shadow:none!important}body .wrap #list .m.g{background:#1c2540!important}html body .wrap #qk#qk#qk#qk .g3-sec{display:flex!important;align-items:center!important;justify-content:center!important;gap:14px!important;letter-spacing:.38em!important;color:#8a6a2a!important;font-size:12.5px!important;background:none!important;border:0!important;margin-top:26px!important;margin-bottom:12px!important;padding:0!important}html body .wrap #qk#qk#qk#qk .g3-sec:before,html body .wrap #qk#qk#qk#qk .g3-sec:after{content:''!important;display:block!important;position:static!important;flex:1 1 0!important;width:auto!important;height:1px!important;background:#d9cba6!important;margin:0!important;transform:none!important;opacity:1!important}html body .wrap #qk#qk#qk#qk .qi,html body .wrap #qk#qk#qk#qk .gm5-qi,body .wrap .ec-i{background:transparent!important;border:0!important;box-shadow:none!important}html body .wrap #qk#qk#qk#qk .g3-card{border:1px solid #e3d9c2!important;border-radius:16px!important;box-shadow:none!important;background:#fffdf8!important}html body .wrap #qk#qk#qk#qk .g3-card>button{background:transparent!important;border-color:#ece3cf!important}html body .wrap #qk#qk#qk#qk [data-g3c="0"]{border:0!important;background:transparent!important}html body .wrap #qk#qk#qk#qk [data-g3c="0"]>button{border:1px solid #e3d9c2!important;border-radius:16px!important;background:#fffdf8!important;box-shadow:none!important}html body .wrap #qk#qk#qk#qk .ql{font-weight:400!important;letter-spacing:.14em!important}html body .wrap #qk#qk#qk#qk [data-g3c="0"] .ql{letter-spacing:.06em!important}html body .wrap #qk#qk#qk#qk .g3-d,html body .wrap #qk#qk#qk#qk .gm5-t small{font-family:inherit!important;color:#857c69!important;letter-spacing:.08em!important}html body .wrap #qk#qk#qk#qk .gm5-t small{color:#e0d8c4!important}html body .wrap #qk#qk#qk#qk .g3-c,html body .wrap #qk#qk#qk#qk .qa,html body .wrap #qk#qk#qk#qk .gm5-c{color:#c9a45c!important;font-family:inherit!important}html body .wrap #qk#qk#qk#qk .qk-ab .ql,html body .wrap #qk#qk#qk#qk .gm5-t b{letter-spacing:.26em!important;font-weight:400!important}html body .wrap #qk#qk#qk#qk .qk-ab,html body .wrap #qk#qk#qk#qk .gm5-exp{box-shadow:none!important;border:0!important}body .wrap .em-card{border:1px solid #d9b3a8!important;box-shadow:none!important;background:#fffaf7!important}body .wrap .em-card .emb{background:transparent!important;border:0!important;box-shadow:none!important}body .wrap .em-card .emb b{font-weight:400!important;letter-spacing:.2em!important}body .wrap .g3-ig{letter-spacing:.2em!important}body .ft .ft-n{letter-spacing:.5em!important;font-weight:400!important}body .ft .ft-n{display:block;font-size:0!important;letter-spacing:0!important;height:60px;background:url(https://www.meihodo.com/images/guest/logo-seal-dark.webp) center/contain no-repeat}body .ft:after{content:'ASO  ·  KUMAMOTO';display:block;text-align:center;font-size:9.5px;letter-spacing:.4em;color:#a59a80;margin-top:8px}html body .wrap div.gx-wx.gx-wx{background:transparent!important;border:0!important;box-shadow:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important;padding:0 2px!important;margin:-56px 0 26px!important;min-height:30px;justify-content:center!important;align-items:center!important;gap:8px!important;flex-wrap:wrap;color:#efe9da!important;text-shadow:0 1px 6px rgba(0,0,0,.6)}html body .wrap div.gx-wx.gx-wx .ic{color:#d9b877!important}html body .wrap div.gx-wx.gx-wx svg{width:18px!important;height:18px!important}html body .wrap div.gx-wx.gx-wx>div:nth-child(2){flex:0 1 auto!important;display:flex!important;align-items:baseline;gap:9px}html body .wrap div.gx-wx.gx-wx .t{color:#d9b877!important;font-size:11px!important;letter-spacing:.16em!important}html body .wrap div.gx-wx.gx-wx .m{font-size:14px!important;color:#fff!important;margin:0!important;letter-spacing:.06em}html body .wrap div.gx-wx.gx-wx .m small{display:none!important}html body .wrap div.gx-wx.gx-wx .tm{margin-left:2px!important;border-left:1px solid rgba(217,184,119,.55)!important;padding-left:10px!important;flex-direction:row!important;align-items:center;gap:5px;align-self:center!important;font-size:11.5px!important;line-height:1.3!important;color:#e3dccb!important;letter-spacing:.08em!important}html body .wrap div.gx-wx.gx-wx .tm br{display:none}html body .wrap div.gx-wx.gx-wx .tm svg{width:15px!important;height:15px!important;margin:0!important;color:#d9b877!important}html body .wrap #qk#qk#qk#qk [data-g3c="0"]>button{border-width:1px!important;border-bottom-width:1px!important}html body .wrap #qk#qk#qk#qk .qi{width:auto!important;height:auto!important;min-width:26px}html body .wrap #qk#qk#qk#qk .qi svg{width:26px!important;height:26px!important;stroke-width:1.3}html body .wrap #qk#qk#qk#qk [data-g3c="0"] .qi{margin-bottom:8px!important}</style><style>html body #em#em .em-in:has(.ck-ph) .em-s{background:#fffdf8!important;border:1px solid rgba(201,164,92,.45)!important;border-radius:16px!important;box-shadow:none!important;padding:28px 20px 26px!important}html body #em#em .em-in:has(.ck-ph) .em-s>p{font-family:"Shippori Mincho","Hiragino Mincho ProN","Yu Mincho","Noto Serif JP","Songti SC",serif!important;font-size:15px!important;line-height:2.05!important;color:#33373f!important;text-align:center!important;margin:0 0 18px!important;letter-spacing:.04em!important}html body #em#em .em-in:has(.ck-ph) .em-s:first-of-type:before{content:"";display:block;width:36px;height:1px;background:#c9a45c;margin:0 auto 20px}html body #em#em .em-in:has(.ck-ph) a.inf-b.lk{display:block!important;width:max-content!important;max-width:100%!important;margin:0 auto!important;background:none!important;border:0!important;border-bottom:1px solid #c9a45c!important;border-radius:0!important;padding:4px 2px 6px!important;font-family:"Shippori Mincho","Hiragino Mincho ProN","Yu Mincho","Noto Serif JP","Songti SC",serif!important;font-size:14px!important;font-weight:500!important;letter-spacing:.14em!important;color:#7a5a1e!important;box-shadow:none!important}html body #em#em .em-in:has(.ck-ph) label.tx-l{font-family:"Shippori Mincho","Hiragino Mincho ProN","Yu Mincho","Noto Serif JP","Songti SC",serif!important;font-size:13px!important;font-weight:500!important;letter-spacing:.16em!important;color:#8a6d2b!important}html body #em#em .em-in:has(.ck-ph) label.tx-l:has(.ck-g){display:block!important;text-align:center!important;font-size:14px!important;letter-spacing:.2em!important}html body #em#em .em-in:has(.ck-ph) label.tx-l select,html body #em#em .em-in:has(.ck-ph) .tx-i{font-family:-apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP",sans-serif!important;letter-spacing:0!important;color:#222!important;border:1px solid #d8cdb4!important;border-radius:10px!important;background-color:#fff!important}html body #em#em .em-in:has(.ck-ph) .ck-g{display:grid!important;grid-template-columns:1fr 1fr!important;gap:22px 14px!important;margin:20px 0 26px!important}html body #em#em .em-in:has(.ck-ph) .ck-ph{position:relative!important;display:block!important;background:transparent!important;border:0!important;border-radius:0!important;padding:0!important;box-shadow:none!important;overflow:visible!important;cursor:pointer!important;min-width:0!important}html body #em#em .em-in:has(.ck-ph) .ck-ph>i{display:block!important;width:100%!important;height:auto!important;aspect-ratio:4/3!important;background-size:cover!important;background-position:50% 50%!important;border-radius:4px!important;box-shadow:0 0 0 1px rgba(201,164,92,.55),0 12px 22px -16px rgba(0,0,0,.55)!important;transition:box-shadow .2s!important}html body #em#em .em-in:has(.ck-ph) .ck-ph:has(input[value='1'])>i{background-image:url(https://www.meihodo.com/images/guest/kyudo-g.webp)!important}html body #em#em .em-in:has(.ck-ph) .ck-ph.ck-ph:has(input[value='8']){display:none!important}html body #em#em .em-in:has(.ck-ph) .ck-ph>span{display:block!important;padding:11px 2px 0!important;margin:0!important;font-family:"Shippori Mincho","Hiragino Mincho ProN","Yu Mincho","Noto Serif JP","Songti SC",serif!important;font-size:15px!important;font-weight:500!important;letter-spacing:.1em!important;color:#16263a!important;text-align:center!important;line-height:1.5!important}html body #em#em .em-in:has(.ck-ph) .ck-ph>input{-webkit-appearance:none!important;appearance:none!important;position:absolute!important;top:8px!important;right:8px!important;left:auto!important;width:26px!important;height:26px!important;margin:0!important;border-radius:50%!important;border:1.5px solid #fff!important;background:rgba(20,28,48,.32)!important;z-index:2!important;box-shadow:none!important;outline:0!important}html body #em#em .em-in:has(.ck-ph) .ck-ph>input:checked{background:#b8923a!important}html body #em#em .em-in:has(.ck-ph) .ck-ph>input:checked:after{content:"\2713";position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:#fff;font-size:15px;font-weight:700;line-height:1}html body #em#em .em-in:has(.ck-ph) .ck-ph:has(input:checked)>i{box-shadow:0 0 0 2.5px #b8923a,0 12px 22px -16px rgba(0,0,0,.55)!important}html body #em#em .em-in:has(.ck-ph) .ck-ph:has(input:checked)>span{color:#8a6d2b!important}html body #em#em .em-in:has(.ck-ph) .ck-ph.ck-ph:has(input:checked),html body #em#em .em-in:has(.ck-ph) .ck-ph.ck-ph>input:checked~span,html body #em#em .em-in:has(.ck-ph) .ck-ph.ck-ph>span{border:0!important;outline:0!important;background:transparent!important;background-image:none!important}html body #em#em .em-in:has(.ck-ph) .ck-ph.ck-ph:has(input:checked){box-shadow:none!important}html body #em#em .em-in:has(.ck-ph) .ck-ph>span{box-shadow:none!important;border-radius:0!important}html body #em#em .em-in:has(.ck-ph) .inf-ask{background:#16263a!important;color:#f3e6c0!important;border:1px solid #b8923a!important;border-radius:999px!important;font-family:"Shippori Mincho","Hiragino Mincho ProN","Yu Mincho","Noto Serif JP","Songti SC",serif!important;letter-spacing:.2em!important;font-size:16px!important;font-weight:500!important;padding:15px 12px!important;box-shadow:none!important}</style><script>(function EXP_CLIENT_() {
  var P = { 1: [15000, 7500], 2: [15000, 7500], 3: [15000, 7500], 4: [15000, 7500], 5: [10000, 5000], 6: [12000, 6000], 7: [12000, 6000], 9: [35000, 17500], 10: [5000, 0] };
  var TT = {
    ja: { a: "大人", c: "子ども", n: ["料金は1名あたり・税込です。子ども料金は小学生（7歳〜12歳）のお子様が対象です。", "お子様のみでのご参加はご遠慮いただいております。必ず保護者の方の同伴をお願いいたします。", "7歳未満のお子様は無料です。保護者の方とご一緒にご参加いただけます。"] },
    en: { a: "Adult", c: "Child", n: ["Prices are per person, tax included. The child price is for elementary-school children (ages 7–12).", "Children cannot take part on their own. A parent or guardian must accompany them.", "Children under 7 are free and can take part together with a parent or guardian."] },
    zh: { a: "成人", c: "儿童", n: ["费用为每位的含税价格。儿童价格适用于小学生（7岁至12岁）。", "恕不接受儿童单独参加，请务必由监护人陪同。", "未满7岁的儿童免费，可在监护人陪同下一起参加。"] },
    "zh-TW": { a: "成人", c: "兒童", n: ["費用為每位的含稅價格。兒童價格適用於小學生（7歲至12歲）。", "恕不接受兒童單獨參加，請務必由監護人陪同。", "未滿7歲的兒童免費，可在監護人陪同下一起參加。"] },
    ko: { a: "성인", c: "어린이", n: ["요금은 1인당 세금 포함 금액입니다. 어린이 요금은 초등학생(7세~12세)에게 적용됩니다.", "어린이만의 참가는 받지 않습니다. 반드시 보호자가 동반해 주십시오.", "7세 미만 어린이는 무료이며, 보호자와 함께 참가하실 수 있습니다."] },
    th: { a: "ผู้ใหญ่", c: "เด็ก", n: ["ราคาต่อท่าน รวมภาษีแล้ว ราคาเด็กสำหรับนักเรียนประถม (อายุ 7–12 ปี)", "เด็กไม่สามารถเข้าร่วมเพียงลำพังได้ ต้องมีผู้ปกครองร่วมด้วยเสมอ", "เด็กอายุต่ำกว่า 7 ปีเข้าร่วมฟรี โดยต้องมาพร้อมผู้ปกครอง"] }
  };
  function lg() { var l = "en"; try { l = LG; } catch (e) {} l = String(l || "en"); return TT[l] ? l : (TT[l.slice(0, 2)] ? l.slice(0, 2) : "en"); }
  function yen(v, l) { var s = String(v).replace(/\B(?=(\d{3})+$)/g, ","); return l === "ja" ? s + "円" : "¥" + s; }
  var st = document.createElement("style");
  st.textContent = "#em .xp-p{display:block;margin:5px 0 0;font-family:-apple-system,BlinkMacSystemFont,'Hiragino Sans','Noto Sans JP',sans-serif;font-size:12px;font-weight:400;letter-spacing:.02em;line-height:1.6;color:#6b6a63;text-align:center}" +
    "#em .xp-n{margin:0 0 26px;padding:14px 4px;border-top:1px solid rgba(201,164,92,.45);border-bottom:1px solid rgba(201,164,92,.45);font-family:-apple-system,BlinkMacSystemFont,'Hiragino Sans','Noto Sans JP',sans-serif;font-size:12.5px;line-height:1.8;color:#4a4a4a;text-align:left;letter-spacing:0}#em .xp-n div{margin:0 0 5px;padding-left:1em;text-indent:-1em}#em .xp-n div:last-child{margin:0}";
  document.head.appendChild(st);
  function run() {
    try {
      var em = document.getElementById("em"); if (!em) return;
      var g = em.querySelector(".ck-g"); if (!g || !g.querySelector(".ck-ph")) return;
      var l = lg(); if (g.getAttribute("data-xp") === l) return;
      g.setAttribute("data-xp", l);
      var T = TT[l];
      [].forEach.call(g.querySelectorAll(".ck-ph"), function (c) {
        var o = c.querySelector(".xp-p"); if (o) o.remove();
        var i = c.querySelector("input"), p = i && P[i.value]; if (!p) return;
        var s = document.createElement("small"); s.className = "xp-p";
        s.textContent = T.a + " " + yen(p[0], l);
        if (p[1]) { s.appendChild(document.createElement("br")); s.appendChild(document.createTextNode(T.c + " " + yen(p[1], l))); }
        c.appendChild(s);
      });
      var lab = g.closest("label") || g, old = em.querySelector(".xp-n"); if (old) old.remove();
      var n = document.createElement("div"); n.className = "xp-n";
      T.n.forEach(function (t) { var d = document.createElement("div"); d.textContent = "※ " + t; n.appendChild(d); });
      lab.parentNode.insertBefore(n, lab.nextSibling);
    } catch (e) {}
  }
  setInterval(run, 500);
})();</script><script>(function ACT_CLIENT_() {
  var ME = [32.9235488, 131.0129356];
  var IMG = "https://www.meihodo.com/images/guest/act-band.webp?v=2";
  var CAT = [
    /* 2026-12-06 施設長: 色付きの絵文字をやめ、ほかの欄と同じ金色の線のアイコンにする */
    { k: "h", ic: AIC_('<path d="M12.6 21c0-3-.4-5.2-1.4-6.6-.8.9-2 1.3-3.4 1.2l-2.2-.3c-1.2-.2-1.8-1.4-1.2-2.4l5.2-6.3c1.2-1.4 2.6-2 4-2l.6-2.2 1.4 2 1.4-1.4.4 2.6c1.8 2 2.4 5 2.4 8.4V21"/><path d="M15.9 5.2c1.1 2 1.5 4.3 1.3 6.8"/><circle cx="12.4" cy="7.6" r=".6" fill="#c9a45a" stroke="none"/><circle cx="5.7" cy="13.3" r=".45" fill="#c9a45a" stroke="none"/>') },
    { k: "s", ic: AIC_('<path d="M12 3a6 6 0 0 1 6 6c0 3.4-2.8 5.9-4.4 7.4h-3.2C8.8 14.9 6 12.4 6 9a6 6 0 0 1 6-6z"/><path d="M12 3c-1.7 1.6-2.4 3.8-2.4 6s.6 4.8.9 7.4M12 3c1.7 1.6 2.4 3.8 2.4 6s-.6 4.8-.9 7.4"/><path d="M10.4 16.4l-.3 2.1M13.6 16.4l.3 2.1"/><rect x="9.8" y="18.5" width="4.4" height="2.8" rx=".6"/>') },
    { k: "i", ic: AIC_('<path d="M12 8.2c4 0 6.2 2 6.2 5 0 3.9-3.2 7.8-6.2 7.8s-6.2-3.9-6.2-7.8c0-3 2.2-5 6.2-5z"/><path d="M8.8 5.6L12 8.2l3.2-2.6M12 8.2V3.6"/><path d="M10 12.2h.01M14 12.2h.01M12 14.8h.01M10 17.2h.01M14 17.2h.01"/>') },
    { k: "c", ic: AIC_('<circle cx="6" cy="16" r="3.5"/><circle cx="18" cy="16" r="3.5"/><path d="M6 16l3.8-7h6.4L18 16M9.8 9l3.4 7H6M8.6 6.5h3M16.2 9l-1-3h2.2"/>') },
    { k: "f", ic: AIC_('<path d="M4.5 6.5L7 9h10l2.5-2.5"/><path d="M7 9v5.2a5 5 0 0 0 10 0V9"/><path d="M10 17.4h4"/><circle cx="10" cy="12.2" r=".5"/><circle cx="14" cy="12.2" r=".5"/>') }
  ];
  function AIC_(p) { return '<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="#c9a45a" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + p + '</svg>'; }
  var SP = [
    { c: "h", ll: [32.9301646, 131.0233998], m: 4, km: 1.7, u: "https://aso-uma.com/", q: "阿蘇うま牧場 阿蘇市永草1290-1" },
    { c: "h", ll: [32.9286336, 131.0419375], m: 8, km: 4.3, u: "https://www.frontierhorses.com/asohighlandridingclub", q: "阿蘇ハイランド乗馬クラブ 阿蘇市乙姫2167-3" },
    { c: "h", ll: [32.8848757, 131.0525362], m: 27, km: 17.6, u: "https://aso-visitorcenter.com/outdoor/", q: "阿蘇草千里乗馬クラブ 阿蘇市赤水1929" },
    { c: "h", ll: [33.0142832, 131.0601051], m: 28, km: 18.3, u: "https://www.gv-aso.com/", q: "夢大地グリーンバレー 阿蘇市湯浦1674-18" },
    { c: "h", ll: [32.9914894, 131.1460047], m: 30, km: 21.4, u: "https://www.frontierhorses.com/elpatioranch", q: "エル・パティオ牧場 阿蘇市一の宮町三野2305-1" },
    { c: "h", ll: [32.8273369, 131.1285274], m: 34, km: 24.5, u: "https://www.aso-bluegrass.com/", q: "阿蘇乗馬クラブ ブルーグラス 高森町高森2814" },
    { c: "s", ll: [32.9698463, 131.0485808], m: 14, km: 9.9, u: "https://asonatureland.com/", q: "阿蘇ネイチャーランド 阿蘇市内牧1092-1" },
    { c: "i", ll: [32.8928795, 131.0043561], m: 13, km: 7.9, u: "https://aso.farm/", q: "阿蘇健康農園 南阿蘇村河陽5542-1" },
    { c: "i", ll: [32.878486, 130.9807954], m: 15, km: 10.1, u: "https://www.kinouchifarm.com/", q: "阿蘇いちご畑 木之内農園 南阿蘇村立野203-1" },
    { c: "i", ll: [32.928069, 131.098996], m: 16, km: 9.8, u: "https://copules.wixsite.com/my-site", q: "カップルズフルーツカントリー 阿蘇市西町1003-3" },
    { c: "i", ll: [32.9318457, 131.1118862], m: 18, km: 11.4, u: "https://www.takafujinouen.com/", q: "高藤農園 阿蘇市一の宮町宮地" },
    { c: "i", ll: [32.8365129, 131.0591611], m: 23, km: 17.9, u: "https://www.instagram.com/ko.ko.ro.15.en/", q: "心いちご園 南阿蘇村中松" },
    { c: "i", ll: [32.8363966, 131.0692881], m: 24, km: 19.1, u: "https://fureainoen.net/", q: "南阿蘇ふれあい農園 南阿蘇村一関" },
    { c: "i", ll: [32.816981, 131.101582], m: 30, km: 23.3, q: "南阿蘇岩下さんちのいちご園" },
    { c: "i", ll: [32.8170852, 131.0899242], m: 31, km: 22.1, q: "やっと見つけたとっておきのいちご畑 南阿蘇村両併281" },
    { c: "c", ll: [32.9369809, 131.0807656], m: 12, km: 7.5, u: "https://www.aso-denku.jp/", q: "道の駅阿蘇 阿蘇市黒川1440-1" },
    { c: "c", ll: [32.9370643, 131.0798516], m: 12, km: 7.4, u: "https://moyai-moyai.com/moyai-tourist-hub/", q: "MOYAI Tourist hub 阿蘇市黒川1442-5" },
    { c: "c", ll: [32.9774311, 131.046389], m: 18, km: 10.4, u: "http://aso.ne.jp/clamp/", q: "阿蘇サイクル・クライミングベース CLAMP 阿蘇市内牧48" },
    { c: "c", ll: [32.8183394, 131.0410103], m: 28, km: 18.6, u: "https://minamiaso.info/", q: "アクティビティセンター南阿蘇 南阿蘇村久石2807" },
    { c: "f", ll: [32.9326097, 131.0669273], m: 9, km: 6.0, u: "https://www.cuddly.co.jp/", q: "阿蘇カドリー・ドミニオン 阿蘇市黒川2163" },
    { c: "f", ll: [32.8979537, 131.0069006], m: 14, km: 8.4, u: "https://www.asofarmland.co.jp/", q: "阿蘇ファームランド ふれあい動物王国 南阿蘇村河陽5579-3" },
    { c: "f", ll: [32.9297164, 131.0984732], m: 16, km: 9.6, u: "http://www.aso.ne.jp/~momo/", q: "モーモーファーム竹原牧場 阿蘇市西町996" },
    { c: "f", ll: [32.8394443, 131.1126728], m: 33, km: 23.7, u: "http://fairytale-zoo.com/", q: "南阿蘇ふれあい動物園 フェアリーテール 高森町色見2408-1" },
    { c: "f", ll: [33.141833, 131.239385], m: 64, km: 48.9, u: "https://www.oita-zoo.com/", q: "くじゅう自然動物園 大分県玖珠郡九重町田野1685-3" },
    { c: "f", ll: [32.7745613, 130.7476687], m: 66, km: 39.6, u: "http://www.ezooko.jp/", q: "熊本市動植物園 熊本市東区健軍5丁目14-2" }
  ];
  var TX = {
    ja: {
      band: "阿蘇のアクティビティ", hp: "公式サイト", bandS: "乗馬・熱気球・いちご狩りなど", back: "戻る", pick: "ご覧になりたい項目をお選びください。",
      note: "所要時間はお車での目安です。料金・営業日・予約の要否は各施設の公式情報をご確認ください。ご不明な点はスタッフへお尋ねください。",
      mapT: "鳴鳳堂からの位置", mapN: "「鳴」が鳴鳳堂です。番号を押すと、その場所のご案内に移ります。地図は2本の指で動かせます。",
      route: "鳴鳳堂からの道のりを見る", map: "地図", nav: "ルート", min: "分", me: "鳴",
      cats: { h: ["乗馬", "草原のホーストレッキング・引き馬"], s: ["空の体験", "熱気球・パラグライダー"], i: ["いちご狩り", "南阿蘇の農園(冬〜春)"], c: ["サイクリング", "E-MTBツアー・レンタサイクル"], f: ["牧場・動物", "ミルク工房・動物とのふれあい"] },
      lead: { h: "阿蘇の草原や林の中を馬に乗って歩きます。身長・体重の制限がある施設があります。", s: "熱気球は早朝、天候がよい日のみの実施です。前日までの予約が必要です。", i: "いちご狩りは冬から春(おおむね12月〜5月)です。いちごがなくなり次第終了する日があります。", c: "ガイドと一緒に電動アシスト付きのマウンテンバイクで走るツアーです。", f: "動物とふれあえる施設や、牧場の乳製品の工房です。" },
      sp: [
        ["阿蘇うま牧場", "阿蘇市 永草", "鳴鳳堂からいちばん近い乗馬の牧場です。"],
        ["阿蘇ハイランド乗馬クラブ", "阿蘇市 乙姫", "ガイドが馬を引くコースから遠乗りまであります。夜に星空の下を進むコースもあります。"],
        ["阿蘇草千里乗馬クラブ", "阿蘇市 草千里ヶ浜", "草千里ヶ浜の草原で馬に乗れる乗馬クラブです。"],
        ["夢★大地 グリーンバレー", "阿蘇市 湯浦(北外輪山)", "大観峰に近い外輪山の上の乗馬クラブです。草原の中を馬で進む外乗りができます。"],
        ["エル・パティオ牧場", "阿蘇市 一の宮町(やまなみハイウェイ沿い)", "阿蘇五岳とくじゅう連山を望む草原で、引き馬からホーストレッキングまで8つのコースがあります。"],
        ["阿蘇乗馬クラブ ブルーグラス", "高森町 高森", "南阿蘇・高森町の乗馬クラブです。同じ敷地に食事処と宿があります。"],
        ["阿蘇ネイチャーランド", "阿蘇市 内牧", "熱気球(早朝)とパラグライダーの体験ができます。どちらもインストラクターが付きます。"],
        ["阿蘇健康農園", "南阿蘇村 河陽", "南阿蘇のいちご狩りの農園です。"],
        ["阿蘇いちご畑 木之内農園", "南阿蘇村 立野", "南阿蘇のいちご狩りの農園です。"],
        ["カップルズフルーツカントリー", "阿蘇市 西町", "阿蘇市のいちご狩りの農園です。"],
        ["高藤農園", "阿蘇市 一の宮町宮地", "阿蘇市のいちご狩りの農園です。"],
        ["心いちご園", "南阿蘇村 中松", "土耕栽培のいちごを摘み取れる農園です。"],
        ["南阿蘇ふれあい農園", "南阿蘇村 一関", "時間無制限の食べ放題があるいちご狩りの農園です。予約不要(先着順)です。"],
        ["南阿蘇 岩下さんちのいちご園", "南阿蘇村 両併", "南阿蘇のいちご狩りの農園です。"],
        ["やっと見つけたとっておきのいちご畑", "南阿蘇村 両併", "南阿蘇のいちご狩りの農園です。"],
        ["あそBe隊 E-MTBツアー", "集合: 道の駅阿蘇(阿蘇市 黒川)", "阿蘇の自然を知るガイドと、電動アシスト付きのマウンテンバイクで走ります。"],
        ["MOYAI Tourist hub(レンタサイクル)", "阿蘇市 黒川(JR阿蘇駅前)", "JR阿蘇駅前で自転車を借りられます。"],
        ["阿蘇サイクル・クライミングベース CLAMP", "阿蘇市 内牧", "内牧温泉にある、自転車とクライミングの拠点です。"],
        ["アクティビティセンター南阿蘇", "南阿蘇村 久石(道の駅 あそ望の郷くぎの内)", "道の駅の中にある自転車レンタルの拠点です。"],
        ["阿蘇カドリー・ドミニオン", "阿蘇市 黒川", "クマや犬・猫、カピバラなどの動物とふれあえる施設です。園内でヘリコプターの遊覧もあります。"],
        ["阿蘇ファームランド ふれあい動物王国", "南阿蘇村 河陽", "カピバラやフラミンゴなど約35種類の動物に、えさやりができます(えさ代は別料金)。"],
        ["モーモーファーム竹原牧場", "阿蘇市 西町", "阿蘇市の牧場です。"],
        ["南阿蘇ふれあい動物園 フェアリーテール", "高森町 色見", "動物とふれあえる南阿蘇の動物園です。"],
        ["くじゅう自然動物園", "大分県 九重町", "くじゅう連山のふもと、大分県九重町の動物園です。"],
        ["熊本市動植物園", "熊本市 東区", "動物園と植物園がひとつになった熊本市の施設です。"]
      ]
    },
    en: {
      band: "Aso activities", hp: "Official website", bandS: "Horse riding, hot-air balloon, strawberry picking", back: "Back", pick: "Please choose a category.",
      note: "Times are approximate by car. Please check each venue's official information for prices, opening days and booking. Ask our staff if you have any questions.",
      mapT: "Location from Meihodo", mapN: "“M” is Meihodo. Tap a number to jump to that place. Move the map with two fingers.",
      route: "See the route from Meihodo", map: "Map", nav: "Directions", min: "min", me: "M",
      cats: { h: ["Horse riding", "Trekking on the grasslands, pony rides"], s: ["In the sky", "Hot-air balloon, paragliding"], i: ["Strawberry picking", "Farms in Minamiaso (winter–spring)"], c: ["Cycling", "E-MTB tours, bike rental"], f: ["Farms & animals", "Dairy workshop, meeting animals"] },
      lead: { h: "Ride a horse across Aso's grasslands and woods. Some venues have height and weight limits.", s: "The balloon flies early in the morning on fine days only. Book by the day before.", i: "Strawberry season runs from winter to spring (about December to May). Some days end early when the berries run out.", c: "A guided tour on electric-assist mountain bikes.", f: "Places to meet animals, and a dairy workshop." },
      sp: [
        ["Aso Uma Bokujo (horse ranch)", "Nagakusa, Aso City", "The horse-riding ranch closest to Meihodo."],
        ["Aso Highland Riding Club", "Otohime, Aso City", "Courses from guided pony rides to longer rides, including a night course under the stars."],
        ["Aso Kusasenri Riding Club", "Kusasenri, Aso City", "Horse riding on the Kusasenri-ga-hama grassland."],
        ["Green Valley", "Yunoura, Aso City (northern rim)", "A riding club on the outer rim near Daikanbo. Ride out across the grasslands."],
        ["El Patio Ranch", "Ichinomiya, Aso City (Yamanami Highway)", "Eight courses, from pony rides to horse trekking, on grasslands facing the Aso and Kuju mountains."],
        ["Aso Riding Club Bluegrass", "Takamori Town", "Riding club in Takamori, south Aso, with a restaurant and lodging on site."],
        ["Aso Nature Land", "Uchinomaki, Aso City", "Hot-air balloon rides (early morning) and paragliding, with an instructor."],
        ["Aso Kenko Farm", "Kawayo, Minamiaso", "A strawberry-picking farm in Minamiaso."],
        ["Aso Strawberry Field (Kinouchi Farm)", "Tateno, Minamiaso", "A strawberry-picking farm in Minamiaso."],
        ["Couples Fruit Country", "Nishimachi, Aso", "A strawberry-picking farm in Aso City."],
        ["高藤農園 (strawberry farm)", "Ichinomiya-machi Miyaji, Aso", "A strawberry-picking farm in Aso City."],
        ["Kokoro Strawberry Farm", "Nakamatsu, Minamiaso", "Pick strawberries grown in the soil."],
        ["Minamiaso Fureai Farm", "Ichinoseki, Minamiaso", "Strawberry picking with an all-you-can-eat course. No booking needed (first come, first served)."],
        ["Iwashita Strawberry Farm", "Ryohei, Minamiaso", "A strawberry-picking farm in Minamiaso."],
        ["Yatto Mitsuketa Totteoki no Ichigo-batake", "Ryohei, Minamiaso", "A strawberry-picking farm in Minamiaso."],
        ["Aso Be-tai E-MTB tour", "Meet at Michi-no-Eki Aso (Kurokawa)", "Ride electric-assist mountain bikes with a local guide."],
        ["MOYAI Tourist hub (bike rental)", "Kurokawa, Aso City (by JR Aso Station)", "Bicycle rental in front of JR Aso Station."],
        ["Aso Cycle & Climbing Base CLAMP", "Uchinomaki, Aso City", "A cycling and climbing base in Uchinomaki Onsen."],
        ["Activity Center Minamiaso", "Kugino, Minamiaso (inside Roadside Station Asobo-no-sato Kugino)", "Bicycle rental inside the roadside station."],
        ["Aso Cuddly Dominion", "Kurokawa, Aso City", "Meet bears, dogs, cats, capybaras and more. Helicopter rides inside the park."],
        ["Aso Farm Land – Animal Kingdom", "Kawayo, Minamiaso", "Feed around 35 kinds of animals, including capybaras and flamingos (feed sold separately)."],
        ["Moo Moo Farm Takehara Ranch", "Nishimachi, Aso City", "A ranch in Aso City."],
        ["Minamiaso Petting Zoo Fairy Tale", "Shikimi, Takamori Town", "A petting zoo in south Aso."],
        ["Kuju Natural Zoo", "Kokonoe, Oita Prefecture", "A zoo at the foot of the Kuju mountains in Oita Prefecture."],
        ["Kumamoto City Zoological and Botanical Gardens", "Higashi-ku, Kumamoto City", "A zoo and botanical garden in Kumamoto City."]
      ]
    },
    zh: {
      band: "阿苏的户外活动", hp: "官方网站", bandS: "骑马・热气球・草莓采摘等", back: "返回", pick: "请选择一个类别。",
      note: "所需时间为驾车的大致时间。费用、营业日及是否需要预约，请查看各设施的官方信息。如有疑问，请询问工作人员。",
      mapT: "与鸣凤堂的位置关系", mapN: "「鸣」是鸣凤堂。点击数字可跳到该地点的介绍。可用两根手指移动地图。",
      route: "查看从鸣凤堂出发的路线", map: "地图", nav: "路线", min: "分钟", me: "鸣",
      cats: { h: ["骑马", "草原骑马・牵马体验"], s: ["空中体验", "热气球・滑翔伞"], i: ["草莓采摘", "南阿苏的农园(冬季至春季)"], c: ["骑行", "电动山地车导览・自行车租赁"], f: ["牧场・动物", "乳制品工坊・与动物互动"] },
      lead: { h: "骑马穿行于阿苏的草原和树林。部分设施有身高和体重限制。", s: "热气球仅在天气良好的清晨进行，需提前一天预约。", i: "草莓采摘季节为冬季至春季(约12月至5月)。草莓采完后当天可能提前结束。", c: "与导游一起骑电动助力山地车的导览活动。", f: "可以与动物互动的设施，以及牧场的乳制品工坊。" },
      sp: [
        ["阿苏马牧场", "阿苏市 永草", "距离鸣凤堂最近的骑马牧场。"],
        ["阿苏高地骑马俱乐部", "阿苏市 乙姬", "有牵马路线到远程骑行，还有在星空下骑行的夜间路线。"],
        ["阿苏草千里骑马俱乐部", "阿苏市 草千里滨", "可在草千里滨草原上骑马的骑马俱乐部。"],
        ["梦★大地 Green Valley", "阿苏市 汤浦(北外轮山)", "位于大观峰附近外轮山上的骑马俱乐部，可在草原中骑马前行。"],
        ["El Patio 牧场", "阿苏市 一之宫町(山并高速公路沿线)", "在可远眺阿苏五岳和九重连山的草原上，有从牵马到骑马徒步共8条路线。"],
        ["阿苏骑马俱乐部 Bluegrass", "高森町 高森", "位于南阿苏高森町的骑马俱乐部，园内设有餐厅和住宿。"],
        ["阿苏 Nature Land", "阿苏市 内牧", "可体验热气球(清晨)和滑翔伞，均有教练陪同。"],
        ["阿苏健康农园", "南阿苏村 河阳", "南阿苏的草莓采摘农园。"],
        ["阿苏草莓田 木之内农园", "南阿苏村 立野", "南阿苏的草莓采摘农园。"],
        ["Couples Fruit Country", "阿苏市 西町", "阿苏市的草莓采摘农园。"],
        ["高藤农园", "阿苏市 一之宫町宫地", "阿苏市的草莓采摘农园。"],
        ["心草莓园", "南阿苏村 中松", "可采摘土壤栽培草莓的农园。"],
        ["南阿苏 Fureai 农园", "南阿苏村 一关", "有不限时吃到饱的草莓采摘农园，无需预约(先到先得)。"],
        ["南阿苏 岩下家草莓园", "南阿苏村 两併", "南阿苏的草莓采摘农园。"],
        ["“终于找到的珍藏草莓田”", "南阿苏村 两併", "南阿苏的草莓采摘农园。"],
        ["Aso Be 队 电动山地车之旅", "集合:道之站阿苏(阿苏市 黑川)", "与熟悉阿苏自然的导游一起骑电动助力山地车。"],
        ["MOYAI Tourist hub(自行车租赁)", "阿苏市 黑川(JR阿苏站前)", "在JR阿苏站前可租借自行车。"],
        ["阿苏骑行・攀岩基地 CLAMP", "阿苏市 内牧", "位于内牧温泉的骑行与攀岩基地。"],
        ["南阿苏活动中心", "南阿苏村 久石(公路休息站 阿苏望之乡久木野内)", "位于公路休息站内的自行车租赁点。"],
        ["阿苏卡德利动物乐园", "阿苏市 黑川", "可与熊、猫狗、水豚等动物互动。园内还有直升机观光。"],
        ["阿苏农场乐园 动物王国", "南阿苏村 河阳", "可以给水豚、火烈鸟等约35种动物喂食(饲料另付费)。"],
        ["哞哞农场 竹原牧场", "阿苏市 西町", "位于阿苏市的牧场。"],
        ["南阿苏亲子动物园 Fairy Tale", "高森町 色见", "可以与动物互动的南阿苏动物园。"],
        ["九重自然动物园", "大分县 九重町", "位于九重连山脚下、大分县九重町的动物园。"],
        ["熊本市动植物园", "熊本市 东区", "集动物园与植物园于一体的熊本市设施。"]
      ]
    },
    "zh-TW": {
      band: "阿蘇的戶外活動", hp: "官方網站", bandS: "騎馬・熱氣球・草莓採摘等", back: "返回", pick: "請選擇一個類別。",
      note: "所需時間為開車的大約時間。費用、營業日及是否需要預約，請查看各設施的官方資訊。如有疑問，請詢問工作人員。",
      mapT: "與鳴鳳堂的位置關係", mapN: "「鳴」是鳴鳳堂。點擊數字可跳到該地點的介紹。可用兩根手指移動地圖。",
      route: "查看從鳴鳳堂出發的路線", map: "地圖", nav: "路線", min: "分鐘", me: "鳴",
      cats: { h: ["騎馬", "草原騎馬・牽馬體驗"], s: ["空中體驗", "熱氣球・飛行傘"], i: ["草莓採摘", "南阿蘇的農園(冬季至春季)"], c: ["騎行", "電動登山車導覽・自行車租借"], f: ["牧場・動物", "乳製品工坊・與動物互動"] },
      lead: { h: "騎馬穿行於阿蘇的草原和樹林。部分設施有身高和體重限制。", s: "熱氣球僅在天氣良好的清晨進行，需提前一天預約。", i: "草莓採摘季節為冬季至春季(約12月至5月)。草莓採完後當天可能提前結束。", c: "與導遊一起騎電動輔助登山車的導覽活動。", f: "可以與動物互動的設施，以及牧場的乳製品工坊。" },
      sp: [
        ["阿蘇馬牧場", "阿蘇市 永草", "距離鳴鳳堂最近的騎馬牧場。"],
        ["阿蘇高地騎馬俱樂部", "阿蘇市 乙姬", "有牽馬路線到遠程騎行，還有在星空下騎行的夜間路線。"],
        ["阿蘇草千里騎馬俱樂部", "阿蘇市 草千里濱", "可在草千里濱草原上騎馬的騎馬俱樂部。"],
        ["夢★大地 Green Valley", "阿蘇市 湯浦(北外輪山)", "位於大觀峰附近外輪山上的騎馬俱樂部，可在草原中騎馬前行。"],
        ["El Patio 牧場", "阿蘇市 一之宮町(山並公路沿線)", "在可遠眺阿蘇五岳和九重連山的草原上，有從牽馬到騎馬健行共8條路線。"],
        ["阿蘇騎馬俱樂部 Bluegrass", "高森町 高森", "位於南阿蘇高森町的騎馬俱樂部，園內設有餐廳和住宿。"],
        ["阿蘇 Nature Land", "阿蘇市 內牧", "可體驗熱氣球(清晨)和飛行傘，均有教練陪同。"],
        ["阿蘇健康農園", "南阿蘇村 河陽", "南阿蘇的草莓採摘農園。"],
        ["阿蘇草莓田 木之內農園", "南阿蘇村 立野", "南阿蘇的草莓採摘農園。"],
        ["Couples Fruit Country", "阿蘇市 西町", "阿蘇市的草莓採摘農園。"],
        ["高藤農園", "阿蘇市 一之宮町宮地", "阿蘇市的草莓採摘農園。"],
        ["心草莓園", "南阿蘇村 中松", "可採摘土壤栽培草莓的農園。"],
        ["南阿蘇 Fureai 農園", "南阿蘇村 一關", "有不限時吃到飽的草莓採摘農園，無需預約(先到先得)。"],
        ["南阿蘇 岩下家草莓園", "南阿蘇村 兩併", "南阿蘇的草莓採摘農園。"],
        ["「終於找到的珍藏草莓田」", "南阿蘇村 兩併", "南阿蘇的草莓採摘農園。"],
        ["Aso Be 隊 電動登山車之旅", "集合:道之站阿蘇(阿蘇市 黑川)", "與熟悉阿蘇自然的導遊一起騎電動輔助登山車。"],
        ["MOYAI Tourist hub(自行車租借)", "阿蘇市 黑川(JR阿蘇站前)", "在JR阿蘇站前可租借自行車。"],
        ["阿蘇騎行・攀岩基地 CLAMP", "阿蘇市 內牧", "位於內牧溫泉的騎行與攀岩基地。"],
        ["南阿蘇活動中心", "南阿蘇村 久石(公路休息站 阿蘇望之鄉久木野內)", "位於公路休息站內的自行車租借點。"],
        ["阿蘇卡德利動物樂園", "阿蘇市 黑川", "可與熊、貓狗、水豚等動物互動。園內還有直升機觀光。"],
        ["阿蘇農場樂園 動物王國", "南阿蘇村 河陽", "可以餵食水豚、紅鶴等約35種動物(飼料另外收費)。"],
        ["哞哞農場 竹原牧場", "阿蘇市 西町", "位於阿蘇市的牧場。"],
        ["南阿蘇親子動物園 Fairy Tale", "高森町 色見", "可以與動物互動的南阿蘇動物園。"],
        ["九重自然動物園", "大分縣 九重町", "位於九重連山山腳、大分縣九重町的動物園。"],
        ["熊本市動植物園", "熊本市 東區", "結合動物園與植物園的熊本市設施。"]
      ]
    },
    ko: {
      band: "아소의 액티비티", hp: "공식 사이트", bandS: "승마・열기구・딸기 따기 등", back: "뒤로", pick: "보고 싶은 항목을 선택해 주세요.",
      note: "소요 시간은 차량 기준의 대략적인 시간입니다. 요금・영업일・예약 필요 여부는 각 시설의 공식 정보를 확인해 주세요. 궁금한 점은 직원에게 문의해 주세요.",
      mapT: "메이호도에서의 위치", mapN: "「鳴」이 메이호도입니다. 번호를 누르면 해당 장소 안내로 이동합니다. 지도는 두 손가락으로 움직일 수 있습니다.",
      route: "메이호도에서 가는 길 보기", map: "지도", nav: "길찾기", min: "분", me: "鳴",
      cats: { h: ["승마", "초원 트레킹・말 끌어주기 체험"], s: ["하늘 체험", "열기구・패러글라이딩"], i: ["딸기 따기", "미나미아소의 농원(겨울~봄)"], c: ["사이클링", "전기 산악자전거 투어・자전거 대여"], f: ["목장・동물", "유제품 공방・동물과의 교감"] },
      lead: { h: "아소의 초원과 숲을 말을 타고 걷습니다. 키와 체중 제한이 있는 시설도 있습니다.", s: "열기구는 날씨가 좋은 날 이른 아침에만 운행합니다. 전날까지 예약이 필요합니다.", i: "딸기 따기는 겨울부터 봄까지(대략 12월~5월)입니다. 딸기가 다 떨어지면 일찍 끝나는 날도 있습니다.", c: "가이드와 함께 전기 어시스트 산악자전거를 타는 투어입니다.", f: "동물과 교감할 수 있는 시설과 목장의 유제품 공방입니다." },
      sp: [
        ["아소 우마 목장", "아소시 나가쿠사", "메이호도에서 가장 가까운 승마 목장입니다."],
        ["아소 하이랜드 승마 클럽", "아소시 오토히메", "말을 끌어주는 코스부터 장거리 코스까지 있으며, 밤하늘 아래를 걷는 야간 코스도 있습니다."],
        ["아소 구사센리 승마 클럽", "아소시 구사센리가하마", "구사센리가하마 초원에서 말을 탈 수 있는 승마 클럽입니다."],
        ["유메다이치 그린밸리", "아소시 유노우라(북쪽 외륜산)", "다이칸보 근처 외륜산 위의 승마 클럽으로, 초원을 말을 타고 달릴 수 있습니다."],
        ["엘 파티오 목장", "아소시 이치노미야마치(야마나미 하이웨이)", "아소 오악과 구주 연산이 보이는 초원에서, 말 끌어주기부터 트레킹까지 8개 코스가 있습니다."],
        ["아소 승마 클럽 블루그래스", "다카모리정", "미나미아소 다카모리정의 승마 클럽입니다. 같은 부지에 식당과 숙소가 있습니다."],
        ["아소 네이처랜드", "아소시 우치노마키", "열기구(이른 아침)와 패러글라이딩을 강사와 함께 체험할 수 있습니다."],
        ["아소 건강농원", "미나미아소무라 가와요", "미나미아소의 딸기 따기 농원입니다."],
        ["아소 딸기밭 기노우치 농원", "미나미아소무라 다테노", "미나미아소의 딸기 따기 농원입니다."],
        ["커플즈 프루츠 컨트리", "아소시 니시마치", "아소시의 딸기 따기 농원입니다."],
        ["高藤農園 (딸기 농원)", "아소시 이치노미야마치 미야지", "아소시의 딸기 따기 농원입니다."],
        ["고코로 딸기농원", "미나미아소무라 나카마쓰", "흙에서 키운 딸기를 딸 수 있는 농원입니다."],
        ["미나미아소 후레아이 농원", "미나미아소무라 이치노세키", "시간 제한 없이 먹을 수 있는 딸기 따기 농원입니다. 예약 없이(선착순) 이용할 수 있습니다."],
        ["미나미아소 이와시타네 딸기농원", "미나미아소무라 료헤이", "미나미아소의 딸기 따기 농원입니다."],
        ["얏토 미쓰케타 돗테오키노 이치고바타케", "미나미아소무라 료헤이", "미나미아소의 딸기 따기 농원입니다."],
        ["아소 Be대 E-MTB 투어", "집합: 미치노에키 아소(아소시 구로카와)", "아소의 자연을 잘 아는 가이드와 전기 어시스트 산악자전거를 탑니다."],
        ["MOYAI Tourist hub(자전거 대여)", "아소시 구로카와(JR 아소역 앞)", "JR 아소역 앞에서 자전거를 빌릴 수 있습니다."],
        ["아소 사이클・클라이밍 베이스 CLAMP", "아소시 우치노마키", "우치노마키 온천에 있는 자전거와 클라이밍 거점입니다."],
        ["액티비티 센터 미나미아소", "미나미아소촌 구시(휴게소 아소보노사토 구기노 내)", "휴게소 안에 있는 자전거 대여 거점입니다."],
        ["아소 카드리 도미니언", "아소시 구로카와", "곰, 개, 고양이, 카피바라 등과 교감할 수 있는 시설입니다. 원내에서 헬리콥터 유람도 있습니다."],
        ["아소 팜랜드 동물왕국", "미나미아소촌 가와요", "카피바라, 플라밍고 등 약 35종의 동물에게 먹이를 줄 수 있습니다(먹이는 별도 요금)."],
        ["모모 팜 다케하라 목장", "아소시 니시마치", "아소시의 목장입니다."],
        ["미나미아소 동물원 페어리 테일", "다카모리정 시키미", "동물과 교감할 수 있는 미나미아소의 동물원입니다."],
        ["구주 자연동물원", "오이타현 고코노에정", "구주 연산 기슭, 오이타현 고코노에정의 동물원입니다."],
        ["구마모토시 동식물원", "구마모토시 히가시구", "동물원과 식물원이 함께 있는 구마모토시의 시설입니다."]
      ]
    },
    th: {
      band: "กิจกรรมในอาโสะ", hp: "เว็บไซต์ทางการ", bandS: "ขี่ม้า บอลลูน เก็บสตรอว์เบอร์รี", back: "กลับ", pick: "กรุณาเลือกหมวดหมู่",
      note: "เวลาเดินทางเป็นเวลาโดยประมาณเมื่อไปด้วยรถยนต์ กรุณาตรวจสอบราคา วันเปิดทำการ และการจองจากข้อมูลทางการของแต่ละสถานที่ หากมีข้อสงสัย สอบถามพนักงานได้",
      mapT: "ตำแหน่งจากเมโฮโด", mapN: "“鳴” คือเมโฮโด แตะตัวเลขเพื่อไปยังข้อมูลของสถานที่นั้น เลื่อนแผนที่ด้วยสองนิ้ว",
      route: "ดูเส้นทางจากเมโฮโด", map: "แผนที่", nav: "เส้นทาง", min: "นาที", me: "鳴",
      cats: { h: ["ขี่ม้า", "ขี่ม้าบนทุ่งหญ้า จูงม้า"], s: ["กิจกรรมบนท้องฟ้า", "บอลลูน พาราไกลดิ้ง"], i: ["เก็บสตรอว์เบอร์รี", "ฟาร์มในมินามิอาโสะ (ฤดูหนาว–ฤดูใบไม้ผลิ)"], c: ["ปั่นจักรยาน", "ทัวร์จักรยานเสือภูเขาไฟฟ้า・เช่าจักรยาน"], f: ["ฟาร์มและสัตว์", "โรงทำผลิตภัณฑ์นม สัมผัสสัตว์"] },
      lead: { h: "ขี่ม้าผ่านทุ่งหญ้าและป่าของอาโสะ บางแห่งมีข้อจำกัดเรื่องส่วนสูงและน้ำหนัก", s: "บอลลูนขึ้นเฉพาะตอนเช้าตรู่ในวันที่อากาศดี ต้องจองภายในวันก่อนหน้า", i: "ฤดูเก็บสตรอว์เบอร์รีคือฤดูหนาวถึงฤดูใบไม้ผลิ (ประมาณธันวาคม–พฤษภาคม) บางวันปิดเร็วเมื่อผลหมด", c: "ทัวร์ปั่นจักรยานเสือภูเขาไฟฟ้ากับไกด์", f: "สถานที่สัมผัสสัตว์ และโรงทำผลิตภัณฑ์นมของฟาร์ม" },
      sp: [
        ["ฟาร์มม้าอาโสะ (Aso Uma Bokujo)", "นางาคุสะ เมืองอาโสะ", "ฟาร์มขี่ม้าที่อยู่ใกล้เมโฮโดที่สุด"],
        ["Aso Highland Riding Club", "โอโตฮิเมะ เมืองอาโสะ", "มีตั้งแต่คอร์สจูงม้าไปจนถึงขี่ระยะไกล และคอร์สกลางคืนใต้ท้องฟ้าเต็มไปด้วยดาว"],
        ["Aso Kusasenri Riding Club", "คุซะเซนริ เมืองอาโสะ", "ขี่ม้าบนทุ่งหญ้าคุซะเซนริงะฮามะ"],
        ["Green Valley", "ยุโนอุระ เมืองอาโสะ (ขอบปล่องด้านเหนือ)", "คลับขี่ม้าบนขอบปล่องภูเขาไฟใกล้ไดคันโบ ขี่ม้าออกไปบนทุ่งหญ้าได้"],
        ["El Patio Ranch", "อิจิโนมิยะ เมืองอาโสะ (ถนนยามานามิ)", "มี 8 คอร์ส ตั้งแต่จูงม้าจนถึงเทรกกิ้ง บนทุ่งหญ้าที่มองเห็นภูเขาอาโสะและคุจู"],
        ["Aso Riding Club Bluegrass", "เมืองทากาโมริ", "คลับขี่ม้าที่ทากาโมริ ทางใต้ของอาโสะ มีร้านอาหารและที่พักในพื้นที่"],
        ["Aso Nature Land", "อุจิโนมากิ เมืองอาโสะ", "บอลลูน (เช้าตรู่) และพาราไกลดิ้ง พร้อมผู้สอน"],
        ["Aso Kenko Farm", "คาวาโย มินามิอาโสะ", "ฟาร์มเก็บสตรอว์เบอร์รีในมินามิอาโสะ"],
        ["Aso Strawberry Field (Kinouchi Farm)", "ทาเทโนะ มินามิอาโสะ", "ฟาร์มเก็บสตรอว์เบอร์รีในมินามิอาโสะ"],
        ["Couples Fruit Country", "นิชิมาจิ อาโสะ", "ฟาร์มเก็บสตรอว์เบอร์รีในเมืองอาโสะ"],
        ["高藤農園 (strawberry farm)", "อิจิโนะมิยะ อาโสะ", "ฟาร์มเก็บสตรอว์เบอร์รีในเมืองอาโสะ"],
        ["Kokoro Strawberry Farm", "นากามัตสึ มินามิอาโสะ", "ฟาร์มเก็บสตรอว์เบอร์รีที่ปลูกในดิน"],
        ["Minamiaso Fureai Farm", "อิจิโนเซกิ มินามิอาโสะ", "เก็บสตรอว์เบอร์รีแบบกินไม่อั้นไม่จำกัดเวลา ไม่ต้องจอง (มาก่อนได้ก่อน)"],
        ["Iwashita Strawberry Farm", "เรียวเฮ มินามิอาโสะ", "ฟาร์มเก็บสตรอว์เบอร์รีในมินามิอาโสะ"],
        ["Yatto Mitsuketa Totteoki no Ichigo-batake", "เรียวเฮ มินามิอาโสะ", "ฟาร์มเก็บสตรอว์เบอร์รีในมินามิอาโสะ"],
        ["Aso Be-tai ทัวร์ E-MTB", "จุดนัดพบ: มิจิโนะเอกิอาโสะ (คุโรคาวะ)", "ปั่นจักรยานเสือภูเขาไฟฟ้ากับไกด์ท้องถิ่น"],
        ["MOYAI Tourist hub (เช่าจักรยาน)", "คุโรกาวะ เมืองอาโสะ (หน้าสถานี JR อาโสะ)", "เช่าจักรยานได้ที่หน้าสถานี JR อาโสะ"],
        ["Aso Cycle & Climbing Base CLAMP", "อุจิโนมากิ เมืองอาโสะ", "ฐานสำหรับปั่นจักรยานและปีนผาในอุจิโนมากิออนเซ็น"],
        ["Activity Center Minamiaso", "คุกิโนะ มินามิอาโสะ (ในมิจิโนะเอกิ อาโซโบโนะซาโตะ คุกิโนะ)", "จุดเช่าจักรยานภายในมิจิโนะเอกิ"],
        ["Aso Cuddly Dominion", "คุโรคาวะ เมืองอาโสะ", "สัมผัสหมี สุนัข แมว คาปิบารา และอื่น ๆ มีเฮลิคอปเตอร์ชมวิวในสวน"],
        ["Aso Farm Land – Animal Kingdom", "คาวาโยะ มินามิอาโสะ", "ให้อาหารสัตว์ราว 35 ชนิด เช่น คาปิบารา และนกฟลามิงโก (ค่าอาหารสัตว์แยกต่างหาก)"],
        ["Moo Moo Farm Takehara Ranch", "นิชิมาจิ เมืองอาโสะ", "ฟาร์มปศุสัตว์ในเมืองอาโสะ"],
        ["Minamiaso Petting Zoo Fairy Tale", "ชิกิมิ เมืองทากาโมริ", "สวนสัตว์ที่สัมผัสสัตว์ได้ ทางใต้ของอาโสะ"],
        ["Kuju Natural Zoo", "โคโคโนเอะ จังหวัดโออิตะ", "สวนสัตว์ที่เชิงเขาคุจู จังหวัดโออิตะ"],
        ["Kumamoto City Zoological and Botanical Gardens", "ฮิงาชิ เมืองคุมาโมโตะ", "สวนสัตว์และสวนพฤกษศาสตร์ในเมืองคุมาโมโตะ"]
      ]
    }
  };
  function lg() { var l = "en"; try { l = LG; } catch (e) {} l = String(l || "en"); return TX[l] ? l : (TX[l.slice(0, 2)] ? l.slice(0, 2) : "en"); }
  function T() { return TX[lg()]; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function gm(path) { return "https://www.google.com/maps/" + path; }
  var css = document.createElement("style");
  css.textContent =
    "#qk .gm5-exp.act-b{background-image:linear-gradient(90deg,rgba(8,12,16,.86) 0%,rgba(8,12,16,.55) 48%,rgba(8,12,16,.08) 100%),url(" + IMG + ")!important;background-size:cover!important;background-position:center 40%!important;background-repeat:no-repeat!important}" +
    "#qk .gm5-exp.act-b .gm5-qi{background:none!important;-webkit-mask:none!important;mask:none!important;display:flex;align-items:center;justify-content:center}" +
    "#qk .gm5-exp.act-b .gm5-qi svg{width:26px;height:26px}" +
    "#act-o{position:fixed;inset:0;z-index:9000;background:#f6f3ec;overflow-y:auto;-webkit-overflow-scrolling:touch;font-family:inherit;color:#1c2333}" +
    "#act-o .ah{position:sticky;top:0;z-index:1200;background:#151b2b;color:#fff;padding:12px max(16px,calc(50% - 306px));display:flex;align-items:center;gap:12px}" +
    "#act-o .ab{flex:none;border:1px solid #b8933f;border-radius:20px;padding:5px 12px;font-size:13px;color:#e8d7a8;background:none;font-family:inherit}" +
    "#act-o .ah small{display:block;font-size:9px;letter-spacing:.3em;color:#c9a45a}#act-o .ah b{font-size:19px;letter-spacing:.12em;font-weight:500}" +
    "#act-o .ai{max-width:640px;margin:0 auto;padding:14px 14px 40px}" +
    "#act-o .al{font-size:13px;color:#555;text-align:center;margin:4px 0 14px}" +
    "#act-o .ac{display:flex;align-items:center;gap:12px;width:100%;text-align:left;background:#fff;border:0;border-radius:14px;padding:14px;margin:0 0 10px;box-shadow:0 1px 3px rgba(0,0,0,.07);font-family:inherit;color:inherit;cursor:pointer}" +
    "#act-o .ac i{flex:none;width:40px;height:40px;background:transparent;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:18px}" +
    "#act-o .ac b{display:block;font-size:16px;font-weight:600;letter-spacing:.06em}#act-o .ac span span{display:block;font-size:12px;color:#777;margin-top:2px}" +
    "#act-o .ac:after{content:'›';margin-left:auto;color:#b8933f;font-size:20px}" +
    "#act-o .an{background:#fff;border-left:3px solid #c9a45a;border-radius:8px;font-size:13px;padding:10px 12px;color:#555;margin:4px 0 12px;line-height:1.75}" +
    "#act-o .am{position:relative;z-index:0;isolation:isolate;background:#fff;border:1px solid #e7dcc2;border-radius:12px;overflow:hidden;margin:0 0 14px}" +
    "#act-o .am .t{padding:9px 12px;font-size:13px;color:#9a7a35}#act-o .am .mp{height:260px;background:#e9eedd}#act-o .am .n{font-size:11.5px;color:#777;padding:8px 12px;border-top:1px solid #eee;line-height:1.6}" +
    "#act-o .pin{width:26px;height:26px;border-radius:50%;background:#fff6e0;border:2px solid #b8933f;color:#6b5420;font:700 12px/22px sans-serif;text-align:center;box-shadow:0 1px 3px rgba(0,0,0,.3)}" +
    "#act-o .pin.me{background:#151b2b;border-color:#151b2b;color:#fff;width:30px;height:30px;line-height:26px;font-size:13px}" +
    "#act-o .ad{background:#fff;border-radius:14px;padding:14px;margin:0 0 12px;box-shadow:0 1px 3px rgba(0,0,0,.07);scroll-margin-top:80px}" +
    "#act-o .ad.hl{box-shadow:0 0 0 2px #c9a45a}" +
    "#act-o .dt{display:flex;align-items:flex-start;gap:9px}#act-o .no{flex:none;width:24px;height:24px;border:1px solid #b8933f;border-radius:50%;font-size:12px;display:flex;align-items:center;justify-content:center;color:#6b5420;margin-top:2px}" +
    "#act-o .dt b{flex:1;font-size:16px;font-weight:600;line-height:1.45}#act-o .tm{text-align:right;color:#b8933f;font-size:22px;line-height:1;white-space:nowrap}#act-o .tm small{font-size:11px}#act-o .tm div{font-size:11px;color:#666;margin-top:3px}" +
    "#act-o .ar{display:inline-block;background:#f3ead4;font-size:11px;padding:3px 9px;border-radius:10px;margin:8px 0 6px}" +
    "#act-o .ds{font-size:13.5px;line-height:1.8;color:#333}" +
    "#act-o .bt{display:flex;gap:7px;margin-top:10px;flex-wrap:wrap}#act-o .bt a{border:1px solid #333;border-radius:18px;padding:6px 13px;font-size:12.5px;color:#1c2333;text-decoration:none}#act-o .act-em iframe{display:block;width:100%;height:300px;border:1px solid #e7dcc2;border-radius:14px;margin-top:12px}#act-o .bt button.act-rg{font-family:inherit;cursor:pointer;border:1px solid #b8933f;border-radius:18px;padding:6px 13px;font-size:12.5px;color:#8a6d2b;background:#fff}#act-o .bt a.act-rg{border-color:#b8933f;color:#8a6d2b;background:#fff}";
  document.head.appendChild(css);
  var IC = '<svg viewBox="0 0 24 24" fill="none" stroke="#c9a45a" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M2 19l6-9 4 5 3-4 7 8z"/><circle cx="17" cy="6" r="2"/></svg>';
  var CLM = { ja: "地図を閉じる", en: "Close map", zh: "关闭地图", "zh-TW": "關閉地圖", ko: "지도 닫기", th: "ปิดแผนที่" };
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
        '<button type="button" class="act-rg" data-e="' + i + '">' + esc(t.route) + '</button>' +
        '<a target="_blank" rel="noopener" href="' + gm("search/?api=1&query=" + encodeURIComponent(s.q)) + '">' + esc(t.map) + '</a>' +
        '<a target="_blank" rel="noopener" href="' + gm("dir/?api=1&destination=" + s.ll.join(",") + "&travelmode=driving") + '">' + esc(t.nav) + '</a>' + (s.u ? '<a target="_blank" rel="noopener" href="' + s.u + '">' + esc(s.u.indexOf('instagram.com') >= 0 ? 'Instagram' : (t.hp || 'Website')) + '</a>' : '') + '</div><div class="act-em"></div></div>';
    }).join("");
    b.innerHTML = '<div class="an">' + esc(t.lead[k]) + '</div><div class="am"><div class="t">' + esc(t.mapT) + '</div><div class="mp"></div><div class="n">' + esc(t.mapN) + '</div></div>' + cards + '<div class="an">' + esc(t.note) + '</div>';
    [].forEach.call(b.querySelectorAll("button.act-rg"), function (bt) { bt.addEventListener("click", function () { var card = bt.closest(".ad"), box = card.querySelector(".act-em"), t2 = T(); if (box.firstChild) { box.innerHTML = ""; bt.textContent = t2.route; return; } var s = SP[+bt.getAttribute("data-e")]; var hl = { ja: "ja", en: "en", zh: "zh-CN", "zh-TW": "zh-TW", ko: "ko", th: "th" }[lg()] || "en"; box.innerHTML = '<iframe loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?saddr=' + ME.join(",") + '&daddr=' + s.ll.join(",") + '&hl=' + hl + '&output=embed"></iframe>'; bt.textContent = CLM[lg()] || CLM.en; }); });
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
      for (var i = 0; i < bs.length; i++) { if (!bs[i].classList.contains("act-r") && !bs[i].classList.contains("gm5-hide") && bs[i].getAttribute("data-x") !== "act" && (bs[i].getAttribute("data-q") || bs[i].getAttribute("data-i") || bs[i].getAttribute("data-x"))) { src = bs[i]; break; } }
      if (!src) return;
      var t = T(), r = c1.querySelector("button.act-r");
      if (!r) {
        r = src.cloneNode(true); r.classList.add("act-r");
        ["data-q", "data-i", "id", "onclick"].forEach(function (a) { r.removeAttribute(a); }); r.setAttribute("data-x", "act");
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
})();</script><script>(function TRN_CLIENT_() {
  /* 時刻は 2026-12 時点: JR九州 駅別時刻表(2026-12-07 月)、産交バス(2026-10-01 改正)、九州横断バス(2025-10-01 改正) */
  var D = {
    ichi: {
      up: [["5:34","o"],["6:14","o"],["6:56","o"],["9:36","o"],["13:16","o"],["14:49","o"],["16:54","o"],["17:59","o"],["18:51","o"],["20:01","o"],["21:11","o"],["22:05","k"]],
      dn: [["6:21","m"],["7:38","m"],["9:18","m"],["12:01","m"],["14:09","m"],["15:32","m"],["17:04","m"],["18:09","m"],["19:02","m"],["19:43","m"],["21:02","m"],["22:12","m"],["23:34","m"]]
    },
    aso: {
      up: [["5:25","o"],["6:05","o"],["6:47","o"],["8:05","o"],["10:08","k","x2"],["10:27","o"],["12:12","k","a2"],["13:08","o"],["13:57","k","x4"],["14:40","o"],["15:56","k","a4"],["16:45","o"],["17:25","k","x6"],["17:50","o"],["18:42","o"],["19:52","o"],["20:59","o"],["21:56","k"]],
      dn: [["6:30","m"],["7:47","m"],["9:28","m"],["9:56","oi","x1"],["11:27","m","a1"],["12:10","m"],["13:18","oi","x3"],["14:21","m"],["15:06","m","a3"],["15:52","m"],["16:48","b","x5"],["17:14","m"],["18:19","m"],["19:11","m"],["19:53","m"],["21:11","m"],["22:22","m"],["23:43","m"]]
    },
    yama: [["9:40","y"],["10:25","y"],["11:50","y"],["12:45","y"],["13:25","y"],["14:10","y"],["14:35","y"]],
    taka: [["9:05","t"],["12:23","t"],["16:00","t"]],
    kusa: [["10:58","e"],["11:10","e"],["12:00","e"],["12:45","e"],["13:20","e"],["13:55","e"],["14:08","e"],["14:30","e"],["14:55","e"],["15:45","e"],["16:35","e"],["17:13","e"]],
    odK: [["11:43","12:37","13:23"],["16:23","17:17","18:03"],["17:23","18:17","19:03"]],
    odB: [["9:24","10:15","11:48",""],["10:24","11:15","12:48",""],["14:09","15:00","16:33","17:29"]]
  };
  var U = {
    jr1: "https://www.jrkyushu-timetable.jp/cgi-bin/jr-k_time/tt_dep.cgi?c=28597",
    jr2: "https://www.jrkyushu-timetable.jp/cgi-bin/jr-k_time/tt_dep.cgi?c=28588",
    od: "https://www.sankobus.jp/bus/oudan/jikoku/",
    nv: "https://transfer.navitime.biz/sankobus/pc/map/Top"
  };
  var TX = {
    ja: {
      tJ: "電車（JR）", tB: "バス",
      b: "公共交通機関", bS: "電車・バスの時刻と行き先", back: "戻る",
      lead: "鳴鳳堂から一番近い駅は JR市ノ川駅（徒歩約30分）です。特急が止まるJR阿蘇駅の前から、阿蘇山行きのバスと九州横断バスが出ています。",
      pkH: "駅までの送迎（無料）", pk: "前もってお知らせいただければ、JR市ノ川駅・JR阿蘇駅まで車でお送り・お迎えします。",
      pkB: "送迎を頼む", txB: "タクシーの予約",
      pkMsg: "駅までの送迎をお願いします。\n駅(市ノ川駅/阿蘇駅):\nお送り・お迎え:\n日にち:\n列車・バスの時刻:\n人数:",
      next: "次の便", past: "本日の運行は終わりました",
      s1: "JR市ノ川駅", s1s: "最寄り駅・鳴鳳堂から徒歩約30分", up: "熊本方面", dn: "宮地・大分方面",
      n1: "肥後大津行きは、肥後大津駅で熊本行きに乗り換えます。",
      s2: "JR阿蘇駅", s2s: "特急が止まる駅",
      n2: "赤い時刻は特急です（特急券が必要です）。「あそぼーい！」は運転しない日があります。",
      s3: "阿蘇山・草千里へのバス", s3s: "阿蘇駅前のバス停から（産交バス）",
      yH: "阿蘇山上ターミナル行き", yS: "草千里まで約26分・1,000円",
      tH: "高千穂バスセンター行き", tS: "阿蘇山上・高森経由",
      kH: "帰り：草千里から阿蘇駅前行き", kS: "",
      n3: "火口見学ができるかどうかは、「観光案内」の一番上でご確認ください。",
      s4: "九州横断バス", s4s: "阿蘇駅前のバス停から（座席の予約ができます）",
      oK: "熊本空港・熊本駅方面", oB: "黒川温泉・由布院・別府方面",
      cA: "阿蘇駅前", cAp: "熊本空港", cK: "熊本駅前", cKu: "黒川温泉", cY: "由布院", cB: "別府",
      foot: "時刻は2026年12月時点の各社の時刻表をもとにしています。変わることがありますので、ご乗車前に公式の時刻表もご確認ください。",
      lk: ["JR九州 市ノ川駅の時刻表", "JR九州 阿蘇駅の時刻表", "産交バス 九州横断バス", "産交バス 時刻表検索"],
      d: { o: "肥後大津", k: "熊本", m: "宮地", oi: "大分", b: "別府", y: "阿蘇山上", t: "高千穂", e: "阿蘇駅前" },
      x: { x: "九州横断特急", a: "あそぼーい！" }
    },
    en: {
      tJ: "Train (JR)", tB: "Bus",
      b: "Public transport", bS: "Train and bus times", back: "Back",
      lead: "The nearest station to Meihodo is JR Ichinokawa (about 30 minutes on foot). Buses to Mt. Aso and the Kyushu Odan Bus leave from in front of JR Aso Station, where limited express trains stop.",
      pkH: "Free station transfer", pk: "Let us know in advance and we will drive you to or pick you up from JR Ichinokawa Station or JR Aso Station.",
      pkB: "Request a transfer", txB: "Book a taxi",
      pkMsg: "I would like a transfer to/from the station.\nStation (Ichinokawa / Aso):\nDrop-off or pick-up:\nDate:\nTrain/bus time:\nNumber of people:",
      next: "Next", past: "No more departures today",
      s1: "JR Ichinokawa Station", s1s: "Nearest station, about 30 min on foot", up: "To Kumamoto", dn: "To Miyaji / Oita",
      n1: "Trains for Higo-Ozu: change at Higo-Ozu for Kumamoto.",
      s2: "JR Aso Station", s2s: "Limited express trains stop here",
      n2: "Red times are limited express trains (an express ticket is needed). The Aso Boy! does not run every day.",
      s3: "Bus to Mt. Aso / Kusasenri", s3s: "From the Aso Station bus stop (Sanko Bus)",
      yH: "For Aso-sanjo Terminal", yS: "About 26 min to Kusasenri, ¥1,000",
      tH: "For Takachiho Bus Center", tS: "Via Aso-sanjo and Takamori",
      kH: "Return: Kusasenri to Aso Station", kS: "",
      n3: "Check the top of \"Sightseeing\" to see whether the crater can be visited.",
      s4: "Kyushu Odan Bus", s4s: "From the Aso Station bus stop (seats can be reserved)",
      oK: "To Kumamoto Airport / Kumamoto Sta.", oB: "To Kurokawa Onsen / Yufuin / Beppu",
      cA: "Aso Sta.", cAp: "Airport", cK: "Kumamoto Sta.", cKu: "Kurokawa", cY: "Yufuin", cB: "Beppu",
      foot: "Times are taken from the operators' timetables as of December 2026 and may change. Please also check the official timetables before you travel.",
      lk: ["JR Kyushu: Ichinokawa Station timetable", "JR Kyushu: Aso Station timetable", "Sanko Bus: Kyushu Odan Bus", "Sanko Bus: timetable search"],
      d: { o: "Higo-Ozu", k: "Kumamoto", m: "Miyaji", oi: "Oita", b: "Beppu", y: "Aso-sanjo", t: "Takachiho", e: "Aso Sta." },
      x: { x: "Kyushu Odan Express", a: "Aso Boy!" }
    },
    zh: {
      tJ: "电车（JR）", tB: "巴士",
      b: "公共交通", bS: "电车・巴士时刻与方向", back: "返回",
      lead: "离鸣凤堂最近的车站是JR市之川站（步行约30分钟）。特急停靠的JR阿苏站前，有开往阿苏山的巴士和九州横断巴士。",
      pkH: "车站免费接送", pk: "请提前告知，我们可以开车送您到JR市之川站或JR阿苏站，或到车站接您。",
      pkB: "申请接送", txB: "预约出租车",
      pkMsg: "我想申请车站接送。\n车站(市之川站/阿苏站):\n送站或接站:\n日期:\n电车・巴士时间:\n人数:",
      next: "下一班", past: "今天的班次已结束",
      s1: "JR市之川站", s1s: "最近的车站，步行约30分钟", up: "熊本方向", dn: "宫地・大分方向",
      n1: "开往肥后大津的列车，请在肥后大津站换乘开往熊本的列车。",
      s2: "JR阿苏站", s2s: "特急停靠站",
      n2: "红色时间为特急列车（需要特急票）。「阿苏男孩！」并非每天运行。",
      s3: "前往阿苏山・草千里的巴士", s3s: "阿苏站前巴士站出发（产交巴士）",
      yH: "开往阿苏山上总站", yS: "到草千里约26分钟・1,000日元",
      tH: "开往高千穗巴士中心", tS: "经由阿苏山上・高森",
      kH: "回程：草千里开往阿苏站前", kS: "",
      n3: "火山口能否参观，请查看「观光指南」最上方。",
      s4: "九州横断巴士", s4s: "阿苏站前巴士站出发（可预约座位）",
      oK: "熊本机场・熊本站方向", oB: "黑川温泉・由布院・别府方向",
      cA: "阿苏站前", cAp: "熊本机场", cK: "熊本站前", cKu: "黑川温泉", cY: "由布院", cB: "别府",
      foot: "时刻依据2026年12月各公司的时刻表，可能会有变动。乘车前请同时确认官方时刻表。",
      lk: ["JR九州 市之川站时刻表", "JR九州 阿苏站时刻表", "产交巴士 九州横断巴士", "产交巴士 时刻表查询"],
      d: { o: "肥后大津", k: "熊本", m: "宫地", oi: "大分", b: "别府", y: "阿苏山上", t: "高千穗", e: "阿苏站前" },
      x: { x: "九州横断特急", a: "阿苏男孩！" }
    },
    "zh-TW": {
      tJ: "電車（JR）", tB: "巴士",
      b: "大眾運輸", bS: "電車・巴士時刻與方向", back: "返回",
      lead: "離鳴鳳堂最近的車站是JR市之川站（步行約30分鐘）。特急停靠的JR阿蘇站前，有開往阿蘇山的巴士和九州橫斷巴士。",
      pkH: "車站免費接送", pk: "請事先告知，我們可以開車送您到JR市之川站或JR阿蘇站，或到車站接您。",
      pkB: "申請接送", txB: "預約計程車",
      pkMsg: "我想申請車站接送。\n車站(市之川站/阿蘇站):\n送站或接站:\n日期:\n電車・巴士時間:\n人數:",
      next: "下一班", past: "今天的班次已結束",
      s1: "JR市之川站", s1s: "最近的車站，步行約30分鐘", up: "熊本方向", dn: "宮地・大分方向",
      n1: "開往肥後大津的列車，請在肥後大津站轉乘開往熊本的列車。",
      s2: "JR阿蘇站", s2s: "特急停靠站",
      n2: "紅色時間為特急列車（需要特急券）。「阿蘇男孩！」並非每天行駛。",
      s3: "前往阿蘇山・草千里的巴士", s3s: "阿蘇站前巴士站出發（產交巴士）",
      yH: "開往阿蘇山上總站", yS: "到草千里約26分鐘・1,000日圓",
      tH: "開往高千穗巴士中心", tS: "經由阿蘇山上・高森",
      kH: "回程：草千里開往阿蘇站前", kS: "",
      n3: "火山口能否參觀，請查看「觀光指南」最上方。",
      s4: "九州橫斷巴士", s4s: "阿蘇站前巴士站出發（可預約座位）",
      oK: "熊本機場・熊本站方向", oB: "黑川溫泉・由布院・別府方向",
      cA: "阿蘇站前", cAp: "熊本機場", cK: "熊本站前", cKu: "黑川溫泉", cY: "由布院", cB: "別府",
      foot: "時刻依據2026年12月各公司的時刻表，可能會有變動。搭乘前請同時確認官方時刻表。",
      lk: ["JR九州 市之川站時刻表", "JR九州 阿蘇站時刻表", "產交巴士 九州橫斷巴士", "產交巴士 時刻表查詢"],
      d: { o: "肥後大津", k: "熊本", m: "宮地", oi: "大分", b: "別府", y: "阿蘇山上", t: "高千穗", e: "阿蘇站前" },
      x: { x: "九州橫斷特急", a: "阿蘇男孩！" }
    },
    ko: {
      tJ: "열차 (JR)", tB: "버스",
      b: "대중교통", bS: "열차・버스 시간과 행선지", back: "뒤로",
      lead: "메이호도에서 가장 가까운 역은 JR 이치노카와역(도보 약 30분)입니다. 특급이 서는 JR 아소역 앞에서 아소산행 버스와 규슈 횡단 버스가 출발합니다.",
      pkH: "역까지 무료 송영", pk: "미리 알려 주시면 JR 이치노카와역・JR 아소역까지 차로 모셔다드리거나 모시러 갑니다.",
      pkB: "송영 요청", txB: "택시 예약",
      pkMsg: "역까지 송영을 부탁드립니다.\n역(이치노카와역/아소역):\n배웅 또는 마중:\n날짜:\n열차・버스 시간:\n인원:",
      next: "다음 편", past: "오늘 운행은 끝났습니다",
      s1: "JR 이치노카와역", s1s: "가장 가까운 역・도보 약 30분", up: "구마모토 방면", dn: "미야지・오이타 방면",
      n1: "히고오즈행은 히고오즈역에서 구마모토행으로 갈아탑니다.",
      s2: "JR 아소역", s2s: "특급이 서는 역",
      n2: "빨간 시간은 특급입니다(특급권 필요). '아소보이!'는 운행하지 않는 날이 있습니다.",
      s3: "아소산・구사센리행 버스", s3s: "아소역 앞 버스 정류장에서(산코 버스)",
      yH: "아소산상 터미널행", yS: "구사센리까지 약 26분・1,000엔",
      tH: "다카치호 버스센터행", tS: "아소산상・다카모리 경유",
      kH: "돌아올 때: 구사센리에서 아소역 앞행", kS: "",
      n3: "분화구 견학 가능 여부는 '관광 안내' 맨 위에서 확인해 주세요.",
      s4: "규슈 횡단 버스", s4s: "아소역 앞 버스 정류장에서(좌석 예약 가능)",
      oK: "구마모토 공항・구마모토역 방면", oB: "구로카와 온천・유후인・벳푸 방면",
      cA: "아소역 앞", cAp: "공항", cK: "구마모토역", cKu: "구로카와", cY: "유후인", cB: "벳푸",
      foot: "시간은 2026년 12월 기준 각 회사의 시간표를 바탕으로 했습니다. 바뀔 수 있으니 타시기 전에 공식 시간표도 확인해 주세요.",
      lk: ["JR 규슈 이치노카와역 시간표", "JR 규슈 아소역 시간표", "산코 버스 규슈 횡단 버스", "산코 버스 시간표 검색"],
      d: { o: "히고오즈", k: "구마모토", m: "미야지", oi: "오이타", b: "벳푸", y: "아소산상", t: "다카치호", e: "아소역 앞" },
      x: { x: "규슈 횡단 특급", a: "아소보이!" }
    },
    th: {
      tJ: "รถไฟ (JR)", tB: "รถบัส",
      b: "ขนส่งสาธารณะ", bS: "เวลารถไฟและรถบัส", back: "กลับ",
      lead: "สถานีที่ใกล้เมโฮโดที่สุดคือ JR อิจิโนะคาวะ (เดินประมาณ 30 นาที) รถบัสไปภูเขาอาโซะและรถบัสคิวชูโอดังออกจากหน้าสถานี JR อาโซะ ซึ่งรถไฟด่วนจอด",
      pkH: "รับส่งสถานีฟรี", pk: "แจ้งล่วงหน้า เราจะขับรถไปส่งหรือไปรับที่สถานี JR อิจิโนะคาวะ หรือ JR อาโซะ",
      pkB: "ขอรับส่ง", txB: "จองแท็กซี่",
      pkMsg: "ขอบริการรับส่งสถานี\nสถานี (อิจิโนะคาวะ / อาโซะ):\nไปส่งหรือไปรับ:\nวันที่:\nเวลารถไฟ/รถบัส:\nจำนวนคน:",
      next: "เที่ยวถัดไป", past: "วันนี้ไม่มีเที่ยวแล้ว",
      s1: "สถานี JR อิจิโนะคาวะ", s1s: "สถานีที่ใกล้ที่สุด เดินประมาณ 30 นาที", up: "ไปคุมาโมโตะ", dn: "ไปมิยาจิ / โออิตะ",
      n1: "ขบวนไปฮิโกะโอซุ ให้เปลี่ยนที่ฮิโกะโอซุเพื่อไปคุมาโมโตะ",
      s2: "สถานี JR อาโซะ", s2s: "รถไฟด่วนจอดที่นี่",
      n2: "เวลาสีแดงคือรถไฟด่วน (ต้องมีตั๋วด่วน) Aso Boy! ไม่ได้วิ่งทุกวัน",
      s3: "รถบัสไปภูเขาอาโซะ / คุซะเซ็นริ", s3s: "จากป้ายรถบัสหน้าสถานีอาโซะ (Sanko Bus)",
      yH: "ไปอาโซะซันโจ เทอร์มินัล", yS: "ถึงคุซะเซ็นริประมาณ 26 นาที ¥1,000",
      tH: "ไปทาคาจิโฮ บัสเซ็นเตอร์", tS: "ผ่านอาโซะซันโจและทาคาโมริ",
      kH: "ขากลับ: คุซะเซ็นริ ไปหน้าสถานีอาโซะ", kS: "",
      n3: "ดูด้านบนสุดของ \"ข้อมูลท่องเที่ยว\" ว่าเข้าชมปากปล่องได้หรือไม่",
      s4: "รถบัสคิวชูโอดัง", s4s: "จากป้ายหน้าสถานีอาโซะ (จองที่นั่งได้)",
      oK: "ไปสนามบินคุมาโมโตะ / สถานีคุมาโมโตะ", oB: "ไปคุโรคาวะ / ยูฟุอิน / เบปปุ",
      cA: "สถานีอาโซะ", cAp: "สนามบิน", cK: "คุมาโมโตะ", cKu: "คุโรคาวะ", cY: "ยูฟุอิน", cB: "เบปปุ",
      foot: "เวลาอ้างอิงตารางเวลาของผู้ให้บริการ ณ ธันวาคม 2026 และอาจเปลี่ยนแปลงได้ โปรดตรวจสอบตารางเวลาทางการก่อนเดินทาง",
      lk: ["JR Kyushu: ตารางเวลาสถานีอิจิโนะคาวะ", "JR Kyushu: ตารางเวลาสถานีอาโซะ", "Sanko Bus: รถบัสคิวชูโอดัง", "Sanko Bus: ค้นหาตารางเวลา"],
      d: { o: "ฮิโกะโอซุ", k: "คุมาโมโตะ", m: "มิยาจิ", oi: "โออิตะ", b: "เบปปุ", y: "อาโซะซันโจ", t: "ทาคาจิโฮ", e: "สถานีอาโซะ" },
      x: { x: "Kyushu Odan Express", a: "Aso Boy!" }
    }
  };
  function lg() { var l = "en"; try { l = LG; } catch (e) {} l = String(l || "en"); return TX[l] ? l : (TX[l.slice(0, 2)] ? l.slice(0, 2) : "en"); }
  function T() { return TX[lg()]; }
  function es(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function mins(t) { var p = String(t).split(":"); return Number(p[0]) * 60 + Number(p[1]); }
  function nowM() { var d = new Date(Date.now() + 9 * 3600000); return d.getUTCHours() * 60 + d.getUTCMinutes(); }
  var CSS = "#trn-o{position:fixed;inset:0;z-index:9000;background:#f6f3ec;overflow-y:auto;-webkit-overflow-scrolling:touch;font-family:inherit;color:#1c2333}" +
    "#trn-o .ah{position:sticky;top:0;z-index:5;background:#151b2b;color:#fff;padding:12px max(16px,calc(50% - 306px));display:flex;align-items:center;gap:12px}" +
    "#trn-o .ab{flex:none;border:1px solid #b8933f;border-radius:20px;padding:5px 12px;font-size:13px;color:#e8d7a8;background:none;font-family:inherit}" +
    "#trn-o .ah small{display:block;font-size:9px;letter-spacing:.3em;color:#c9a45a}#trn-o .ah b{font-size:19px;letter-spacing:.12em;font-weight:500}" +
    "#trn-o .ai{max-width:640px;margin:0 auto;padding:14px 14px 40px}" +
    "#trn-o .tb{display:flex;gap:6px;background:#e9e2d0;border-radius:26px;padding:4px;margin:2px 0 14px}#trn-o .tb button{flex:1;border:0;border-radius:22px;padding:10px 6px;font-size:15px;font-family:inherit;background:none;color:#5a5140;font-weight:600;letter-spacing:.05em}#trn-o .tb button.on{background:#151b2b;color:#f1dfae;box-shadow:0 1px 3px rgba(0,0,0,.2)}#trn-o .ld{font-size:14px;line-height:1.75;margin:4px 2px 14px}" +
    "#trn-o .cd{background:#fff;border:1px solid #e6dcc4;border-radius:14px;padding:14px 14px 12px;margin:0 0 14px}" +
    "#trn-o .cd h3{margin:0;font-size:17px;font-weight:600;letter-spacing:.04em}#trn-o .cd .sb{font-size:12px;color:#8a7440;margin:2px 0 10px}" +
    "#trn-o .pk{background:#151b2b;color:#fff;border-color:#151b2b}#trn-o .pk h3{color:#f1dfae}#trn-o .pk p{font-size:13.5px;line-height:1.7;margin:6px 0 12px;color:#e9e4d6}" +
    "#trn-o .bt{display:flex;gap:8px;flex-wrap:wrap}#trn-o .bt button{flex:1 1 140px;border-radius:22px;padding:10px 12px;font-size:14px;font-family:inherit;border:1px solid #c9a45a;background:#c9a45a;color:#151b2b;font-weight:600}#trn-o .bt button.s{background:none;color:#f1dfae}" +
    "#trn-o .dh{font-size:13px;font-weight:600;margin:10px 0 6px;color:#151b2b;display:flex;align-items:center;gap:8px}#trn-o .dh i{font-style:normal;font-size:11px;font-weight:500;color:#fff;background:#b8933f;border-radius:10px;padding:1px 8px}" +
    "#trn-o .tg{display:flex;flex-wrap:wrap;gap:6px}" +
    "#trn-o .tc{min-width:64px;border:1px solid #e3d9c2;border-radius:9px;padding:5px 7px 4px;background:#fbf9f4;text-align:center;line-height:1.25}" +
    "#trn-o .tc b{display:block;font-size:15px;font-weight:600;font-variant-numeric:tabular-nums}#trn-o .tc span{display:block;font-size:10.5px;color:#6a6a6a}" +
    "#trn-o .tc.ex{border-color:#d9a3a3;background:#fff5f4}#trn-o .tc.ex b{color:#b3261e}#trn-o .tc.ex em{display:block;font-style:normal;font-size:9.5px;color:#b3261e}" +
    "#trn-o .tc.ps{opacity:.38}#trn-o .tc.nx{border:2px solid #b8933f;background:#fff8e6;box-shadow:0 1px 4px rgba(184,147,63,.25)}" +
    "#trn-o .nt{font-size:12px;color:#5a5a5a;line-height:1.6;margin:10px 0 0}" +
    "#trn-o table{width:100%;border-collapse:collapse;font-size:13px;font-variant-numeric:tabular-nums}#trn-o th,#trn-o td{border-bottom:1px solid #eee4cf;padding:7px 4px;text-align:center}#trn-o th{font-size:11px;font-weight:500;color:#8a7440}#trn-o td:first-child{font-weight:700;font-size:14.5px}#trn-o tr.ps td{opacity:.38}#trn-o tr.nx td{background:#fff8e6}" +
    "#trn-o .ft{font-size:12px;color:#666;line-height:1.7;margin:4px 2px 10px}#trn-o .lk a{display:block;padding:9px 12px;margin:0 0 7px;background:#fff;border:1px solid #e6dcc4;border-radius:10px;color:#151b2b;text-decoration:none;font-size:13.5px}#trn-o .lk a:after{content:' ›';color:#b8933f}";
  function chips(list, t) {
    var n = nowM(), nx = -1;
    for (var i = 0; i < list.length; i++) { if (mins(list[i][0]) >= n) { nx = i; break; } }
    var h = '<div class="tg">';
    list.forEach(function (r, i) {
      var ex = r[2] ? (r[2].charAt(0) === "x" ? t.x.x : t.x.a) + " " + r[2].slice(1) + (t === TX.ja ? "号" : "") : "";
      var cl = "tc" + (r[2] ? " ex" : "") + (nx < 0 || i < nx ? " ps" : "") + (i === nx ? " nx" : "");
      h += '<div class="' + cl + '"><b>' + es(r[0]) + '</b>' + (ex ? '<em>' + es(ex) + '</em>' : '') + '<span>' + es(t.d[r[1]] || "") + '</span></div>';
    });
    return h + '</div>' + (nx < 0 ? '<div class="nt">' + es(t.past) + '</div>' : '');
  }
  function dh(label, list) { var n = nowM(), x = null; for (var i = 0; i < list.length; i++) { if (mins(list[i][0]) >= n) { x = list[i][0]; break; } } return '<div class="dh">' + es(label) + (x ? '<i>' + es(T().next) + ' ' + es(x) + '</i>' : '') + '</div>'; }
  function tbl(rows, heads) {
    var n = nowM(), nx = -1; for (var i = 0; i < rows.length; i++) { if (mins(rows[i][0]) >= n) { nx = i; break; } }
    var h = '<table><tr>' + heads.map(function (x) { return '<th>' + es(x) + '</th>'; }).join("") + '</tr>';
    rows.forEach(function (r, i) { h += '<tr class="' + (nx < 0 || i < nx ? "ps" : "") + (i === nx ? " nx" : "") + '">' + r.slice(0, heads.length).map(function (c) { return '<td>' + (c ? es(c) : '—') + '</td>'; }).join("") + '</tr>'; });
    return h + '</table>';
  }
  var ov = null, tab = "jr";
  function close() { if (ov) { ov.remove(); ov = null; document.documentElement.style.overflow = ""; } }
  function fill(txt) {
    close();
    try { if (typeof qkFill === "function") { qkFill(txt); return; } } catch (e) {}
    var a = document.getElementById("tx"); if (a) { a.value = txt; try { a.dispatchEvent(new Event("input", { bubbles: true })); } catch (e) {} a.scrollIntoView({ behavior: "smooth", block: "center" }); try { a.focus(); } catch (e) {} }
  }
  function render() {
    if (!ov) return;
    var t = T();
    var h = '<div class="ah"><button type="button" class="ab">‹ ' + es(t.back) + '</button><div><small>MEIHODO</small><b>' + es(t.b) + '</b></div></div><div class="ai">';
    h += '<div class="tb"><button type="button" data-tb="jr" class="' + (tab === "jr" ? "on" : "") + '">' + es(t.tJ) + '</button><button type="button" data-tb="bs" class="' + (tab === "bs" ? "on" : "") + '">' + es(t.tB) + '</button></div>';
    if (tab === "jr") {
    h += '<p class="ld">' + es(t.lead) + '</p>';
    h += '<div class="cd"><h3>' + es(t.s1) + '</h3><div class="sb">' + es(t.s1s) + '</div>' + dh(t.up, D.ichi.up) + chips(D.ichi.up, t) + dh(t.dn, D.ichi.dn) + chips(D.ichi.dn, t) + '<p class="nt">' + es(t.n1) + '</p></div>';
    h += '<div class="cd"><h3>' + es(t.s2) + '</h3><div class="sb">' + es(t.s2s) + '</div>' + dh(t.up, D.aso.up) + chips(D.aso.up, t) + dh(t.dn, D.aso.dn) + chips(D.aso.dn, t) + '<p class="nt">' + es(t.n2) + '<br>' + es(t.n1) + '</p></div>';
    } else {
    h += '<div class="cd"><h3>' + es(t.s3) + '</h3><div class="sb">' + es(t.s3s) + '</div>' + dh(t.yH, D.yama) + '<div class="sb" style="margin:-2px 0 6px">' + es(t.yS) + '</div>' + chips(D.yama, t) +
      dh(t.kH, D.kusa) + chips(D.kusa, t) + dh(t.tH, D.taka) + '<div class="sb" style="margin:-2px 0 6px">' + es(t.tS) + '</div>' + chips(D.taka, t) + '<p class="nt">' + es(t.n3) + '</p></div>';
    h += '<div class="cd"><h3>' + es(t.s4) + '</h3><div class="sb">' + es(t.s4s) + '</div>' + dh(t.oK, D.odK) + tbl(D.odK, [t.cA, t.cAp, t.cK]) + dh(t.oB, D.odB) + tbl(D.odB, [t.cA, t.cKu, t.cY, t.cB]) + '</div>';
    }
    h += '<div class="cd pk"><h3>' + es(t.pkH) + '</h3><p>' + es(t.pk) + '</p><div class="bt"><button type="button" data-tr="pk">' + es(t.pkB) + '</button><button type="button" class="s" data-tr="tx">' + es(t.txB) + '</button></div></div>';
    h += '<p class="ft">' + es(t.foot) + '</p><div class="lk">' + [U.jr1, U.jr2, U.od, U.nv].map(function (u, i) { return ((tab === "jr") === (i < 2)) ? '<a href="' + es(u) + '" target="_blank" rel="noopener">' + es(t.lk[i]) + '</a>' : ''; }).join("") + '</div></div>';
    ov.innerHTML = h;
    ov.querySelector(".ab").onclick = close;
    [].forEach.call(ov.querySelectorAll("[data-tb]"), function (b) { b.onclick = function () { tab = b.getAttribute("data-tb"); render(); ov.scrollTop = 0; }; });
    ov.querySelector('[data-tr="pk"]').onclick = function () { fill(T().pkMsg); };
    ov.querySelector('[data-tr="tx"]').onclick = function () { close(); try { if (typeof txOpen2 === "function") txOpen2(); else if (typeof txOpen === "function") txOpen(); } catch (e) {} };
  }
  function open() {
    if (!document.getElementById("trn-css")) { var st = document.createElement("style"); st.id = "trn-css"; st.textContent = CSS; document.head.appendChild(st); }
    if (!ov) { ov = document.createElement("div"); ov.id = "trn-o"; document.body.appendChild(ov); document.documentElement.style.overflow = "hidden"; }
    tab = "jr"; render(); ov.scrollTop = 0;
  }
  var ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="3" width="12" height="13" rx="3"/><path d="M6 10h12M9.5 13.2h.01M14.5 13.2h.01M9 16l-2 4M15 16l2 4M8 19h8"/></svg>';
  function band() {
    try {
      var qk = document.getElementById("qk"); if (!qk) return;
      var src = null, bs = qk.querySelectorAll("button");
      for (var i = 0; i < bs.length; i++) { if (bs[i].getAttribute("data-x") === "tx" && !bs[i].classList.contains("trn-r")) { src = bs[i]; break; } }
      if (!src) return;
      var t = T(), r = qk.querySelector("button.trn-r");
      if (!r) {
        r = src.cloneNode(true); r.classList.add("trn-r");
        ["data-q", "data-i", "id", "onclick"].forEach(function (a) { r.removeAttribute(a); }); r.setAttribute("data-x", "trn");
        [].forEach.call(r.querySelectorAll("[data-q],[data-i],[data-x],[id]"), function (n) { n.removeAttribute("data-q"); n.removeAttribute("data-i"); n.removeAttribute("data-x"); n.removeAttribute("id"); });
        var sv = r.querySelector("svg"); if (sv) { var w = document.createElement("span"); w.innerHTML = ICON; var ns = w.firstChild; ["width", "height", "class", "style"].forEach(function (a) { if (sv.getAttribute(a)) ns.setAttribute(a, sv.getAttribute(a)); }); sv.parentNode.replaceChild(ns, sv); }
        r.addEventListener("click", function (e) { e.preventDefault(); e.stopPropagation(); open(); }, true);
      }
      if (r.parentNode !== src.parentNode || src.nextSibling !== r) src.parentNode.insertBefore(r, src.nextSibling);
      var ql = r.querySelector(".ql"), gd = r.querySelector(".g3-d");
      if (ql) { if (ql.textContent !== t.b) ql.textContent = t.b; } else if (r.textContent !== t.b) r.textContent = t.b;
      if (gd && gd.textContent !== t.bS) gd.textContent = t.bS;
    } catch (e) {}
  }
  var lastLg = null, lastMin = -1;
  setInterval(function () {
    band();
    var l = lg(), m = nowM();
    if (ov && ((lastLg && l !== lastLg) || (lastMin >= 0 && m !== lastMin))) { var sc = ov.scrollTop; render(); ov.scrollTop = sc; }
    lastLg = l; lastMin = m;
  }, 500);
  band();
})();</script><script>(function FAQ_CLIENT_() {
  var COLD = 3;
  var FQ = {
    ja: {
      b: "よくある質問", bS: "チェックアウト・Wi-Fi・体験など", back: "戻る",
      lead: "ご滞在中によくいただく質問をまとめました。見つからないときは、メッセージでお気軽にお尋ねください。",
      ask: "メッセージで質問する",
      cats: [
        ["滞在・お部屋", [
          ["チェックアウトの時間は？", "11:00までです。お支払いがある方は、ご出発の前にフロント（山水家と同じ建物）へお越しください。"],
          ["Wi-Fiは使えますか？", "全館で無料のWi-Fiをお使いいただけます。つなぎ方が分からないときは、メッセージでお知らせください。"],
          ["お風呂は温泉ですか？", "温泉ではありません。お風呂は、阿蘇の水を沸かしたお湯です。各棟に専用のお風呂があります。"],
          ["お部屋の鍵はどうなっていますか？", "パスコード式で、鍵の受け渡しはありません。番号が分からなくなったときは、メッセージでお知らせください。"],
          ["子ども用の布団やベッドガードはありますか？", "ご用意できます。メッセージでお知らせください。"],
          ["滞在を延ばせますか？", "空き状況によってはお受けできます。メッセージでご相談ください。"]
        ]],
        ["お食事", [
          ["食べ物や飲み物を持ち込めますか？", "お持ち込みいただけます。"],
          ["近くのお店を予約してもらえますか？", "代わりにご予約できます。お店は「周辺のお店」でご覧いただけます。", "rs"],
          ["アレルギーや食べられない物があります", "できる限り対応します。早めにメッセージでお知らせください。ベジタリアンにも対応できますが、魚のだしを使うため、完全なビーガン対応は難しい場合があります。"]
        ]],
        ["体験", [
          ["当日でも予約できますか？", "空き状況によってはお受けできます。", "ex"],
          ["雨の日でもできますか？", "すべての体験は、雨の日でもご参加いただけます。"],
          ["どんな服装で行けばいいですか？", "武道体験と滝行は道着をご用意しますので、着替えやすい服でお越しください。茶道などの文化体験は、座りやすい服をおすすめします。"],
          ["正座が苦手です", "茶道では座椅子をご用意できます。お気軽にお申し付けください。"],
          ["写真を撮ってもらえますか？", "体験のあとに、スタッフがお客様の携帯電話で集合写真などをお撮りできます。"]
        ]],
        ["交通", [
          ["駅まで送ってもらえますか？", "前もってお知らせいただければ、JR市ノ川駅・JR阿蘇駅まで無料で送迎します。", "trn"],
          ["タクシーを呼べますか？", "手配できます。行き先と時間をお知らせください。", "tx"],
          ["駐車場はありますか？", "無料の駐車場があります。"]
        ]],
        ["お支払い", [
          ["支払い方法は？", "現金・銀行振込・クレジットカード・電子マネーをお使いいただけます。"],
          ["領収書はもらえますか？", "発行できます。メッセージかフロントでお申し付けください。"]
        ]],
        ["困ったとき", [
          ["体調が悪い・けがをした", "急ぐときは119番に電話してください。近くの病院と連絡先は「緊急時のご案内」にあります。スタッフにもメッセージでお知らせください。", "em"]
        ]]
      ],
      go: { rs: "周辺のお店を見る", ex: "体験の予約を見る", trn: "公共交通機関を見る", tx: "タクシーの予約へ", em: "緊急時のご案内を見る" },
      cold0: "明日の朝は氷点下の予報です。道路が凍ることがあります。お車の方はゆっくり走り、橋の上や日かげに気をつけてください。",
      cold1: "朝晩は冷え込みます。道路が凍ることがありますので、お車の方は気をつけてください。暖かい服装でお出かけください。",
      road: "道路情報を見る"
    },
    en: {
      b: "FAQ", bS: "Check-out, Wi-Fi, experiences and more", back: "Back",
      lead: "Answers to questions guests often ask during their stay. If you cannot find what you need, please send us a message.",
      ask: "Ask us in a message",
      cats: [
        ["Your stay", [
          ["What time is check-out?", "Check-out is by 11:00. If you have a payment to make, please come to the front desk (in the same building as Sansuiya) before you leave."],
          ["Is there Wi-Fi?", "Free Wi-Fi is available throughout the property. If you cannot connect, please send us a message."],
          ["Is the bath a hot spring?", "No. The bath uses heated Aso water, not hot-spring water. Each building has its own bath."],
          ["How do the room locks work?", "The doors use a passcode, so there are no keys to hand over. If you forget the code, please send us a message."],
          ["Do you have futons or bed guards for children?", "Yes. Please let us know by message."],
          ["Can I extend my stay?", "It depends on availability. Please ask us by message."]
        ]],
        ["Meals", [
          ["Can I bring my own food and drinks?", "Yes, you may."],
          ["Can you book a restaurant for me?", "Yes, we can book for you. See \"Nearby shops\" for places to eat.", "rs"],
          ["I have allergies or dietary needs", "We will do our best. Please tell us by message as early as possible. Vegetarian meals are available, but because we use fish stock, a fully vegan meal may be difficult."]
        ]],
        ["Experiences", [
          ["Can I book on the same day?", "Yes, if there is availability.", "ex"],
          ["Can I join on a rainy day?", "Yes. All experiences go ahead in the rain."],
          ["What should I wear?", "For martial arts and waterfall meditation we provide a training uniform, so wear clothes that are easy to change out of. For cultural experiences such as the tea ceremony, clothes that are comfortable to sit in are best."],
          ["I find it hard to kneel (seiza)", "For the tea ceremony we can provide a low chair. Just let us know."],
          ["Can someone take our photo?", "After the experience, our staff can take a group photo with your phone."]
        ]],
        ["Getting around", [
          ["Can you drive me to the station?", "Let us know in advance and we will drive you to or from JR Ichinokawa or JR Aso Station free of charge.", "trn"],
          ["Can you call a taxi?", "Yes. Tell us where and when you would like to go.", "tx"],
          ["Is there parking?", "Yes, free parking is available."]
        ]],
        ["Payment", [
          ["How can I pay?", "Cash, bank transfer, credit card and electronic payment are accepted."],
          ["Can I get a receipt?", "Yes. Ask us by message or at the front desk."]
        ]],
        ["If something happens", [
          ["I feel unwell or I am injured", "In an emergency, call 119. Nearby hospitals and phone numbers are in \"Emergency information\". Please also message our staff.", "em"]
        ]]
      ],
      go: { rs: "See nearby shops", ex: "See experiences", trn: "See public transport", tx: "Book a taxi", em: "See emergency information" },
      cold0: "Below-freezing temperatures are forecast for tomorrow morning. Roads may be icy. If you are driving, go slowly and take care on bridges and shaded roads.",
      cold1: "It will be cold in the morning and evening. Roads may be icy, so please take care if you are driving, and dress warmly.",
      road: "Road information"
    }
  };
  var CL = {
    zh: { cold0: "明天早上预报气温低于零度，路面可能结冰。开车时请慢行，并注意桥面和背阴处。", cold1: "早晚气温较低，路面可能结冰，开车请小心，并请注意保暖。", road: "道路信息" },
    "zh-TW": { cold0: "明天早上預報氣溫低於零度，路面可能結冰。開車時請慢行，並注意橋面和背陰處。", cold1: "早晚氣溫較低，路面可能結冰，開車請小心，並請注意保暖。", road: "道路資訊" },
    ko: { cold0: "내일 아침은 영하로 예보되어 있습니다. 도로가 얼 수 있으니 운전 시 천천히 달리고 다리 위와 그늘진 곳을 조심하세요.", cold1: "아침저녁으로 쌀쌀합니다. 도로가 얼 수 있으니 운전에 주의하시고 따뜻하게 입으세요.", road: "도로 정보" },
    th: { cold0: "พรุ่งนี้เช้าอุณหภูมิจะต่ำกว่าศูนย์องศา ถนนอาจเป็นน้ำแข็ง หากขับรถโปรดขับช้าๆ และระวังบนสะพานและที่ร่ม", cold1: "ช่วงเช้าและเย็นอากาศหนาว ถนนอาจเป็นน้ำแข็ง โปรดระวังเมื่อขับรถและแต่งกายให้อบอุ่น", road: "ข้อมูลถนน" }
  };
  var ROAD = "https://www.jartic.or.jp/";
  function lg() { var l = "en"; try { l = LG; } catch (e) {} return String(l || "en"); }
  function F() { var l = lg(); return FQ[l] || FQ[l.slice(0, 2)] || FQ.en; }
  function C() { var l = lg(); return l === "ja" ? FQ.ja : (CL[l] || CL[l.slice(0, 2)] || FQ.en); }
  function es(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  var CSS = "#faq-o{position:fixed;inset:0;z-index:9000;background:#f6f3ec;overflow-y:auto;-webkit-overflow-scrolling:touch;font-family:inherit;color:#1c2333}" +
    "#faq-o .ah{position:sticky;top:0;z-index:5;background:#151b2b;color:#fff;padding:12px max(16px,calc(50% - 306px));display:flex;align-items:center;gap:12px}" +
    "#faq-o .ab{flex:none;border:1px solid #b8933f;border-radius:20px;padding:5px 12px;font-size:13px;color:#e8d7a8;background:none;font-family:inherit}" +
    "#faq-o .ah small{display:block;font-size:9px;letter-spacing:.3em;color:#c9a45a}#faq-o .ah b{font-size:19px;letter-spacing:.12em;font-weight:500}" +
    "#faq-o .ai{max-width:640px;margin:0 auto;padding:14px 14px 40px}#faq-o .ld{font-size:14px;line-height:1.75;margin:4px 2px 12px}" +
    "#faq-o .ch{display:flex;gap:6px;overflow-x:auto;padding:2px 0 10px;-webkit-overflow-scrolling:touch}#faq-o .ch button{flex:none;border:1px solid #d9c79b;border-radius:18px;padding:6px 12px;font-size:13px;font-family:inherit;background:#fff;color:#5a5140}#faq-o .ch button.on{background:#151b2b;color:#f1dfae;border-color:#151b2b}" +
    "#faq-o .ct{font-size:12px;letter-spacing:.2em;color:#8a7440;margin:16px 2px 6px}" +
    "#faq-o .qa{background:#fff;border:1px solid #e6dcc4;border-radius:12px;margin:0 0 8px;overflow:hidden}" +
    "#faq-o .qa>button{display:flex;width:100%;align-items:center;gap:10px;text-align:left;border:0;background:none;padding:13px 14px;font-size:15px;font-family:inherit;color:#151b2b;font-weight:600;line-height:1.5}" +
    "#faq-o .qa>button:before{content:'Q';flex:none;width:22px;height:22px;border-radius:50%;background:#151b2b;color:#f1dfae;font-size:12px;display:flex;align-items:center;justify-content:center}" +
    "#faq-o .qa>button:after{content:'＋';margin-left:auto;color:#b8933f;font-weight:400}#faq-o .qa.op>button:after{content:'－'}" +
    "#faq-o .an{display:none;padding:0 14px 14px 46px;font-size:14px;line-height:1.75;color:#333}#faq-o .qa.op .an{display:block}" +
    "#faq-o .an a{display:inline-block;margin-top:8px;padding:6px 12px;border:1px solid #c9a45a;border-radius:16px;color:#151b2b;text-decoration:none;font-size:13px}" +
    "#faq-o .mk{display:block;width:100%;margin:18px 0 0;border:1px solid #c9a45a;border-radius:24px;padding:12px;font-size:15px;font-family:inherit;background:#151b2b;color:#f1dfae;font-weight:600}" +
    ".faq-cold{display:flex;gap:10px;align-items:flex-start;margin:10px 0 0;padding:10px 12px;border-radius:12px;background:#eef3f8;border:1px solid #c8d6e5;color:#1f3550;font-size:13px;line-height:1.6;position:relative;z-index:3}" +
    ".faq-cold svg{flex:none;width:20px;height:20px;margin-top:1px}.faq-cold a{color:#1f3550;font-weight:600;white-space:nowrap}" +
    "html.dark .faq-cold,body.dark .faq-cold,body.night .faq-cold{background:#1d2633;border-color:#3a4a60;color:#dfe8f3}html.dark .faq-cold a,body.dark .faq-cold a,body.night .faq-cold a{color:#dfe8f3}";
  function css() { if (!document.getElementById("faq-css")) { var st = document.createElement("style"); st.id = "faq-css"; st.textContent = CSS; document.head.appendChild(st); } }
  var ov = null, cat = 0;
  function close() { if (ov) { ov.remove(); ov = null; document.documentElement.style.overflow = ""; } }
  function goKey(k) {
    close();
    setTimeout(function () {
      try {
        if (k === "em") { var e = document.querySelector(".em-card #emb") || document.getElementById("emb"); if (e) e.click(); return; }
        var qk = document.getElementById("qk"); if (!qk) return;
        var bs = qk.querySelectorAll("button");
        for (var i = 0; i < bs.length; i++) { var b = bs[i], x = b.getAttribute("data-q") || b.getAttribute("data-i") || b.getAttribute("data-x"); if (x === k) { b.click(); return; } }
      } catch (e) {}
    }, 60);
  }
  function ask() {
    close();
    var a = document.getElementById("tx"); if (a) { a.scrollIntoView({ behavior: "smooth", block: "center" }); try { a.focus(); } catch (e) {} }
  }
  function render() {
    if (!ov) return;
    var t = F();
    var h = '<div class="ah"><button type="button" class="ab">‹ ' + es(t.back) + '</button><div><small>MEIHODO</small><b>' + es(t.b) + '</b></div></div><div class="ai">';
    h += '<p class="ld">' + es(t.lead) + '</p><div class="ch">';
    t.cats.forEach(function (c, i) { h += '<button type="button" data-c="' + i + '" class="' + (i === cat ? "on" : "") + '">' + es(c[0]) + '</button>'; });
    h += '</div>';
    var c = t.cats[cat] || t.cats[0];
    h += '<div class="ct">' + es(c[0]) + '</div>';
    c[1].forEach(function (q) {
      h += '<div class="qa"><button type="button">' + es(q[0]) + '</button><div class="an">' + es(q[1]) + (q[2] ? '<br><a href="#" data-g="' + q[2] + '">' + es(t.go[q[2]]) + ' ›</a>' : '') + '</div></div>';
    });
    h += '<button type="button" class="mk">' + es(t.ask) + '</button></div>';
    ov.innerHTML = h;
    ov.querySelector(".ab").onclick = close;
    ov.querySelector(".mk").onclick = ask;
    [].forEach.call(ov.querySelectorAll("[data-c]"), function (b) { b.onclick = function () { cat = Number(b.getAttribute("data-c")); render(); ov.scrollTop = 0; }; });
    [].forEach.call(ov.querySelectorAll(".qa>button"), function (b) { b.onclick = function () { b.parentNode.classList.toggle("op"); }; });
    [].forEach.call(ov.querySelectorAll("[data-g]"), function (a) { a.onclick = function (e) { e.preventDefault(); goKey(a.getAttribute("data-g")); }; });
  }
  function open() {
    css();
    if (!ov) { ov = document.createElement("div"); ov.id = "faq-o"; document.body.appendChild(ov); document.documentElement.style.overflow = "hidden"; }
    cat = 0; render(); ov.scrollTop = 0;
  }
  var ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M9.6 9.3a2.5 2.5 0 1 1 3.4 2.3c-.6.3-1 .8-1 1.5v.6M12 16.6h.01"/></svg>';
  function band() {
    try {
      var qk = document.getElementById("qk"); if (!qk) return;
      var src = null, bs = qk.querySelectorAll("button");
      for (var i = 0; i < bs.length; i++) { var x = bs[i].getAttribute("data-q") || bs[i].getAttribute("data-i") || bs[i].getAttribute("data-x"); if (x === "ss" && !bs[i].classList.contains("faq-r")) { src = bs[i]; break; } }
      if (!src) return;
      var t = F(), r = qk.querySelector("button.faq-r");
      if (!r) {
        r = src.cloneNode(true); r.classList.add("faq-r");
        ["data-q", "data-i", "id", "onclick"].forEach(function (a) { r.removeAttribute(a); }); r.setAttribute("data-x", "faq");
        [].forEach.call(r.querySelectorAll("[data-q],[data-i],[data-x],[id]"), function (n) { n.removeAttribute("data-q"); n.removeAttribute("data-i"); n.removeAttribute("data-x"); n.removeAttribute("id"); });
        var sv = r.querySelector("svg"); if (sv) { var w = document.createElement("span"); w.innerHTML = ICON; var ns = w.firstChild; ["width", "height", "class", "style"].forEach(function (a) { if (sv.getAttribute(a)) ns.setAttribute(a, sv.getAttribute(a)); }); sv.parentNode.replaceChild(ns, sv); }
        r.addEventListener("click", function (e) { e.preventDefault(); e.stopPropagation(); open(); }, true);
      }
      if (r.parentNode !== src.parentNode || src.nextSibling !== r) src.parentNode.insertBefore(r, src.nextSibling);
      var ql = r.querySelector(".ql"), gd = r.querySelector(".g3-d");
      if (ql) { if (ql.textContent !== t.b) ql.textContent = t.b; } else if (r.textContent !== t.b) r.textContent = t.b;
      if (gd && gd.textContent !== t.bS) gd.textContent = t.bS;
    } catch (e) {}
  }
  var SNOW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><path d="M12 3v18M4.2 7.5l15.6 9M4.2 16.5l15.6-9M9.5 4.5 12 6l2.5-1.5M9.5 19.5 12 18l2.5 1.5"/></svg>';
  function cold() {
    try {
      var wx = document.querySelector(".gx-wx"), el = document.querySelector(".faq-cold");
      if (!wx) { if (el) el.remove(); return; }
      var lows = [], re = /(-?\d+)°\s*\/\s*(-?\d+)°/g, m, tx = wx.textContent;
      while ((m = re.exec(tx))) lows.push(Number(m[2]));
      var lo = lows.length ? Math.min.apply(null, lows) : 99;
      if (lo > COLD) { if (el) el.remove(); return; }
      css();
      var c = C(), msg = lo <= 0 ? c.cold0 : c.cold1, key = lg() + "|" + lo;
      if (!el) { el = document.createElement("div"); el.className = "faq-cold"; }
      if (el.getAttribute("data-k") !== key) { el.setAttribute("data-k", key); el.innerHTML = SNOW + '<div>' + es(msg) + ' <a href="' + ROAD + '" target="_blank" rel="noopener">' + es(c.road) + ' ›</a></div>'; }
      if (wx.nextSibling !== el) wx.parentNode.insertBefore(el, wx.nextSibling);
    } catch (e) {}
  }
  var lastLg = null;
  /* 2026-12-07 施設長: よくある質問は不要(メッセージで聞けるため)。メニューは出さず、寒い日の注意だけ動かす */
  setInterval(function () { cold(); }, 500);
  cold();
})();</script><script>(function REV_CLIENT_() {
  var URL = 'https://g.page/r/CQ5VBp1l0MmyEAE/review';
  var T = {
    ja: ['ご感想をお聞かせください', 'このたびは鳴鳳堂でお過ごしいただき、心より感謝申し上げます。お手すきの際に、ふと思い出していただけましたら、Googleマップにご感想をお寄せいただけますと幸いです。いただいたお言葉は、スタッフ一同大切に拝見し、これからのおもてなしに生かしてまいります。', 'Googleで口コミを書く'],
    en: ['Share your experience', 'Thank you sincerely for spending your time with us at Meihodo. Whenever you have a quiet moment and happen to think of us, we would be delighted if you could share a few words on Google Maps. Every member of our staff reads each review with care, and your words will help us welcome future guests.', 'Write a review on Google'],
    zh: ['分享您的感受', '衷心感谢您此次入住鸣凤堂。若您在闲暇之时偶然想起我们，欢迎在Google地图上留下感想，我们将不胜感激。全体员工都会认真拜读每一条留言，并用于今后的接待之中。', '在Google上写评价'],
    'zh-TW': ['分享您的感受', '衷心感謝您此次入住鳴鳳堂。若您在閒暇之時偶然想起我們，歡迎在Google地圖上留下感想，我們將不勝感激。全體員工都會認真拜讀每一則留言，並用於今後的接待之中。', '在Google上寫評價'],
    ko: ['소감을 들려주세요', '이번에 메이호도에서 머물러 주셔서 진심으로 감사드립니다. 여유가 있으실 때 문득 저희를 떠올려 주신다면, Google 지도에 소감을 남겨 주시면 감사하겠습니다. 남겨 주신 말씀은 직원 모두가 소중히 읽고, 앞으로의 환대에 반영하겠습니다.', 'Google에 리뷰 쓰기'],
    th: ['แบ่งปันความประทับใจของคุณ', 'ขอขอบพระคุณอย่างสุดซึ้งที่มาพักกับเมโฮโด หากท่านมีเวลาว่างและนึกถึงเราขึ้นมา เราจะซาบซึ้งใจอย่างยิ่งหากท่านกรุณาเขียนความประทับใจไว้บน Google Maps พนักงานทุกคนจะอ่านทุกความคิดเห็นด้วยความใส่ใจ และนำไปใช้ในการต้อนรับแขกต่อไป', 'เขียนรีวิวบน Google']
  };
  function lg() { var l = 'en'; try { l = LG; } catch (e) {} return String(l || 'en'); }
  function W() { var l = lg(); return T[l] || T[l.slice(0, 2)] || T.en; }
  function es(x) { return String(x).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function css() { if (document.getElementById('rv-css')) return; var st = document.createElement('style'); st.id = 'rv-css'; st.textContent = '#gco .gco-rv{display:none!important}.rv-g{margin:22px auto 10px;max-width:340px;text-align:center}.rv-g .rv-t{font-size:14px;letter-spacing:.12em;margin:0 0 6px;font-weight:600}.rv-g .rv-l{font-size:12.5px;line-height:1.85;margin:0 0 12px;opacity:.85}.rv-a{display:inline-flex;align-items:center;justify-content:center;gap:8px;padding:11px 22px;border:1px solid #b08d57;border-radius:999px;color:inherit!important;text-decoration:none!important;font-size:13.5px;letter-spacing:.08em;background:transparent}.rv-a b{color:#d4af37;font-size:15px;line-height:1}.rv-f{text-align:center;margin:14px auto 0}'; document.head.appendChild(st); }
  function run() {
    try {
      css(); var w = W();
      var g = document.getElementById('gco');
      if (g && g.style.display !== 'none' && !g.querySelector('.gco-done')) {
        var o = g.querySelector('.rv-g');
        if (!o || o.getAttribute('data-l') !== lg()) { if (o) o.remove(); var d = document.createElement('div'); d.className = 'rv-g'; d.setAttribute('data-l', lg()); d.innerHTML = '<p class="rv-t">' + es(w[0]) + '</p><p class="rv-l">' + es(w[1]) + '</p><a class="rv-a" href="' + URL + '" target="_blank" rel="noopener"><b>★</b>' + es(w[2]) + '</a>'; g.appendChild(d); }
      }
      var sn = document.querySelector('.mh-sns');
      if (sn) { var f = sn.parentElement.querySelector('.rv-f'); if (!f || f.getAttribute('data-l') !== lg()) { if (f) f.remove(); var e = document.createElement('div'); e.className = 'rv-f'; e.setAttribute('data-l', lg()); e.innerHTML = '<a class="rv-a" href="' + URL + '" target="_blank" rel="noopener"><b>★</b>' + es(w[2]) + '</a>'; sn.parentElement.insertBefore(e, sn.nextSibling); } }
    } catch (e) {}
  }
  setInterval(run, 700); run();
})();</script><script>(function VILLA_CLIENT_() {
  var POS = { F: [82.1, 33.7], E: [79.2, 53.3], D: [82.9, 60.3], C: [87.1, 66.0] };
  var T = {
    ja: ['鳴鳳堂（館内図）', '鳴鳳堂（ビラ）', 'ビラ C〜F へ', '館内図へ', 'お泊まりのビラ', 'ビラ C〜F のご案内', 'ビラC〜Fは、館内図のエリアの東側にあります。お車は、フロント（山水家）から芝生の南の道を東へ進み、森の中の道を抜けて、ビラの東側の道からビラの広場へお入りください。', '＋・−のボタンで拡大・縮小できます。'],
    en: ['Meihodo (Main Estate)', 'Meihodo (Villas)', 'To Villas C–F', 'Main map', 'Your villa', 'Villas C–F', 'Villas C–F are east of the main estate. By car, from the front desk (Sansuiya) follow the road south of the lawn heading east, continue through the forest road, and enter the villa courtyard from the road on its east side.', 'Use + and − to zoom.'],
    zh: ['鸣凤堂（馆内地图）', '鸣凤堂（别墅）', '前往别墅 C〜F', '返回馆内地图', '您入住的别墅', '别墅 C〜F 指南', '别墅C〜F位于馆内地图区域的东侧。驾车时，请从前台（山水家）沿草坪南侧的道路向东行驶，穿过林间道路，再从别墅东侧的道路进入别墅广场。', '可用＋・−按钮放大或缩小。'],
    'zh-TW': ['鳴鳳堂（館內地圖）', '鳴鳳堂（別墅）', '前往別墅 C〜F', '返回館內地圖', '您入住的別墅', '別墅 C〜F 指南', '別墅C〜F位於館內地圖區域的東側。開車時，請從櫃檯（山水家）沿草坪南側的道路向東行駛，穿過林間道路，再從別墅東側的道路進入別墅廣場。', '可用＋・−按鈕放大或縮小。'],
    ko: ['메이호도 (시설 안내도)', '메이호도 (빌라)', '빌라 C〜F 로', '시설 안내도로', '숙박하시는 빌라', '빌라 C〜F 안내', '빌라 C〜F는 시설 안내도 구역의 동쪽에 있습니다. 차량으로는 프런트(산스이야)에서 잔디밭 남쪽 길을 따라 동쪽으로 가신 뒤, 숲길을 지나 빌라 동쪽 길에서 빌라 광장으로 들어오십시오.', '＋・− 버튼으로 확대・축소할 수 있습니다.'],
    th: ['เมโฮโด (แผนที่หลัก)', 'เมโฮโด (วิลล่า)', 'ไปวิลล่า C–F', 'กลับแผนที่หลัก', 'วิลล่าของคุณ', 'คำแนะนำวิลล่า C–F', 'วิลล่า C–F อยู่ทางทิศตะวันออกของพื้นที่หลัก หากมาโดยรถยนต์ จากฟรอนต์ (ซันซุยยะ) ให้ไปตามถนนทางใต้ของสนามหญ้าไปทางตะวันออก ผ่านถนนในป่า แล้วเข้าสู่ลานวิลล่าจากถนนด้านตะวันออก', 'ใช้ปุ่ม + และ − เพื่อซูม']
  };
  var CSS = '#em .vl-bar{display:flex;gap:6px;margin:0 0 10px;background:#1f2a44;border-radius:12px;padding:5px}#em .vl-bar button{flex:1;border:0!important;border-radius:9px!important;padding:10px 6px!important;font-weight:700!important;font-size:13.5px!important;line-height:1.3!important;letter-spacing:.06em;background:transparent!important;color:#d9cfb5!important;box-shadow:none!important;cursor:pointer}#em .vl-bar button.on{background:linear-gradient(180deg,#d4b46a,#b08d57)!important;color:#1f2a44!important}'
    + '#mpv .vl-go{position:absolute;right:10px;bottom:12px;z-index:30;border:2px solid #fff;border-radius:999px;background:#1f2a44;color:#f3dc8c;font:700 13px/1 inherit;letter-spacing:.06em;padding:10px 14px;box-shadow:0 3px 10px rgba(0,0,0,.3);cursor:pointer}'
    + '#em.vl-on .mp-host,#em.vl-on .mp-det,#em.vl-on .em-s.mp-sel{display:none!important}#em .vl-pn{display:none}#em.vl-on .vl-pn{display:block}'
    + '#em .vl-box{position:relative;border:1px solid #e8e4d9;border-radius:14px;overflow:hidden;background:#f1ede2}#em .vl-sc{overflow:auto;-webkit-overflow-scrolling:touch;max-height:70vh}#em .vl-in{position:relative;width:100%}#em .vl-in img{display:block;width:100%;height:auto}'
    + '#em .vl-own{position:absolute;width:5.5%;aspect-ratio:1;border-radius:50%;border:4px solid #c0392b;box-shadow:0 0 0 3px #fff;transform:translate(-50%,-50%);pointer-events:none;animation:vlp 1.6s ease-in-out infinite}@keyframes vlp{50%{transform:translate(-50%,-50%) scale(1.15)}}'
    + '#em .vl-bk{position:absolute;left:10px;top:10px;z-index:5;border:2px solid #fff;border-radius:999px;background:#1f2a44;color:#f3dc8c;font:700 13px/1 inherit;padding:10px 14px;box-shadow:0 3px 10px rgba(0,0,0,.3);cursor:pointer}'
    + '#em .vl-zm{position:absolute;right:10px;top:10px;z-index:5;display:flex;flex-direction:column;gap:6px}#em .vl-zm button{width:38px;height:38px;border-radius:50%;border:1px solid #c9a85a;background:#fffdf8;color:#1f2a44;font:700 20px/1 inherit;cursor:pointer}'
    + '#em .vl-tx{background:#fffdf8;border:1px solid #e8e4d9;border-radius:14px;padding:14px 16px;margin:10px 0 14px;color:#4a4436;font-size:14px;line-height:1.75}#em .vl-tx b{display:block;color:#1b2238;font-size:16px;margin-bottom:4px;letter-spacing:.06em}#em .vl-tx .vl-me{color:#c0392b;font-weight:700;margin-top:6px}#em .vl-tx small{display:block;color:#8a7d60;margin-top:6px}';
  var mode = null, last = null, isTest = false;
  function lg() { var l = (typeof LG !== 'undefined') ? LG : 'en'; return T[l] ? l : 'en'; }
  function own() {
    try {
      var s = '';
      [].forEach.call(document.querySelectorAll('h1,.hd,#bn'), function (e) { s += ' ' + e.textContent; });
      var m = s.match(/(?:Villa|ビラ)\s*([CDEF])(?![A-Za-z])/);
      return m ? m[1] : null;
    } catch (e) { return null; }
  }
  function setMode(em, v) {
    mode = v;
    em.classList.toggle('vl-on', v === 'v');
    [].forEach.call(em.querySelectorAll('.vl-bar button'), function (b) { b.classList.toggle('on', b.getAttribute('data-v') === v); });
    if (v === 'v') { setTimeout(function () { zoom(em, 0); }, 30); }
  }
  function zoom(em, d) {
    var sc = em.querySelector('.vl-sc'), inn = em.querySelector('.vl-in'); if (!sc || !inn) return;
    var z = Number(inn.getAttribute('data-z') || 0);
    if (!z) z = sc.clientWidth < 600 ? 2 : 1;
    else z = Math.max(1, Math.min(4, z + d));
    inn.setAttribute('data-z', z); inn.style.width = (z * 100) + '%';
    var o = POS[own() || 'D'] || POS.D;
    sc.scrollLeft = Math.max(0, inn.clientWidth * o[0] / 100 - sc.clientWidth / 2);
    sc.scrollTop = Math.max(0, inn.clientHeight * o[1] / 100 - sc.clientHeight / 2);
  }
  function run() {
    try {
      /* 全ての棟のお客様に出す。ビラのお客様は最初からビラの地図、ほかの棟は館内図から (2026-12-07 施設長) */
      var em = document.getElementById('em');
      var host = em && em.classList.contains('on') && em.classList.contains('mp-pg') ? em.querySelector('.mp-host') : null;
      if (!host) { mode = null; if (em) em.classList.remove('vl-on'); return; }
      if (!document.getElementById('vl-css')) { var st = document.createElement('style'); st.id = 'vl-css'; st.textContent = CSS; document.head.appendChild(st); }
      var L = T[lg()], o = own();
      var bar = em.querySelector('.vl-bar');
      if (!bar || last !== lg()) {
        [].forEach.call(em.querySelectorAll('.vl-bar,.vl-pn'), function (x) { x.parentNode.removeChild(x); });
        var g = document.querySelector('#mpv .vl-go'); if (g) g.parentNode.removeChild(g);
        last = lg();
        bar = document.createElement('div'); bar.className = 'vl-bar';
        bar.innerHTML = '<button type="button" data-v="m"></button><button type="button" data-v="v"></button>';
        bar.children[0].textContent = L[0]; bar.children[1].textContent = L[1];
        bar.onclick = function (e) { var b = e.target.closest('button'); if (b) setMode(em, b.getAttribute('data-v')); };
        host.parentNode.insertBefore(bar, host);
        var pn = document.createElement('div'); pn.className = 'vl-pn';
        pn.innerHTML = '<div class="vl-box"><div class="vl-sc"><div class="vl-in"><img alt=""></div></div><button type="button" class="vl-bk"></button><div class="vl-zm"><button type="button" data-z="1">+</button><button type="button" data-z="-1">−</button></div></div><div class="vl-tx"><b></b><span></span><div class="vl-me"></div><small></small></div>';
        pn.querySelector('img').src = 'https://www.meihodo.com/images/guest/villa-' + lg() + '.webp?v=7';
        pn.querySelector('.vl-bk').textContent = '‹ ' + L[3];
        pn.querySelector('.vl-bk').onclick = function () { setMode(em, 'm'); };
        [].forEach.call(pn.querySelectorAll('.vl-zm button'), function (b) { b.onclick = function () { zoom(em, Number(b.getAttribute('data-z'))); }; });
        pn.querySelector('.vl-tx b').textContent = L[5];
        pn.querySelector('.vl-tx span').textContent = L[6];
        pn.querySelector('.vl-tx small').textContent = L[7];
        var me = pn.querySelector('.vl-me');
        if (o) { me.textContent = L[4] + '：' + (lg() === 'ja' ? 'ビラ' : 'Villa ') + o; var r = document.createElement('i'); r.className = 'vl-own'; r.style.left = POS[o][0] + '%'; r.style.top = POS[o][1] + '%'; pn.querySelector('.vl-in').appendChild(r); }
        else me.style.display = 'none';
        host.parentNode.insertBefore(pn, host.nextSibling);
        if (mode === null) mode = o ? 'v' : 'm';
        setMode(em, mode);
      }
      var mpv = host.querySelector('#mpv');
      if (mpv && !mpv.querySelector('.vl-go')) {
        var b = document.createElement('button'); b.type = 'button'; b.className = 'vl-go'; b.textContent = L[2] + ' ›';
        b.onclick = function (e) { e.stopPropagation(); setMode(em, 'v'); };
        mpv.appendChild(b);
      }
    } catch (e) {}
  }
  setInterval(run, 600); run();
})();</script><script>(function WXPOS_CLIENT_() {
  var css = '@media(max-width:440px){html body .wrap div.gx-wx.gx-wx{flex-wrap:nowrap!important;white-space:nowrap;gap:6px!important}html body .wrap div.gx-wx.gx-wx .t{font-size:10px!important;letter-spacing:.08em!important}html body .wrap div.gx-wx.gx-wx .m{font-size:12.5px!important;letter-spacing:0!important}html body .wrap div.gx-wx.gx-wx *{white-space:nowrap!important}html body .wrap div.gx-wx.gx-wx>div:nth-child(2){gap:6px!important}}';
  function run() {
    try {
      if (!document.getElementById('wxpos-css')) { var st = document.createElement('style'); st.id = 'wxpos-css'; st.textContent = css; document.head.appendChild(st); }
      var wx = document.querySelector('.wrap .gx-wx'); if (!wx) return;
      var wrap = wx.parentNode; if (!wrap || !wrap.classList || !wrap.classList.contains('wrap')) return;
      if (wrap.firstElementChild !== wx) wrap.insertBefore(wx, wrap.firstElementChild);
    } catch (e) {}
  }
  setInterval(run, 700); run();
})();</script><style>html body .wrap #intro::before{content:'MESSAGE';display:block;font-size:10px;letter-spacing:.42em;text-indent:.42em;color:#b8933f;margin:0 auto 16px;padding-bottom:13px;background:linear-gradient(#c9a45a,#c9a45a) center bottom/36px 1px no-repeat;font-weight:400}html body .wrap #intro{font-weight:500!important;letter-spacing:.12em!important}html body .wrap #intro small{color:#6d6a61!important;letter-spacing:.04em!important}html body .wrap section.msg-card{background:#fff!important;border:1px solid rgba(201,164,92,.38)!important;border-radius:18px!important;box-shadow:0 10px 28px rgba(21,27,43,.10)!important;overflow:hidden!important}html body .wrap section.msg-card>.mc-hd{background:#151b2b!important;border:0!important;padding:13px 16px!important;display:flex!important;align-items:center!important;gap:10px!important}html body .wrap section.msg-card>.mc-hd::before{content:'';flex:none;width:18px;height:18px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23d8b46a' stroke-width='1.5' stroke-linejoin='round'%3E%3Cpath d='M4 5h16v11H9l-5 4z'/%3E%3C/svg%3E") center/contain no-repeat}html body .wrap section.msg-card>.mc-hd b{color:#fff!important;font-size:14px!important;font-weight:500!important;letter-spacing:.22em!important}html body .wrap section.msg-card>.mc-bd{background:#fff!important}html body .wrap section.msg-card>.mc-ft{background:#faf7ef!important;border-top:1px solid #efe6d0!important}html body .wrap section.msg-card #tx{border:1px solid #d9c79b!important;border-radius:24px!important;background:#fff!important}html body .wrap section.msg-card #send{background:#151b2b!important;color:#f1dfae!important;border:1px solid #c9a45a!important;border-radius:24px!important;letter-spacing:.2em!important}</style><style>.em-hd,.pl-hd,.tw-hd{justify-content:flex-start!important;gap:12px}.em-hd>button,.pl-hd>button,.tw-hd>button{order:-1;flex:0 0 auto}#em,#tourw,#act-o,#trn-o,#faq-o{overscroll-behavior:contain}html body #em.g3p .em-hd.inf,html body #em:has(.a2) .em-hd,html body #em:has(.mh-map) .em-hd{background:#f3efe6!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}html body #em.g3p .em-hd.inf b,html body #em:has(.a2) .em-hd b,html body #em:has(.mh-map) .em-hd b{color:#23201b!important}html body #em.g3p .em-hd.inf b::before{color:#9a7a2c!important}html body #em.g3p .em-hd.inf #em-x,html body #em:has(.a2) #em-x,html body #em:has(.mh-map) #em-x{color:#23201b!important;border:1px solid #9a8a66!important;background:#fff!important;font-weight:600}</style>
<script>(function(){
  function isTh(){var t=(document.body&&document.body.innerText)||"";var m=t.match(/[฀-๿]/g);return !!(m&&m.length>40);}
  function isKo(){var t=(document.body&&document.body.innerText)||"";var m=t.match(/[가-힣]/g);return !!(m&&m.length>40);}
  var J=[];
  function fix(){try{
    var i;
    var th=isTh(),ko=isKo();if(!th&&!ko){for(i=0;i<J.length;i++){J[i].style.textAlign="";J[i].__mhja=0;}J=[];return;}
    var M=th&&window.__THM;
    if(M){var w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT,null,false),n,k;
      while((n=w.nextNode())){k=(n.nodeValue||"").trim();if(k&&Object.prototype.hasOwnProperty.call(M,k))n.nodeValue=n.nodeValue.replace(k,M[k]);}}
    var es=document.querySelectorAll("p,div,li,span");
    for(i=0;i<es.length;i++){if(es[i].__mhja)continue;if(getComputedStyle(es[i]).textAlign==="justify"){es[i].style.textAlign="left";J.push(es[i]);}es[i].__mhja=1;}
  }catch(e){}}
  var tm;try{new MutationObserver(function(){clearTimeout(tm);tm=setTimeout(fix,150);}).observe(document.documentElement,{childList:true,subtree:true});}catch(e){}
  setTimeout(fix,300);
})();
</script>
</body>
</html>
