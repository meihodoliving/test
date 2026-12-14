# 業務管理・お客様ページの元データ（2026-12-15〜 正本）

業務管理（https://www.meihodo.com/staff/ops/）とお客様ページ（https://www.meihodo.com/guest）の画面は、このフォルダーの元データから作る。
画面を直すときはここを直して作り直し、出来上がったファイルをコミットする。Google（Apps Script）側の画面（Index.html・GUEST_HTML_）は今後の正本ではない。

```bash
python3 scripts/ops-site/ops/build.py     # → staff/ops/index.html
python3 scripts/ops-site/guest/build.py   # → guest/index.html と guest/s/index.html（同じ中身）
```

- `ops/Index.html`：業務管理の画面の本体。`ops/shim.html` は Google の google.script.run を本番の公開版（/exec）への呼び出しに置き換える部分。
- `guest/Guest.tpl`：お客様ページの本体（阿蘇のアクティビティなどの文章・場所もここ）。`guest/shim.html`・`guest/tail.html` は呼び出しの置き換えと読み込み画面。
- 記録・メッセージ・予約メールの取り込み・通知などのデータの処理は、Google（業務管理のプログラム）に残っている。呼び出し先を変えるときは shim.html の API を直す。
- 鍵（スタッフ用・お客様用）はここにも出来上がったファイルにも書かない。鍵は URL の `#k=` で受け取る。
- このフォルダーは Vercel では配信されない（.vercelignore の scripts）。
