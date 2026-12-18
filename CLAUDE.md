# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## ⚠️ Live site comes first — read this every session

This site is **in production**. Every push to `main` deploys to both
- Vercel: `https://www.meihodo.com` (custom domain; `meihodo.com` apex redirects to `www`)
- GitHub Pages: `https://meihodoliving.github.io/test/` — **redirect-only since 2026-12-15**: every page there is a noindex stub that forwards to the same page on www.meihodo.com (built by `scripts/build_pages_redirect.py` in CI). It is not a second copy of the site any more.

**The deployed site must stay rendering correctly at all times.** A broken deploy is the most expensive kind of failure here, because real visitors see it. Optimize every change around this priority.

### Before acting on any prompt

1. **Read the user's prompt twice.** If the request is bulk/mechanical — "delete X", "rename Y", "remove all Z", "rewrite paths", "consolidate", "move everything to …" — pause and ask yourself: *does the thing I'm about to remove or change exist for a reason that local testing won't surface?* This repo has at least three foot-guns that look harmless locally and break only on Vercel (see "Deployment invariants" below). When in doubt, **ask the user** before making the change. A 10-second clarification is cheaper than a broken production site.
2. **Pre-flight audit** before any bulk edit to HTML, CSS, or directory structure:
   ```bash
   grep -rn '/public/' --include='*.html' .                       # must be empty
   grep -rn 'href="\.\./[a-z]' --include='*.html' */experiences/   # must be empty
   [ -d public ] && echo BAD || echo OK                            # must say OK
   ```
3. **Never** run destructive commands (`rm -rf`, `git rm`, mass `sed`) without first proving the targets are safe to remove. Move-then-verify-then-delete, not delete-then-hope.

### Before pushing to main

1. `git diff --stat origin/main..HEAD` — eyeball the file count and which trees are touched. If a change you didn't expect appears, investigate before pushing.
2. Re-run the pre-flight audits above. They must still be clean after your edits.
   - **Sitemap dates (owner decision, 2026-12-15): keep them current on every release, without asking.** `lastmod` comes from the date of the commit that changed a page, so a run of `build_seo.py` *before* that commit still writes the old date. After committing page changes, run `python3 scripts/build_seo.py` once more; if `sitemap.xml` changed, commit it (`sitemap: 更新日を反映`) and push it together with the page commit. No scheduled job — just do it as part of each push.
3. If the change touches HTML structure or assets, push and then **curl-verify the live site** before walking away:
   ```bash
   curl -sL https://www.meihodo.com/en/experiences/samurai | grep -c 'class="experience-hero"'    # > 0
   curl -sI https://www.meihodo.com/en/experiences/components.css | head -1                       # 200, not 404
   curl -sI https://www.meihodo.com/styles.css | grep -i content-length                           # 156000+ bytes
   ```
4. If GitHub Pages goes red, fix it immediately. Check with `GH_TOKEN=<token> gh run list --repo meihodoliving/test --limit 3`. The most common failure is a deprecated `actions/*` version.

### Why local "works" ≠ deployed works

Local servers (`live-server`, `python http.server`) do NOT replicate Vercel's behavior:
- They don't auto-treat `public/` as a static-asset root.
- They don't strip trailing slashes (Vercel's `cleanUrls: true` does).
- They serve every file in the working tree without honoring `.vercelignore`.

A page can render perfectly locally and be completely broken on Vercel. **Trust the deployed-site curl checks, not local rendering, when verifying a fix is real.**

## Project

Static multilingual marketing site for **鳴鳳堂 (Meihodo) / Aso Cultural Resort**. Pure HTML + CSS + a tiny vanilla JS file ([lang-switcher.js](lang-switcher.js)). No build step for the live site — files are served as-is.

A separate Next.js 15 / React 19 / Tailwind 4 rewrite lives under [meihodo-rebuild/](meihodo-rebuild/). It is **excluded from the deployed site** (see [.vercelignore](.vercelignore)) and has its own toolchain — treat it as an independent project.

## Common commands

Run from repo root unless noted.

```bash
npm start                      # live-server on :3000 with reload (serves /index.html — the Japanese root)
npm run serve                  # python3 http.server on :8000 (no reload)

npm run lint                   # htmlhint index.html + stylelint styles.css (root files only)

npm run optimize:images:dry    # preview JPG/PNG → WebP conversions
npm run optimize:images        # convert + rewrite references across the repo + delete originals
```

For the Next.js rebuild:

```bash
cd meihodo-rebuild && npm run dev      # next dev --turbopack
cd meihodo-rebuild && npm run lint     # eslint
```

There are no tests in this repo.

## Architecture: the multilingual mirror

### 2026-12 redesign: the pages are generated

Every public page (top, about, experiences list + 10 experiences, accommodations list + 6 buildings, restaurant, access, faq, information + 2 articles) in all five languages is **written by [scripts/site/gen.py](scripts/site/gen.py)**. Do not hand-edit those HTML files; edit the source and regenerate:

```bash
python3 scripts/site/gen.py ja en zh-cn zh-tw ko --repo   # writes the pages at their real URLs
python3 scripts/build_seo.py                              # ALWAYS run after gen.py (re-adds SEO/JSON-LD)
```

- Copy lives in `scripts/site/content_<lang>.py` (`content_ja.py` is the source; the others override it). Layouts of the top / experiences / accommodations pages are `scripts/site/tpl/*.html`; detail pages are built in `gen.py`.
- Assets are absolute `/images/...`; links are absolute `/<lang>/<section>/`. New images live in `/images/hp/` and `/images/yado/`.
- Korean (`/ko/`) is a full fifth tree. 道・宿・食 headings stay in Japanese in every language (owner decision).
- Retired in the redesign (owner decision, 2026-12): `location/` (+`terms`), `things-to-do/`, `campaign/aso-fukkou/`, the restaurant sub-pages and `stay/geihinkan.html`. vercel.json 301s them; do not recreate them.
- Without `--repo`, `gen.py --out <dir>` writes a relative-path preview copy for review.
- **滝行 (`/<lang>/takigyo/`, owner decision 2026-12-18):** written by `scripts/site/takigyo_page.py`, which `gen.py --repo` calls. Its source is `sample/takigyo-bu.html` (ja) and `sample/<lang>/takigyo-bu.html`; edit the ja sample, run `python3 scripts/site/tk_sync.py` to rebuild the four translations, then `gen.py --repo` + `build_seo.py`. Do not hand-edit `/<lang>/takigyo/index.html`. The page title is 滝行 only (心武道 is introduced inside the page); the participant count is read from 業務管理 (`?tkc=1`).

The site is published at five language roots that share an identical directory tree:

```
/index.html        ← the Japanese TOP page. Its only canonical URL is "/".
/ja/  /en/  /zh-cn/  /zh-tw/  /ko/
```

**There is no `/ja/index.html`.** The Japanese top page lives at the repo root and is
published at `/` only; `vercel.json` 301s the exact paths `/ja`, `/ja/` and
`/ja/index.html` to `/`. Do not recreate `ja/index.html` — it would resurrect the
duplicate the redirect exists to kill. Japanese **sub** pages keep their `/ja/...`
URLs (`/ja/information/`, `/ja/campaign/aso-fukkou/`, `/ja/experiences/...`), and the
language switcher only sends Japanese *top-page* switches to `/`.

**`/ja/` is the source of truth.** `/en/`, `/zh-cn/`, `/zh-tw/` are structural mirrors of `/ja/` — same file paths, same HTML structure, only text/links translated. When adding a page, add it under `/ja/` first and propagate.

Each language tree contains the same set of sections: `about/`, `access/`, `accommodations/`, `bunshinkan/`, `edokan/`, `experiences/`, `faq/`, `geihinkan/`, `hinokinoma/`, `information/`, `korokan/`, `restaurant/`, `seiseisya/` (`seiseikan/` is a legacy redirect).

`/zh-hans/restaurant` and `/zh-hant/restaurant` are **retired URLs**. Vercel 301s them (bare, trailing-slash and `.html` forms) to `/zh-cn/restaurant` and `/zh-tw/restaurant` via [vercel.json](vercel.json). The two files [zh-hans/restaurant.html](zh-hans/restaurant.html) / [zh-hant/restaurant.html](zh-hant/restaurant.html) remain only as content-free meta-refresh stubs for GitHub Pages, which cannot send a 301. Do not put content back in them, do not register them in `seo_config.py`, and do not re-add a `robots.txt` `Disallow` for them (crawlers must be able to fetch the old URLs to see the 301). All Chinese content lives under `/zh-cn/` and `/zh-tw/`; [lang-switcher.js](lang-switcher.js) still normalizes `zh-hans → zh-cn` and `zh-hant → zh-tw` for display.

### Scripts that maintain the mirror

The [scripts/](scripts/) directory holds Python utilities that enforce the mirror invariants. They are **not invoked by npm**; run with `python3 scripts/<name>.py` when you need them.

- **Retired (exit without writing):** [create_zh_tw_mirror.py](scripts/create_zh_tw_mirror.py), [build_en_index.py](scripts/build_en_index.py), [build_zh_cn_index.py](scripts/build_zh_cn_index.py). They regenerated whole pages from the Japanese source and would revert hand-maintained translations (the mirror replaced all 43 zh-tw pages with Japanese; the EN generator had drifted ~300 lines from `en/index.html`). Every language's top page and tree is now edited by hand. To add a page, copy the one `ja/` file, fix `lang` and `/ja/` links, translate.
- [zh_cn_mechanical.py](scripts/zh_cn_mechanical.py) — **one-time migration; do not run.** On the current tree it rewrites the zh-cn language switcher's JP link to `/zh-cn/` and the `ja` hreflang to `zh-CN`.
- [build_room_galleries.py](scripts/build_room_galleries.py) — scans `/images/<room>/` and injects `<div class="gallery-grid">` into each language's `<room>/index.html`. Note the directory-name remapping (e.g. page `bunshinkan` ↔ image folder `bunsinkan`, `korokan` ↔ `kourokan`, `seiseikan` ↔ `seiseisya`) defined in `ROOM_TO_DIR`.
- [update_experience_prices.py](scripts/update_experience_prices.py) — single source of truth for experience prices across all four languages. Edit the `PRICES` dict and run; do not hand-edit prices in HTML.
- [fix_lang_zh_cn_links.py](scripts/fix_lang_zh_cn_links.py), [fix_lang_zh_tw_links.py](scripts/fix_lang_zh_tw_links.py), [fix_access_nav_links.py](scripts/fix_access_nav_links.py) — targeted post-hoc rewrites; read the script before running. As of 2026-10 the two `fix_lang_*` scripts rewrite ~30–40 already-correct switcher links back to `…/index.html` forms — dry-run in a throwaway worktree first. [replace_iaido_terms.py](scripts/replace_iaido_terms.py) is **retired** (2026-12; it turned 居合道 into 試し切り) and exits without writing.
- `update_experience_prices.py`, `add_accommodation_jsonld.py`, `add_faq_jsonld.py` also re-insert legacy standalone JSON-LD islands; `build_seo.py` removes them again, so always run `build_seo.py` after any of these.
- [optimize_images.py](scripts/optimize_images.py) — converts JPG/PNG to WebP, rewrites references in `.html`/`.css`/`.js`/etc., deletes originals. Skips `.git` and `node_modules`. Use the `:dry` npm script first.

#### Maintenance backlog (open as of 2026-10-19)

Known script debt, found by running every writer script in a throwaway worktree. None of it is live-site breakage today; each item is a trap for the next person who runs the script. Fix or delete — don't just run.

1. **Retired whole-page generators** — `build_en_index.py`, `build_zh_cn_index.py`, `create_zh_tw_mirror.py` are stubs that `sys.exit` with an explanation (last working code: `git show d66e6cc:scripts/<name>`). Decide whether to delete them outright or replace them with a non-destructive helper (e.g. "scaffold one new page from `ja/`"). Never restore the old behaviour.
2. **`zh_cn_mechanical.py`** — one-time migration that now corrupts the zh-cn language switcher (JP → `/zh-cn/`) and `ja` hreflang. Candidate for deletion or the same retirement stub.
3. **Old link formats** — `fix_lang_zh_cn_links.py` / `fix_lang_zh_tw_links.py` rewrite ~30–40 correct switcher links (incl. ja/en/legacy zh-hans/zh-hant pages) back to `…/index.html` forms. Update them to the `/<lang>/<section>/` form the pages use today, or retire them.
4. **Legacy JSON-LD islands** — `update_experience_prices.py` (MEIHODO-SERVICE-JSONLD), `add_accommodation_jsonld.py` (MEIHODO-ACCOMMODATION-JSONLD) and `add_faq_jsonld.py` (MEIHODO-FAQ-JSONLD) still emit standalone JSON-LD that duplicates the `build_jsonld.py` `@graph`. `build_seo.py` strips it, so today the rule is "always run `build_seo.py` afterwards". The real fix: drop JSON-LD output from the price script (keep its price rewriting) and retire the two `add_*` scripts.
5. **`build_room_galleries.py`** — not destructive, but a run today changes gallery order on 9 room pages. Review the diff before committing.

### SEO / structured data — generated, do not hand-edit

`npm run seo` (`python3 scripts/build_seo.py`) owns every page's `<head>` SEO block and JSON-LD. `npm run seo:check` reports without writing. Both are idempotent.

**Do not hand-edit anything between these markers — the next run overwrites it:**

```
<!-- MEIHODO-SEO-META -->  …canonical, hreflang, description, OG, Twitter…  <!-- /MEIHODO-SEO-META -->
<!-- MEIHODO-JSONLD -->    …one @graph per page…                            <!-- /MEIHODO-JSONLD -->
```

To change what they emit, edit the source instead:

- [seo_config.py](scripts/seo_config.py) — every fact (address, phone, hours, building and experience names, `sameAs`, `knowsAbout`) plus the page registry that decides canonical URLs, hreflang sets and sitemap membership. **Nothing may be added here that a visitor cannot read on the site.** Unverifiable facts go in [AEO_CONTENT_RECOMMENDATIONS.md](AEO_CONTENT_RECOMMENDATIONS.md) as a request to the operator.
- [build_jsonld.py](scripts/build_jsonld.py) — the `@graph`. Entity `@id`s are language-neutral (`#meihodo`, `#kyudo`, `#edokan`) so all four language trees describe one entity; document nodes (`#webpage`, `#breadcrumb`, `#faq`) are per-URL.
- [build_head_meta.py](scripts/build_head_meta.py) — canonical/hreflang/OG/Twitter. Also warns about non-`ja` pages still showing Japanese body copy.
- [build_sitemap.py](scripts/build_sitemap.py) — `sitemap.xml` + `robots.txt`. `lastmod` comes from git history, never from the clock.

Two rules the generators encode, worth not re-breaking:

1. **Canonical URLs carry no trailing slash and no `.html`.** Vercel's `cleanUrls: true` + `trailingSlash: false` means `/ja/restaurant/` 308-redirects to `/ja/restaurant`. A canonical pointing at the slash form points at a redirect. (Internal `href`s still use the slash form; that is a separate, deliberate non-change — see AEO recommendations P2-5.)
2. **Never invent a fact to fill a schema property.** No `aggregateRating`, no `dateModified` stamped at build time, no price the site does not publish. Missing markup is recoverable; markup that lies is not.

After running it, re-check the deployed pages per "Before pushing to main" — this touches every HTML file in the repo.

### Shared front-end pieces

- [styles.css](styles.css) at the repo root is the old shared stylesheet. The generated pages carry their own CSS and no longer use it; keep it for the remaining legacy pages.
- **Serif font is a variable:** write `font-family: var(--font-serif-cjk), serif`, never a literal `'Noto Serif JP'`. `:root` sets it to Noto Serif JP (ja/en); `html[lang="zh-CN"]` / `html[lang="zh-TW"]` switch to Noto Serif SC / TC, which zh-cn / zh-tw pages load from Google Fonts alongside JP. A literal JP font on a Chinese page makes glyphs missing from Noto Serif JP fall back one by one to a system font.
- [lang-switcher.js](lang-switcher.js) is included as `<script src="/lang-switcher.js" defer>` on every page that has a `#lang-btn` / `#lang-dropdown`. It infers the current language from the URL prefix and rewrites the path to switch.
- Experience pages under `/ja/experiences/<slug>/` share [ja/experiences/components.css](ja/experiences/components.css) and follow the layout documented in [ja/experiences/README.md](ja/experiences/README.md). Use [ja/experiences/kyudo/](ja/experiences/kyudo/) as the reference implementation; [UPDATE_SUMMARY.md](UPDATE_SUMMARY.md) records the standardization pattern.

## Deployment

Two deploy targets are wired up. Both serve the repo root.

- **Vercel** — [vercel.json](vercel.json) sets `framework: null`, `outputDirectory: "."`, `cleanUrls: true`, no install/build. [.vercelignore](.vercelignore) excludes `node_modules`, `meihodo-rebuild`, `scripts`, `.claude`, `portfolio`.
- **GitHub Pages** — [.github/workflows/deploy.yml](.github/workflows/deploy.yml) runs on push to `main` and publishes **only redirect stubs** (`scripts/build_pages_redirect.py --out _pages`): each HTML path forwards to www.meihodo.com, unknown paths go through `404.html`, and nothing else (images, CSS, `scripts/`, working files) is served. Owner decision 2026-12-15: the old full mirror duplicated the site and exposed working files. `scripts/build_pages_base.py` is no longer used by the workflow; do not bring the full mirror back.

Because `cleanUrls: true` is set on Vercel, prefer linking to `/ja/about/` rather than `/ja/about/index.html` for new internal links (existing links use `index.html` and still work).

### Deployment invariants — DO NOT VIOLATE

Each rule below corresponds to a real outage that has hit this repo. The pattern in every case was the same: the change looked fine locally, was pushed, and broke production. **Don't reopen any of these.**

1. **No `public/` directory. Ever.** Vercel auto-treats `public/` as a static-asset root and silently shadows the repo-root `styles.css` / `index.html` with whatever's inside `public/` — even when `outputDirectory: "."` is set. Local servers don't do this, so the disparity is invisible until deploy. If you're about to create `public/anything`, stop — put the files at the repo root (`/images/`, `/styles.css`, etc.). Caused outages: `d079a20` (first fix), and again post-`fa5b0eb` (full removal).
2. **All image references are absolute from the repo root: `/images/...`.** Never `/public/images/...`, never `./images/...`, never `../images/...`. Absolute paths resolve identically at every URL depth, in every language tree, on both deploy targets. Caused outage: 216 stale `/public/images/...` refs across 72 files after `public/` was deleted.
3. **Cross-directory links from sub-pages must be absolute, not `..`-relative.** Vercel runs `cleanUrls: true` + `trailingSlash: false`, which canonicalizes `/en/experiences/iaido/` → `/en/experiences/iaido` (no trailing slash). The browser then treats `iaido` as a *filename* in `/en/experiences/`, so `../components.css` resolves to `/en/components.css` (**404**), not `/en/experiences/components.css`. Local servers preserve the trailing slash and don't hit this, so the page renders fine locally and totally unstyled on Vercel. Concrete rules:
   - Cross-directory: use absolute. `<link href="/en/experiences/components.css">`, `<a href="/en/experiences/chado/">`.
   - Up-to-root: relative is fine as long as you have *enough* `..`s to clamp at `/`. From a page at depth N, use N `..`s (or more — extras clamp harmlessly). E.g. `<link href="../../../styles.css">` from `/en/experiences/<slug>/index.html` works because three `..`s clamp to `/`.
   - **Anything in between is broken on Vercel.** A single `..` from depth ≥ 2 is the trap.
   - Audit with: `grep -rn 'href="\.\./[a-z]' --include='*.html' */experiences/` — must be empty. Caused outage: every experience page was unstyled because `<link href="../components.css">` 404'd silently.
4. **Never deploy without verifying the live site.** After pushing a change that touches HTML/CSS/assets, curl the deployed page and grep for the styles you expect to see. The "Before pushing to main" section above has the exact commands.

If the deployed site looks visually broken but local is fine, your first three checks are:
- `grep -rn '/public/' --include='*.html' .` → must be empty (rule 1+2)
- `ls public/` → must say "No such file" (rule 1)
- `grep -rn 'href="\.\./[a-z]' --include='*.html' */experiences/` → must be empty (rule 3)

## Conventions

- **Internal links: absolute paths rooted at language.** `href="/ja/experiences/"`, not relative `../`. Two reasons: (a) the mirror scripts depend on it — relative paths break the `s/\/ja\//\/zh-tw\//` rewrite; (b) `..` from a sub-page breaks under Vercel `cleanUrls` (see Deployment invariant 3).
- **Image `src`/`srcset`: absolute from repo root.** `src="/images/top/top.webp"`. See Deployment invariant 2.
- **The only safe relative path is up-to-root.** `<link href="../styles.css">` from `/ja/index.html`, `<link href="../../../styles.css">` from a depth-3 page — both clamp at `/styles.css`. Everything else must be absolute.
- **Generated pages: change `scripts/site/` and regenerate all five languages**, then run `build_seo.py`. Never edit one language's HTML by hand.
- **Prices, room names, and other cross-page facts that have a generator script in [scripts/](scripts/) should be edited in the script, not in HTML.**
- **Copy principle (owner policy, 2026-10):** 鳴鳳堂公式サイトでは、最高級・究極・上質・特別など、根拠のない抽象的な品質評価や誇張表現を原則使用しない。代わりに、日本文化体験の内容、建物の構造、客室設備、料理の内容、阿蘇の自然環境など、具体的な事実を優先して紹介する。 The 上質 and 特別 bullets below apply it. Superlatives covered here in every tree: 最高級 / 究極 / 最高品質 / 極上 / 至高 / 最高峰 / 贅沢 / 格式高い / 高級 (as a claim); exceptional / ultimate / finest / supreme / top-quality / luxurious / pinnacle / world-class, and an en `refined` / `elegant` the ja source does not have; 最高级 / 顶级 / 极品 / 极致 / 奢华 / 世界级; 最高級 / 頂級 / 極品 / 極致 / 奢華 / 世界級. Replace them with what the course, room or experience contains (e.g. 「先附から甘味まで9品の会席コースです」, 「特選よりお造り・握り・巻物の数が多いおまかせ寿司です」) — never with a new selling word. **最高級 is banned outright, names included** (owner decision, 2026-10): do not use 最高級 / 最高级 / 至尊 / 顶级 / 頂級 / finest / highest grade / top grade in any menu name, course item, tier label, description, meta or JSON-LD. The former top-tier sushi is now plainly 「おまかせ寿司」 / `Omakase` / 主厨精选寿司 next to （基本）/（特選）; the owner chose that name knowing it matches the section heading — do not add a grade back. The kaiseki 匠 course lists 造り / 焼物 without a grade label. Other menu and tier names (特選, 基本, 季・雅・匠, `premium`, 精选) are the owner's to rename; leave them. Still under review with the owner (do not change without asking): 上品な味わい / 上品な甘味 and their en `refined` / `elegant` translations, 京都の名店 / celebrated, フランスの名門ワイナリー / renowned, 最大級の和太鼓.
- **Copy: no 上質, no inflated quality claims.** Do not write 上質 (上質な空間 / 滞在 / 時間 / サービス …) or its equivalents in the other trees (high-quality, premium, refined, fine, elevated, 上质, 上乘, 优质, 高品质, 優質, 高品質, 甄选 …) when they only assert quality. Say what the room, meal or experience concretely has instead: materials, layout, what is included, what you do there (e.g. 「天然檜材を使用した客室」, not 「上質な客室」). This applies to body copy, meta/OG descriptions and `seo_config.py` text alike. Proper nouns and product/tier labels (特選, `Premium Japanese breakfast`, 精选) are names, not claims; leave them. Before committing copy changes, run `grep -rn '上質\|上质\|上乘\|高品质\|高品質\|优质\|優質' --include='*.html' --include='*.py' .`; it must be empty.
- **Copy: no 特別 (or any abstract selling word) either.** Do not write 特別 / 特別な / 特別感 / 特別な時間 / 特別な空間 / 特別な体験, or the same puffery in the other trees (special, exclusive, extraordinary, unique, memorable, unforgettable, a day that stands apart; 特别, 特殊场合, 独特, 专属, 独一无二, 难忘; 特別, 獨特, 專屬, 難忘). Describe the building, room, facility or Japanese-culture experience concretely instead: what it is made of, what it contains, how many people, what you do there (e.g. 「文心館の客室や設備をご紹介します」, 「4室完備の個室で、2名から12名まで対応」). If removing the word leaves a sentence with nothing to say, delete the sentence. Keep words that state a fact or a name: 特別純米酒 (sake grade), 特別料金 (the group-rate condition on the reservation page), `Exclusive use: Entire villa` / for your exclusive use (private / buyout), 专属露天风吕 (専用露天風呂), Kumamoto specialties (特産品), special-selection (特選), 專屬於自己的 (your own), Edokan's 「特殊な客室」 (owner-approved wording). Formal dish and plan names are not ours to rename. Before committing copy, review `grep -rnE '特別|特别|特殊|独特|獨特|专属|專屬|难忘|難忘' --include='*.html' --include='*.py' --include='*.txt' .` and `grep -rniE 'special|exclusive|extraordinary|exceptional|unique|memorable|unforgettable' --include='*.html' en/`: every hit must be one of the factual uses above.
- **No 試し切り, anywhere — the /iaido/ experience is 居合道.** Owner decision (2026-12): the word 試し切り may raise legal problems, so no experience on the site uses it or its translations (試し斬り / 試斬 / 试斩 / Tameshigiri / test cutting / 다메시기리 …), and no page describes cutting tatami or rolled mats with a real sword (畳表を斬る, 巻藁, 切れ味, 斬切榻榻米, rolled tatami …). Label it 居合道 / `Iaido` / 居合道 and describe it as learning iaido etiquette and the basic forms (抜刀・納刀) under an instructor. This covers nav/footer labels, the samurai programme, FAQ, meta/OG/JSON-LD, `seo_config.py`, `llms.txt` and `guest/i18n/*.js`. Do not run the retired `replace_iaido_terms.py`. Before committing copy, `grep -rnIE '試し切り|試し斬り|試斬|试斩|[Tt]ameshigiri|test.cutting|다메시기리|畳表|巻藁|斬切|斩切' --include='*.html' --include='*.py' --include='*.txt' --include='*.xml' --include='*.js' .` must show nothing outside CLAUDE.md, the retired script and `fix_footer_experience_links.py`'s legacy label map.
- **No BBQ, anywhere.** Meihodo does not offer BBQ and does not advertise it on the site (owner decision, 2026-10). Do not add BBQ / barbecue / バーベキュー / 烧烤 / 燒烤 menus, sets, prices, photos, pairing cards, FAQ entries, links, meta/OG/JSON-LD text, `llms.txt` lines or `seo_config.py` entries in any language, and do not restore the deleted `/<lang>/restaurant/bbq.html` pages (their URLs are meant to 404; do not redirect them). The removed content is in git history (`git show 65e1423:ja/restaurant/bbq.html`) for reference only. Kaiseki 焼き物 / 烤物 / grilled courses are not BBQ — leave them. Before committing copy changes, `grep -rniI 'bbq\|barbecue\|barbeque\|バーベキュー\|烧烤\|燒烤' --include='*.html' --include='*.py' --include='*.txt' --include='*.xml' .` must be empty. More generally: never describe a service Meihodo does not provide, or an equipment/quality advantage the site cannot back up.
