#!/usr/bin/env python3
"""Single source of truth for every SEO / AEO fact the generators emit.

Nothing in this file may be invented. Every literal below is either
 - copied from a page that a visitor can read on www.meihodo.com, or
 - a structural fact about the site (URL shapes, which files exist).

If a value cannot be verified on the live site it belongs in
AEO_CONTENT_RECOMMENDATIONS.md as a request to the operator, not here.

Used by build_jsonld.py, build_head_meta.py and build_sitemap.py.
"""
from __future__ import annotations

import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
BASE = "https://www.meihodo.com"

LANGS = ("ja", "en", "zh-cn", "zh-tw", "ko")

# Languages a guest can be served / taught / answered in - NOT the languages
# the website is published in. */faq/ states Japanese and English guidance
# (「英語でのご案内・ご指導にも対応しております」); nothing on the site says
# instruction or enquiries are handled in Chinese, so Chinese is not claimed
# until the operator confirms it (2026-11).
SERVICE_LANGUAGES = ["ja", "en"]

# BCP-47 tags for hreflang / inLanguage. The directory names are lowercase
# slugs; these are the actual language tags.
LANG_TAG = {"ja": "ja", "en": "en", "zh-cn": "zh-Hans", "zh-tw": "zh-Hant", "ko": "ko"}
HREFLANG = {"ja": "ja", "en": "en", "zh-cn": "zh-Hans", "zh-tw": "zh-Hant", "ko": "ko"}

# ---------------------------------------------------------------------------
# Stable entity identifiers.
#
# Physical things (the estate, its buildings, the restaurant) and the services
# offered there are ONE entity each, no matter which language page describes
# them, so their @id carries no language segment. Only the document-layer
# nodes (WebPage / BreadcrumbList / FAQPage) are per-URL.
# ---------------------------------------------------------------------------
ID_WEBSITE = f"{BASE}/#website"
ID_ORG = f"{BASE}/#organization"
ID_MEIHODO = f"{BASE}/#meihodo"
ID_RESTAURANT = f"{BASE}/#restaurant"


def entity_id(slug: str) -> str:
    return f"{BASE}/#{slug}"


# ---------------------------------------------------------------------------
# Verified facts.
#
# Address / phone: ja/restaurant/index.html footer and ja/access/index.html.
# Email: the existing root index.html JSON-LD.
# Coordinates: carried over from the JSON-LD already deployed at the root; see
#   AEO_CONTENT_RECOMMENDATIONS.md P0-3, the operator still has to confirm them.
# ---------------------------------------------------------------------------
POSTAL_CODE = "869-2231"
TELEPHONE = "+81-967-24-5090"
TELEPHONE_DISPLAY = "0967-24-5090"
EMAIL = "meihodoliving@gmail.com"
LATITUDE = "32.923696"
LONGITUDE = "131.012587"
CHECKIN_TIME = "15:00"   # */faq/ 「チェックインは15:00以降」
CHECKOUT_TIME = "11:00"  # */faq/ 「チェックアウトは11:00まで」
HAS_MAP = "https://www.google.com/maps/search/?api=1&query=" "熊本県阿蘇市永草1943-28"

ADDRESS = {
    "ja": {"street": "永草1943-28", "locality": "阿蘇市", "region": "熊本県"},
    "en": {"street": "1943-28 Nagakusa", "locality": "Aso", "region": "Kumamoto"},
    "zh-cn": {"street": "永草1943-28", "locality": "阿苏市", "region": "熊本县"},
    "zh-tw": {"street": "永草1943-28", "locality": "阿蘇市", "region": "熊本縣"},
}

BRAND = {"ja": "鳴鳳堂", "en": "Meihodo", "zh-cn": "鸣凤堂", "zh-tw": "鳴鳳堂"}
ALT_NAMES = {
    "ja": ["Meihodo", "鳴鳳堂 阿蘇"],
    "en": ["鳴鳳堂", "Meihodo Aso"],
    "zh-cn": ["Meihodo", "鳴鳳堂"],
    "zh-tw": ["Meihodo", "鳴鳳堂"],
}

CITY = {"ja": "阿蘇市", "en": "Aso", "zh-cn": "阿苏市", "zh-tw": "阿蘇市"}
REGION = {"ja": "熊本県", "en": "Kumamoto Prefecture", "zh-cn": "熊本县", "zh-tw": "熊本縣"}

LOGO = f"{BASE}/images/top/top.webp"
DEFAULT_IMAGE = f"{BASE}/images/top/top.webp"

# Only accounts that are linked from the site's own footer, and that are the
# facility itself rather than a listing about it, belong in sameAs.
# hpdsp (booking) and asoview (activity booking) are third-party listings, so
# they are attached as subjectOf / Offer.url instead.
SAME_AS = [
    "https://www.instagram.com/meihodo_manor/",
    "https://www.facebook.com/p/%E9%B3%B4%E9%B3%B3%E5%A0%82-Meihodo-100081920688959/",
]

BOOKING_URL = "https://www.hpdsp.net/meihodo/hw/hwp3100/hww3101.do?yadNo=309467"
ACTIVITY_URL = {
    "ja": "https://www.asoview.com/channel/activities/ja/meihodo/offices/4369/courses?language_type=ja",
    "en": "https://www.asoview.com/channel/activities/ja/meihodo/offices/4369/courses?language_type=en",
    "zh-cn": "https://www.asoview.com/channel/activities/ja/meihodo/offices/4369/courses?language_type=zh-CN",
    "zh-tw": "https://www.asoview.com/channel/activities/ja/meihodo/offices/4369/courses?language_type=zh-TW",
}

# Read off ja/about/index.html: "敷地面積56,000平米、41棟からなる文化施設".
SITE_AREA_SQM = 56000
BUILDING_COUNT = 37

# Facility description, per language, condensed from the page each language
# actually shows (ja/about, en/about, ...).
FACILITY_DESCRIPTION = {
    "ja": "熊本県阿蘇市、敷地面積56,000平米・41棟からなる文化施設。侍体験、弓道・剣道・空手・居合道などの武道体験、茶道・華道・盆石・和太鼓などの伝統文化体験と滝行、一棟貸し切りの宿泊棟、料亭、撮影施設の貸出を行っています。",
    "en": "A cultural estate in Aso, Kumamoto, Japan, spanning 56,000 square meters and 41 buildings. Meihodo offers a samurai experience, martial-arts experiences such as kyudo, kendo, karate and iaido, traditional cultural experiences such as tea ceremony, ikebana, bonseki and wadaiko, takigyo (waterfall meditation), private whole-building lodging, a kaiseki restaurant, and the estate as a photography location.",
    "zh-cn": "位于熊本县阿苏市、占地56,000平方米、由41栋建筑构成的文化设施。提供武士体验，弓道、剑道、空手道、居合道等武道体验，茶道、华道、盆石、和太鼓等传统文化体验与瀑布修行，以及整栋包租的住宿、料亭与拍摄场地租借。",
    "zh-tw": "位於熊本縣阿蘇市、佔地56,000平方公尺、由41棟建築構成的文化設施。提供侍體驗，弓道、劍道、空手道、居合道等武道體驗，茶道、華道、盆石、和太鼓等傳統文化體驗與瀑布修行，以及整棟包租的住宿、料亭與拍攝場地租借。",
}

# knowsAbout: the subject areas the site actually teaches and documents.
# Kept to what has a page behind it - this is an expertise claim, not a
# keyword list.
KNOWS_ABOUT = [
    "Japanese traditional culture",
    "Japanese martial arts",
    "Kyudo (Japanese archery)",
    "Kendo",
    "Karate",
    "Iaido (the art of drawing the Japanese sword)",
    "Samurai culture",
    "Japanese tea ceremony (Sado)",
    "Ikebana (Japanese flower arrangement)",
    "Bonseki",
    "Wadaiko (Japanese drumming)",
    "Takigyo (waterfall meditation)",
    "Cultural tourism in Aso, Kumamoto",
]

# Amenities visible on ja/about/index.html's facility map.
AMENITIES = {
    "ja": ["武道場", "弓道場", "茶室（青蓮舎）", "柔術堂", "太鼓堂", "お滝場", "鼓楼", "料亭", "無料駐車場", "Wi-Fi"],
    "en": ["Martial arts hall", "Kyudo (archery) range", "Tea house (Seirensha)", "Jujutsu hall", "Taiko hall", "Waterfall training site", "Drum tower", "Restaurant", "Free parking", "Wi-Fi"],
    "zh-cn": ["武道场", "弓道场", "茶室（青莲舍）", "柔术堂", "太鼓堂", "瀑布修行场", "鼓楼", "料亭", "免费停车场", "Wi-Fi"],
    "zh-tw": ["武道場", "弓道場", "茶室（青蓮舍）", "柔術堂", "太鼓堂", "瀑布修行場", "鼓樓", "料亭", "免費停車場", "Wi-Fi"],
}

# ---------------------------------------------------------------------------
# Restaurant - 料亭 鳴鳳堂
# Hours and phone are printed in the footer of every */restaurant/ page.
# ---------------------------------------------------------------------------
RESTAURANT_NAME = {
    "ja": "料亭 鳴鳳堂",
    "en": "Ryotei Meihodo",
    "zh-cn": "料亭 鸣凤堂",
    "zh-tw": "料亭 鳴鳳堂",
}
RESTAURANT_HOURS = [("07:30", "10:00"), ("17:00", "21:00")]
RESTAURANT_IMAGE = f"{BASE}/images/top/ryotei.webp"

# ---------------------------------------------------------------------------
# Lodging buildings. Each is let as a whole building (一棟貸し), so House is
# the accurate type - HotelRoom would say a room inside a hotel, which these
# are not. Booking is expressed as a ReserveAction rather than an Offer; see
# build_jsonld.node_building for why.
#
# `seiseikan` is deliberately absent: vercel.json 301s it to seiseisya.
# ---------------------------------------------------------------------------
BUILDINGS = ("geihinkan", "korokan", "edokan", "bunshinkan", "seiseisya", "hinokinoma")

BUILDING_NAMES = {
    "geihinkan": {"ja": "迎賓館", "en": "Geihinkan", "zh-cn": "迎宾馆", "zh-tw": "迎賓館"},
    "korokan": {"ja": "鴻臚館", "en": "Korokan", "zh-cn": "鸿胪馆", "zh-tw": "鴻臚館"},
    "edokan": {"ja": "江戸館", "en": "Edokan", "zh-cn": "江户馆", "zh-tw": "江戶館"},
    "bunshinkan": {"ja": "文心館", "en": "Bunshinkan", "zh-cn": "文心馆", "zh-tw": "文心館"},
    "seiseisya": {"ja": "清静舎", "en": "Seiseisha", "zh-cn": "清静舍", "zh-tw": "清靜舍"},
    "hinokinoma": {"ja": "檜の間", "en": "Hinoki no Ma", "zh-cn": "桧之间", "zh-tw": "檜之間"},
}

# ---------------------------------------------------------------------------
# Cultural experiences. Names come from each language's own page title.
# Durations are read out of the pages by build_jsonld.py, not hardcoded.
# ---------------------------------------------------------------------------
EXPERIENCES = ("samurai", "kyudo", "kendo", "iaido", "karate", "chado", "taiko", "bonseki", "kado", "takigyo")

# English romanised names, used as alternateName on every language so an AI
# can join the Japanese and English labels for the same practice.
EXPERIENCE_ALT = {
    "samurai": ["Samurai experience", "侍体験"],
    "kyudo": ["Kyudo", "Japanese archery", "弓道"],
    "kendo": ["Kendo", "Japanese swordsmanship", "剣道"],
    "iaido": ["Iaido", "Japanese sword-drawing art", "居合道"],
    "karate": ["Karate", "空手"],
    "chado": ["Chado", "Sado", "Japanese tea ceremony", "茶道"],
    "taiko": ["Wadaiko", "Japanese drumming", "和太鼓"],
    "bonseki": ["Bonseki", "盆石"],
    "kado": ["Kado", "Ikebana", "Japanese flower arrangement", "華道"],
    "takigyo": ["Takigyo", "Waterfall meditation", "滝行"],
}

# Schema.org category for each experience, so the two families stay separable.
EXPERIENCE_CATEGORY = {
    "samurai": "Japanese martial arts",
    "kyudo": "Japanese martial arts",
    "kendo": "Japanese martial arts",
    "iaido": "Japanese martial arts",
    "karate": "Japanese martial arts",
    "chado": "Japanese traditional culture",
    "taiko": "Japanese traditional culture",
    "bonseki": "Japanese traditional culture",
    "kado": "Japanese traditional culture",
    "takigyo": "Japanese traditional culture",
}

# ---------------------------------------------------------------------------
# Indoor venues.
#
# The experiences each */things-to-do/ page tags 「屋内」/ "Indoor" are held in
# named buildings on the estate. Giving those buildings an @id of their own is
# what lets the graph state "茶道 happens *inside* the 茶室" instead of leaving
# "indoor" as an adjective buried in prose - which is the join an answer engine
# needs to get from "阿蘇 雨の日 観光" to this site.
#
# WHICH experiences are indoor is deliberately NOT listed here. build_jsonld.py
# reads that off each things-to-do page's own `ttd-tag--indoor` markup, so the
# tag a visitor reads and the `location` the graph asserts cannot drift apart.
# This table only names the venues, and every name below is one the site
# already prints - see AMENITIES above and the ttd-rainy section of
# */things-to-do/, which lists 茶室 青蓮舎 / 柔術堂 / 武道場 by name.
# ---------------------------------------------------------------------------
INDOOR_VENUES = {
    "budojo": {
        "ja": "武道場", "en": "Martial arts hall",
        "zh-cn": "武道场", "zh-tw": "武道場",
    },
    "seirensha": {
        "ja": "茶室 青蓮舎", "en": "Tea house (Seirensha)",
        "zh-cn": "茶室 青莲舍", "zh-tw": "茶室 青蓮舍",
    },
    "daikodo": {
        "ja": "柔術堂", "en": "Jujutsu hall",
        "zh-cn": "柔术堂", "zh-tw": "柔術堂",
    },
}

# Which venue each indoor experience is held in, as the pages state it. An
# experience absent from this table gets no `location`: 弓道・和太鼓・華道・居合道
# are held wherever the group size and the day's weather allow, which the pages
# say in so many words, so asserting a fixed venue for them would be an
# invention.
EXPERIENCE_VENUE = {
    "kendo": "budojo",
    "karate": "budojo",
    "chado": "seirensha",
    "bonseki": "daikodo",
}

# The rainy-day list on */things-to-do/. Its members are whatever that page
# tags indoor, so the name and description stay generic rather than naming four
# experiences a future edit might change.
INDOOR_LIST_NAME = {
    "ja": "雨の日でも楽しめる鳴鳳堂の屋内文化体験",
    "en": "Indoor Japanese cultural experiences at Meihodo, for a rainy day in Aso",
    "zh-cn": "雨天也能享受的鸣凤堂室内文化体验",
    "zh-tw": "雨天也能享受的鳴鳳堂室內文化體驗",
}
INDOOR_LIST_DESCRIPTION = {
    "ja": (
        "鳴鳳堂の敷地内にある茶室・武道場・柔術堂などの屋内施設で行う日本文化体験です。"
        "屋外の観光が難しい雨の日でも、阿蘇での旅の予定を組み立てていただけます。"
    ),
    "en": (
        "Japanese cultural experiences held indoors on the Meihodo estate - in the tea "
        "house, the martial arts hall and the jujutsu hall - so a rainy day in Aso still "
        "has a plan."
    ),
    "zh-cn": (
        "在鸣凤堂园区内的茶室、武道场、柔术堂等室内设施举行的日本文化体验。"
        "即使遇上不适合户外观光的雨天，也能安排阿苏的旅行行程。"
    ),
    "zh-tw": (
        "在鳴鳳堂園區內的茶室、武道場、柔術堂等室內設施舉行的日本文化體驗。"
        "即使遇上不適合戶外觀光的雨天，也能安排阿蘇的旅行行程。"
    ),
}

# ---------------------------------------------------------------------------
# Experience-page meta descriptions.
#
# The hand-written descriptions on the ten experience pages said what the
# practice feels like but not WHERE it is, how long it takes, what it costs, or
# that a day visitor can book it - exactly what a traveller (or an answer
# engine) asking "熊本で弓道体験できる場所は？" needs. build_jsonld.
# experience_description() assembles:
#
#   PREFIX  +  the page's own hero subtitle  +  duration / adult price  +  ONLY
#
# Duration is read off the ja page (iso_duration) and price off
# update_experience_prices.PRICES, the same sources the Offer nodes use, so the
# description cannot drift from the price table a visitor reads. The
# experience-only sentence is the one each experience page now prints in its
# 注意事項 list and the FAQ / things-to-do pages already state.
# ---------------------------------------------------------------------------
EXPERIENCE_DESC_PREFIX = {
    "ja": "熊本県阿蘇市の文化施設・鳴鳳堂の{name}。",
    "en": "{name} in Aso, Kumamoto, at the Meihodo cultural estate. ",
    "zh-cn": "熊本县阿苏市文化设施鸣凤堂的{name}。",
    "zh-tw": "熊本縣阿蘇市文化設施鳴鳳堂的{name}。",
}
EXPERIENCE_DESC_FACTS = {
    "ja": "所要時間{duration}、大人{price}（税込）。",
    "en": " {duration}; adults {price} incl. tax.",
    "zh-cn": "所需时间{duration}，成人{price}（含税）。",
    "zh-tw": "所需時間{duration}，成人{price}（含稅）。",
}
EXPERIENCE_ONLY = {
    "ja": "ご宿泊されない方も、体験のみご予約いただけます。",
    "en": "Experience-only bookings are welcome for visitors who are not staying overnight.",
    "zh-cn": "不在鸣凤堂住宿的旅客，亦可仅预订体验。",
    "zh-tw": "不在鳴鳳堂住宿的旅客，亦可僅預約體驗。",
}
# The en sentence above is too long to fit a 300-character description after
# the subtitle, so the description uses this shorter form of the same fact.
EXPERIENCE_ONLY_DESC = dict(EXPERIENCE_ONLY, en="No overnight stay needed to book.")

# Second line added to each experience page's 注意事項 list: where the session
# is held, with a link to the access page. Address is the footer's.
EXPERIENCE_VENUE_NOTE = {
    "ja": '会場は熊本県阿蘇市永草1943-28の鳴鳳堂です。行き方は<a href="/ja/access/">交通アクセス</a>をご覧ください。',
    "en": 'Sessions are held at Meihodo, 1943-28 Nagakusa, Aso, Kumamoto. See <a href="/en/access/">Access</a> for directions.',
    "zh-cn": '体验地点为鸣凤堂（熊本县阿苏市永草1943-28）。交通方式请参阅<a href="/zh-cn/access/">交通指南</a>。',
    "zh-tw": '體驗地點為鳴鳳堂（熊本縣阿蘇市永草1943-28）。交通方式請參閱<a href="/zh-tw/access/">交通方式</a>。',
}


# Labels for the two external booking destinations, copied from each language's
# own fixed booking buttons on the home page.
BOOKING_LABEL = {
    "ja": "宿泊予約", "en": "Book stay", "zh-cn": "住宿预订", "zh-tw": "住宿預約",
}
ACTIVITY_LABEL = {
    "ja": "体験予約", "en": "Book an Experience", "zh-cn": "体验预订", "zh-tw": "體驗預約",
}

RESTAURANT_SUBPAGES = (
    "access", "breakfast", "chef", "drinks", "faq",
    "gallery", "kaiseki", "policy", "private-dining", "reservation", "sushi",
)

# ---------------------------------------------------------------------------
# Breadcrumb labels.
# ---------------------------------------------------------------------------
CRUMB = {
    "home": {"ja": "ホーム", "en": "Home", "zh-cn": "首页", "zh-tw": "首頁"},
    "about": {"ja": "施設紹介", "en": "About", "zh-cn": "设施介绍", "zh-tw": "設施介紹"},
    "access": {"ja": "アクセス", "en": "Access", "zh-cn": "交通", "zh-tw": "交通"},
    "accommodations": {"ja": "宿泊", "en": "Stay", "zh-cn": "住宿", "zh-tw": "住宿"},
    "experiences": {"ja": "体験プログラム", "en": "Experiences", "zh-cn": "体验项目", "zh-tw": "體驗項目"},
    "location": {"ja": "撮影施設", "en": "Photography", "zh-cn": "拍摄场地", "zh-tw": "拍攝場地"},
    "faq": {"ja": "よくある質問", "en": "FAQ", "zh-cn": "常见问题", "zh-tw": "常見問題"},
    "privacy": {"ja": "プライバシーポリシー", "en": "Privacy Policy", "zh-cn": "隐私政策", "zh-tw": "隱私權政策"},
    "plans": {"ja": "ご宿泊プラン", "en": "Stay Plans", "zh-cn": "住宿方案", "zh-tw": "住宿方案"},
    "contact": {"ja": "お問い合わせ", "en": "Contact", "zh-cn": "联系我们", "zh-tw": "聯絡我們"},
    "company": {"ja": "会社概要", "en": "Company", "zh-cn": "公司概要", "zh-tw": "公司概要"},
    "around": {"ja": "周辺情報", "en": "Around Meihodo", "zh-cn": "周边信息", "zh-tw": "周邊資訊"},
    "takigyo": {"ja": "滝行", "en": "Takigyo", "zh-cn": "瀑布修行", "zh-tw": "瀑布修行"},
    "ichinichi": {"ja": "鳴鳳堂での一日", "en": "A Day at Meihodo", "zh-cn": "在鸣凤堂的一天", "zh-tw": "在鳴鳳堂的一天"},
    "things-to-do": {
        "ja": "鳴鳳堂での過ごし方", "en": "Things to Do",
        "zh-cn": "鸣凤堂的度过方式", "zh-tw": "鳴鳳堂的度過方式",
    },
    "restaurant": {"ja": "料亭 鳴鳳堂", "en": "Ryotei Meihodo", "zh-cn": "料亭 鸣凤堂", "zh-tw": "料亭 鳴鳳堂"},
    # The 阿蘇ふっこう割 campaign page now has a translated edition in every
    # language tree, so the label is carried in all four. The promotion is run
    # by 阿蘇市 and its own page states no residency condition - the campaign
    # name is transliterated rather than replaced so a guest can quote it.
    "campaign-aso-fukkou": {
        "ja": "阿蘇ふっこう割（熊本応援キャンペーン）",
        "en": "Aso Fukko-wari (Support Kumamoto Campaign)",
        "zh-cn": "阿苏复兴折扣（熊本应援活动）",
        "zh-tw": "阿蘇復興折扣（熊本應援活動）",
    },
    "information": {"ja": "お知らせ", "en": "News", "zh-cn": "最新消息", "zh-tw": "最新消息"},
    # Breadcrumb leaf for the 阿蘇山・中岳 alert-level article. Shortened from
    # the headline so the trail stays readable; the full headline is the
    # article's own <h1>. Each string is the one its page actually renders in
    # .breadcrumb-current, so the visible trail and the BreadcrumbList agree.
    "news-aso-nakadake-alert-level-2": {
        "ja": "阿蘇山・中岳の噴火警戒レベル引き下げについて",
        "en": "About the Nakadake eruption alert level being lowered",
        "zh-cn": "关于阿苏山中岳喷发警戒等级下调",
        "zh-tw": "關於阿蘇山中岳噴發警戒等級下調",
    },
    # 「九州ふっこう割の受付について」. Same rule: each string is the page's own
    # .breadcrumb-current.
    "news-kyushu-fukkowari-reservations": {
        "ja": "九州ふっこう割の受付について",
        "en": "Reservations with the Kyushu Fukko-wari discount",
        "zh-cn": "关于“九州复兴折扣”预约受理的通知",
        "zh-tw": "關於「九州復興折扣」預約受理的公告",
    },
}


# ---------------------------------------------------------------------------
# The 阿蘇ふっこう割 announcement.
#
# The campaign page is a dated announcement, not a standing description of a
# facility, so it carries an Article node of its own on top of the usual
# WebPage. Every literal here is readable on
# https://www.meihodo.com/ja/campaign/aso-fukkou itself - the headline is the
# page's own <h1>/<title>, the dates are the campaign dates the page states,
# and the image is the banner it shows.
#
# datePublished / dateModified are NOT stamped from the clock: they are the
# dates this page was published and last edited, kept here by hand so a
# regenerate does not silently claim the article is fresher than it is.
# ---------------------------------------------------------------------------
CAMPAIGN_PATH = "ja/campaign/aso-fukkou/index.html"
# The page now exists in four languages. Fields a reader sees - the headline,
# the campaign's name, the organiser - are keyed by language so each edition
# describes itself in its own words; the dates and the image are facts and stay
# shared. The campaign's @id does NOT vary: it is one real-world promotion.
CAMPAIGN_ARTICLE = {
    "headline": {
        "ja": "【阿蘇ふっこう割】阿蘇に泊まって支える！熊本応援キャンペーン｜鳴鳳堂",
        "en": "[Aso Fukko-wari] Stay in Aso and support Kumamoto | Meihodo",
        "zh-cn": "【阿苏复兴折扣】住在阿苏，支援熊本！熊本应援活动｜鸣凤堂",
        "zh-tw": "【阿蘇復興折扣】住在阿蘇，支援熊本！熊本應援活動｜鳴鳳堂",
    },
    "alternativeHeadline": {
        "ja": "鳴鳳堂は阿蘇ふっこう割（熊本応援キャンペーン）の対象宿泊施設です",
        "en": "Meihodo is a participating property in the Aso Fukko-wari (Support Kumamoto Campaign)",
        "zh-cn": "鸣凤堂是阿苏复兴折扣（熊本应援活动）的指定住宿设施",
        "zh-tw": "鳴鳳堂是阿蘇復興折扣（熊本應援活動）的指定住宿設施",
    },
    "datePublished": "2026-09-01",
    "dateModified": "2026-09-01",
    # The campaign banner was taken off the site (2026-10), so the article
    # falls back to the site-wide default rather than an image no page shows.
    "image": DEFAULT_IMAGE,
    "keywords": {
        "ja": [
            "阿蘇ふっこう割", "熊本応援キャンペーン", "阿蘇に泊まって支える", "阿蘇市",
            "鳴鳳堂", "Meihodo", "対象宿泊施設", "宿泊割引", "地域クーポン", "熊本県阿蘇市",
        ],
        "en": [
            "Aso Fukko-wari", "Support Kumamoto Campaign", "Stay in Aso and support Kumamoto",
            "Aso City", "Meihodo", "participating property", "accommodation discount",
            "local coupons", "Aso Kumamoto",
        ],
        "zh-cn": [
            "阿苏复兴折扣", "熊本应援活动", "住在阿苏支援熊本", "阿苏市", "鸣凤堂", "Meihodo",
            "指定住宿设施", "住宿折扣", "地区优惠券", "熊本县阿苏市",
        ],
        "zh-tw": [
            "阿蘇復興折扣", "熊本應援活動", "住在阿蘇支援熊本", "阿蘇市", "鳴鳳堂", "Meihodo",
            "指定住宿設施", "住宿折扣", "地區優惠券", "熊本縣阿蘇市",
        ],
    },
    # The campaign itself, as an entity the article is about. Its @id is
    # language-neutral like the other real-world entities in the graph.
    "campaign_name": {
        "ja": "阿蘇に泊まって支える！熊本応援キャンペーン（阿蘇ふっこう割）",
        "en": "Stay in Aso and support Kumamoto (Aso Fukko-wari)",
        "zh-cn": "住在阿苏，支援熊本！熊本应援活动（阿苏复兴折扣）",
        "zh-tw": "住在阿蘇，支援熊本！熊本應援活動（阿蘇復興折扣）",
    },
    "campaign_alt": {
        "ja": ["阿蘇ふっこう割", "熊本応援キャンペーン"],
        "en": ["Aso Fukko-wari", "Support Kumamoto Campaign"],
        "zh-cn": ["阿苏复兴折扣", "熊本应援活动"],
        "zh-tw": ["阿蘇復興折扣", "熊本應援活動"],
    },
    "campaign_start": "2026-09-07",
    "campaign_end": "2026-09-30",
    "organizer": {"ja": "阿蘇市", "en": "Aso City", "zh-cn": "阿苏市", "zh-tw": "阿蘇市"},
}

ID_CAMPAIGN = f"{BASE}/#aso-fukkou-campaign"


# ---------------------------------------------------------------------------
# The 阿蘇山・中岳 噴火警戒レベル引き下げ announcement.
#
# Same shape as the campaign entry above: a dated announcement gets an Article
# node on top of the usual WebPage. Every literal is readable on
# https://www.meihodo.com/ja/information/aso-nakadake-alert-level-2 itself -
# the announcing body, the date and time, the two alert levels and the road
# reopening are the facts that page states, and nothing here goes further than
# the page does. In particular nothing asserts that the volcano is safe or
# that activity has ended: 鳴鳳堂 is not the authority on that, and the page
# points at 阿蘇市公式ホームページ for the current situation.
#
# datePublished / dateModified are kept by hand, not stamped from the clock.
# ---------------------------------------------------------------------------
NEWS_ALERT_PATH = "ja/information/aso-nakadake-alert-level-2/index.html"
NEWS_ALERT_ARTICLE = {
    "headline": {
        "ja": "阿蘇山・中岳の噴火警戒レベルが「3」から「2」へ引き下げられました｜鳴鳳堂",
        "en": "Mount Aso Nakadake eruption alert level lowered from 3 to 2 | Meihodo",
        "zh-cn": "阿苏山中岳的喷发警戒等级由「3」下调至「2」｜鸣凤堂",
        "zh-tw": "阿蘇山中岳的噴發警戒等級由「3」下調至「2」｜鳴鳳堂",
    },
    "alternativeHeadline": {
        "ja": "福岡管区気象台が阿蘇山・中岳の噴火警戒レベルを2へ引き下げ、阿蘇山上広場までの通行が再開",
        "en": ("The Fukuoka Regional Headquarters lowered the Nakadake eruption alert level to 2, "
               "and access as far as Aso Sanjo Plaza has reopened"),
        "zh-cn": "福冈管区气象台将阿苏山中岳的喷发警戒等级下调至2，通往阿苏山上广场的道路恢复通行",
        "zh-tw": "福岡管區氣象台將阿蘇山中岳的噴發警戒等級下調至2，通往阿蘇山上廣場的道路恢復通行",
    },
    "datePublished": "2026-09-01",
    "dateModified": "2026-09-01",
    "keywords": {
        "ja": [
            "阿蘇山", "中岳", "噴火警戒レベル", "噴火警戒レベル2", "噴火警戒レベル引き下げ",
            "火口周辺規制", "阿蘇山上広場", "阿蘇観光", "阿蘇市", "鳴鳳堂",
        ],
        "en": [
            "Mount Aso", "Nakadake", "eruption alert level", "eruption alert level 2",
            "alert level lowered", "do not approach the crater", "Aso Sanjo Plaza",
            "Aso sightseeing", "Aso City", "Meihodo",
        ],
        "zh-cn": [
            "阿苏山", "中岳", "喷发警戒等级", "喷发警戒等级2", "喷发警戒等级下调",
            "限制靠近火山口", "阿苏山上广场", "阿苏观光", "阿苏市", "鸣凤堂",
        ],
        "zh-tw": [
            "阿蘇山", "中岳", "噴發警戒等級", "噴發警戒等級2", "噴發警戒等級下調",
            "限制靠近火山口", "阿蘇山上廣場", "阿蘇觀光", "阿蘇市", "鳴鳳堂",
        ],
    },
    # Category shown on the card in each /information/ index - kept here so the
    # JSON-LD articleSection and the visible label cannot drift apart.
    "section": {"ja": "その他", "en": "Other", "zh-cn": "其他", "zh-tw": "其他"},
}

# The volcano the article is about, as an entity of its own. Name and
# alternate names only: the article states no coordinates or boundaries, and a
# guessed geo box would be a fact the site does not publish.
ID_NAKADAKE = f"{BASE}/#aso-nakadake"


# ---------------------------------------------------------------------------
# 「九州ふっこう割の受付について」.
#
# The only fact this announcement states is about 鳴鳳堂's own website: it is
# not currently taking 九州ふっこう割 bookings, and regular bookings continue.
# It says nothing about the promotion itself - not that it has ended, not its
# dates, terms or organiser - so it gets no SaleEvent node and no NEWS_ENTITY
# entry in build_jsonld: the article is about 鳴鳳堂 alone.
#
# datePublished / dateModified are kept by hand, not stamped from the clock.
# ---------------------------------------------------------------------------
NEWS_KYUSHU_FUKKOWARI_PATH = "ja/information/kyushu-fukkowari-reservations/index.html"
NEWS_KYUSHU_FUKKOWARI_ARTICLE = {
    "headline": {
        "ja": "九州ふっこう割の受付について｜鳴鳳堂",
        "en": "Regarding Reservations with the Kyushu Fukko-wari Discount | Meihodo",
        "zh-cn": "关于“九州复兴折扣”预约受理的通知｜鸣凤堂",
        "zh-tw": "關於「九州復興折扣」預約受理的公告｜鳴鳳堂",
    },
    "alternativeHeadline": {
        "ja": "鳴鳳堂の公式ホームページでは現在、九州ふっこう割を利用した宿泊予約の受付を行っておりません（通常の宿泊予約は受付中）",
        "en": ("Reservations using the Kyushu Fukko-wari discount are currently not accepted "
               "through the Meihodo official website; regular reservations remain open"),
        "zh-cn": "鸣凤堂官方网站目前暂不受理使用“九州复兴折扣”的住宿预约（一般住宿预约照常受理）",
        "zh-tw": "鳴鳳堂官方網站目前暫不受理使用「九州復興折扣」的住宿預約（一般住宿預約照常受理）",
    },
    "datePublished": "2026-10-19",
    "dateModified": "2026-10-19",
    "keywords": {
        "ja": ["九州ふっこう割", "宿泊予約", "公式ホームページ", "予約受付", "阿蘇市", "鳴鳳堂"],
        "en": ["Kyushu Fukko-wari", "accommodation reservations", "official website",
               "Aso City", "Meihodo"],
        "zh-cn": ["九州复兴折扣", "九州ふっこう割", "住宿预约", "官方网站", "阿苏市", "鸣凤堂"],
        "zh-tw": ["九州復興折扣", "九州ふっこう割", "住宿預約", "官方網站", "阿蘇市", "鳴鳳堂"],
    },
    # Category shown on the card in each /information/ index.
    "section": {"ja": "お知らせ", "en": "News", "zh-cn": "通知", "zh-tw": "公告"},
}

# Every announcement under /information/<slug>/, keyed by the slug in the
# registry, so build_jsonld can look one up instead of hardcoding a single
# article.
NEWS_ARTICLES = {
    "aso-nakadake-alert-level-2": NEWS_ALERT_ARTICLE,
    "kyushu-fukkowari-reservations": NEWS_KYUSHU_FUKKOWARI_ARTICLE,
}


# ---------------------------------------------------------------------------
# Meta-description overrides.
#
# build_head_meta.py normally reads a page's own first substantial paragraph.
# Where an editor has written a better summary than the prose yields, it goes
# here - keyed by repo-relative path - so the value survives a regenerate
# instead of having to be re-typed into the generated block every run.
# ---------------------------------------------------------------------------
PAGE_DESCRIPTIONS = {
    # Section pages whose own lead line said nothing about where Meihodo is or
    # what a visitor can do there (2026-11 AEO pass). Each sentence restates
    # facts the page itself prints: the experience list and durations from
    # */experiences/ and the FAQ, the travel times from */access/, the site
    # area and building count from */about/.
    "ja/experiences/index.html": (
        "熊本県阿蘇市の鳴鳳堂でできる日本文化体験の一覧です。侍体験・弓道・剣道・居合道・空手などの武道体験と、"
        "茶道・華道・盆石・和太鼓・滝行などの伝統文化体験を一つの施設でご用意しています。"
        "所要時間は侍体験が約3時間、その他は約1時間。ご宿泊されない方も体験のみご予約いただけます。"
    ),
    "en/experiences/index.html": (
        "Japanese cultural experiences at Meihodo in Aso, Kumamoto: a samurai experience, kyudo (archery), "
        "kendo, iaido and karate, plus tea ceremony, ikebana, bonseki, taiko and takigyo, all on one "
        "estate. About 1 hour each (samurai about 3 hours). No overnight stay needed to book."
    ),
    "zh-cn/experiences/index.html": (
        "熊本县阿苏市鸣凤堂的日本文化体验一览。在同一设施内提供武士体验、弓道、剑道、居合道、空手道等武道体验，"
        "以及茶道、花道、盆石、和太鼓、瀑布修行等传统文化体验。武士体验约3小时，其他约1小时。"
        "不在鸣凤堂住宿的旅客，亦可仅预订体验。"
    ),
    "zh-tw/experiences/index.html": (
        "熊本縣阿蘇市鳴鳳堂的日本文化體驗一覽。在同一設施內提供侍體驗、弓道、劍道、居合道、空手道等武道體驗，"
        "以及茶道、華道、盆石、和太鼓、瀑布修行等傳統文化體驗。侍體驗約3小時，其他約1小時。"
        "不在鳴鳳堂住宿的旅客，亦可僅預約體驗。"
    ),
    "ja/about/index.html": (
        "鳴鳳堂は熊本県阿蘇市、阿蘇山麓にある敷地面積56,000平米・41棟の文化施設です。"
        "弓道・剣道・空手・居合道などの武道体験、茶道・華道・盆石・和太鼓などの文化体験を行い、"
        "一棟貸しの宿泊棟と料亭を備えています。"
    ),
    "en/about/index.html": (
        "Meihodo is a 56,000 m², 37-building cultural estate at the foot of Mount Aso in Aso, Kumamoto. "
        "It teaches kyudo, kendo, karate and iaido alongside tea ceremony, ikebana, bonseki and "
        "taiko, with whole-building lodging and a kaiseki restaurant on site."
    ),
    "zh-cn/about/index.html": (
        "鸣凤堂是位于熊本县阿苏市阿苏山麓、占地56,000平方米、由41栋建筑构成的文化设施。"
        "提供弓道、剑道、空手道、居合道等武道体验，以及茶道、花道、盆石、和太鼓等文化体验，"
        "并设有整栋包租的住宿与料亭。"
    ),
    "zh-tw/about/index.html": (
        "鳴鳳堂是位於熊本縣阿蘇市阿蘇山麓、佔地56,000平方公尺、由41棟建築構成的文化設施。"
        "提供弓道、劍道、空手道、居合道等武道體驗，以及茶道、華道、盆石、和太鼓等文化體驗，"
        "並設有一棟包棟住宿與料亭。"
    ),
    "ja/access/index.html": (
        "鳴鳳堂（熊本県阿蘇市永草1943-28）への交通アクセス。阿蘇くまもと空港から車で約40分、"
        "熊本市から車で約1時間。最寄り駅は市ノ川駅・阿蘇駅で、事前にご連絡いただければ駅まで送迎いたします。"
        "無料駐車スペースあり。"
    ),
    "en/access/index.html": (
        "Getting to Meihodo, 1943-28 Nagakusa, Aso, Kumamoto: about 40 minutes by car from Aso Kumamoto "
        "Airport and about 1 hour from Kumamoto City. The nearest stations are Ichinokawa and Aso; we can "
        "pick you up there if you contact us in advance. Free parking."
    ),
    "zh-cn/access/index.html": (
        "前往鸣凤堂（熊本县阿苏市永草1943-28）的交通指南。自阿苏熊本机场开车约40分钟，自熊本市开车约1小时。"
        "最近车站为市之川站与阿苏站，事先联系即可安排车站接送。设有免费停车位。"
    ),
    "zh-tw/access/index.html": (
        "前往鳴鳳堂（熊本縣阿蘇市永草1943-28）的交通方式。自阿蘇熊本機場開車約40分鐘，自熊本市開車約1小時。"
        "最近車站為市之川站與阿蘇站，事先聯絡即可安排車站接駁。設有免費停車位。"
    ),
    "ja/faq/index.html": (
        "熊本県阿蘇市の文化施設・鳴鳳堂へのよくある質問。体験のみのご利用、体験の所要時間・服装・雨の日の実施、"
        "英語対応、宿泊のチェックイン、食事とアレルギー、最寄り駅と送迎、撮影利用、キャンセルポリシーなどにお答えします。"
    ),
    "en/faq/index.html": (
        "Questions about Meihodo, a cultural estate in Aso, Kumamoto: experience-only visits, session length, "
        "what to wear, rainy days, English instruction, check-in, meals and allergies, the nearest station and "
        "pick-up, photography, and cancellations."
    ),
    "zh-cn/faq/index.html": (
        "关于熊本县阿苏市文化设施鸣凤堂的常见问题：仅预订体验、体验时长与服装、雨天是否举行、英语对应、"
        "住宿入住、餐饮与过敏、最近车站与接送、拍摄使用、取消政策等。"
    ),
    "zh-tw/faq/index.html": (
        "關於熊本縣阿蘇市文化設施鳴鳳堂的常見問題：僅預約體驗、體驗時長與服裝、雨天是否舉行、英語對應、"
        "住宿入住、餐飲與過敏、最近車站與接駁、拍攝使用、取消政策等。"
    ),
    # Stay pages (2026-10 brand concept): lead with Meihodo as a cultural
    # facility, then the room facts each page states (capacity and bath from
    # the room-details card), keeping 阿蘇 / 宿泊 / 日本文化体験 as plain words.
    "ja/accommodations/index.html": (
        '熊本県阿蘇市の鳴鳳堂は、日本文化の継承と体験を大切にする文化施設です。阿蘇の自然に囲まれた一棟貸しの宿泊棟で、弓道や茶道などの日本文化体験とともに、一般的なホテルとは異なる文化的な滞在をお過ごしいただけます。'
    ),
    "en/accommodations/index.html": (
        'Stay at Meihodo, a cultural estate in Aso, Kumamoto: whole-building lodging amid the nature of Aso, alongside Japanese cultural experiences — not a conventional hotel.'
    ),
    "zh-cn/accommodations/index.html": (
        '位于熊本县阿苏市的鸣凤堂，是致力于传承与体验日本文化的文化设施。在阿苏自然环抱的整栋包租住宿中，结合弓道、茶道等日本文化体验，度过一段不同于一般酒店的文化之旅。'
    ),
    "zh-tw/accommodations/index.html": (
        '位於熊本縣阿蘇市的鳴鳳堂，是致力於傳承與體驗日本文化的文化設施。在阿蘇自然環抱的一棟包棟住宿中，結合弓道、茶道等日本文化體驗，度過一段不同於一般飯店的文化之旅。'
    ),
    "ja/seiseisya/index.html": (
        '熊本県阿蘇市の文化施設・鳴鳳堂の一棟貸し宿泊棟「清静舎」。自然素材を用いた静かな空間に檜風呂を備え、最大4名様までご宿泊いただけます。日本文化体験とともに、阿蘇の自然に囲まれた静かな滞在をお楽しみください。'
    ),
    "en/seiseisya/index.html": (
        'Seiseisya, a whole-building stay at Meihodo, a cultural estate in Aso, Kumamoto: a quiet house of natural materials with a hinoki bath, for up to 4 guests.'
    ),
    "zh-cn/seiseisya/index.html": (
        '熊本县阿苏市文化设施鸣凤堂的整栋包租住宿「清静舍」。以天然材料打造的静谧空间，设有桧木浴池，最多可入住4位客人。在体验日本文化之余，享受阿苏自然环抱中的宁静时光。'
    ),
    "zh-tw/seiseisya/index.html": (
        '熊本縣阿蘇市文化設施鳴鳳堂的一棟包棟住宿「清静舎」。以天然素材打造的靜謐空間，設有檜木浴池，最多可入住4位旅客。在體驗日本文化之餘，享受阿蘇自然環抱下的寧靜時光。'
    ),
    "ja/geihinkan/index.html": (
        '熊本県阿蘇市の文化施設・鳴鳳堂の宿泊棟「迎賓館」。一棟貸しの双翼造りの邸宅で、片翼に露天風呂（温泉ではありません）を備え、最大8名様までご利用いただけます。日本文化体験とともに、阿蘇の自然に囲まれた静かな滞在をお楽しみください。'
    ),
    "en/geihinkan/index.html": (
        'Geihinkan, a two-wing residence rented whole at Meihodo, a cultural estate in Aso, Kumamoto. Open-air bath in the left wing (not a hot spring); up to 8 guests.'
    ),
    "zh-cn/geihinkan/index.html": (
        '熊本县阿苏市文化设施鸣凤堂的住宿「迎宾馆」。可整栋包租的双翼式宅邸，左翼设有露天浴池（非温泉），最多可入住8位客人。在体验日本文化之余，享受阿苏自然环抱中的宁静时光。'
    ),
    "zh-tw/geihinkan/index.html": (
        '熊本縣阿蘇市文化設施鳴鳳堂的住宿「迎賓館」。可整棟包棟的雙翼式宅邸，左翼設有露天浴池（非溫泉），最多可入住8位旅客。在體驗日本文化之餘，享受阿蘇自然環抱下的寧靜時光。'
    ),
    "ja/korokan/index.html": (
        '熊本県阿蘇市の文化施設・鳴鳳堂の一棟貸し宿泊棟「鴻臚館」。大きな檜風呂を備えた落ち着いた佇まいの一棟で、最大8名様までご宿泊いただけます。日本文化体験とともに、阿蘇の自然に囲まれた静かな滞在をお楽しみください。'
    ),
    "en/korokan/index.html": (
        'Kōrokan, a whole-building stay at Meihodo, a cultural estate in Aso, Kumamoto: a house of calm character with a large hinoki bath, for up to 8 guests.'
    ),
    "zh-cn/korokan/index.html": (
        '熊本县阿苏市文化设施鸣凤堂的整栋包租住宿「鸿胪馆」。设有大型桧木浴池、气质沉稳的独栋，最多可入住8位客人。在体验日本文化之余，享受阿苏自然环抱中的宁静时光。'
    ),
    "zh-tw/korokan/index.html": (
        '熊本縣阿蘇市文化設施鳴鳳堂的一棟包棟住宿「鴻臚館」。設有大型檜木浴池、氣質沉穩的獨棟，最多可入住8位旅客。在體驗日本文化之餘，享受阿蘇自然環抱下的寧靜時光。'
    ),
    "ja/bunshinkan/index.html": (
        '熊本県阿蘇市の文化施設・鳴鳳堂の一棟貸し宿泊棟「文心館」。和室とリビングを備えた、読書や瞑想に向く静かな一棟で、最大4名様までご宿泊いただけます。日本文化体験とともに、阿蘇の自然に囲まれた静かな滞在をお楽しみください。'
    ),
    "en/bunshinkan/index.html": (
        'Bunshinkan, a whole-building stay at Meihodo, a cultural estate in Aso, Kumamoto: a quiet house with a Japanese-style room, suited to reading and meditation, for up to 4 guests.'
    ),
    "zh-cn/bunshinkan/index.html": (
        '熊本县阿苏市文化设施鸣凤堂的整栋包租住宿「文心馆」。设有和室与起居室，适合阅读与冥想的静谧独栋，最多可入住4位客人。在体验日本文化之余，享受阿苏自然环抱中的宁静时光。'
    ),
    "zh-tw/bunshinkan/index.html": (
        '熊本縣阿蘇市文化設施鳴鳳堂的一棟包棟住宿「文心館」。設有和室與起居室，適合閱讀與冥想的靜謐獨棟，最多可入住4位旅客。在體驗日本文化之餘，享受阿蘇自然環抱下的寧靜時光。'
    ),
    "ja/edokan/index.html": (
        '熊本県阿蘇市の文化施設・鳴鳳堂の一棟貸し宿泊棟「江戸館」。江戸時代の台所を再現したキッチンや囲炉裏、実際にご利用いただける五右衛門風呂を備え、昔ながらの日本の暮らしの趣を残す一棟です。畳のリビングとベッドの洋室で、最大4名様までご宿泊いただけます。'
    ),
    "en/edokan/index.html": (
        'Edokan, a whole-building stay at Meihodo, a cultural estate in Aso, Kumamoto: an Edo-style kitchen, irori hearth and working Goemon bath keep the feel of traditional Japanese life. Up to 4 guests.'
    ),
    "zh-cn/edokan/index.html": (
        '熊本县阿苏市文化设施鸣凤堂的整栋包租住宿「江户馆」。设有再现江户时代灶房风貌的厨房、地炉与可实际使用的五右卫门浴，保留昔日日本生活的韵味；备有榻榻米起居室与配备床铺的西式房间，最多可入住4位客人。'
    ),
    "zh-tw/edokan/index.html": (
        '熊本縣阿蘇市文化設施鳴鳳堂的一棟包棟住宿「江戶館」。設有重現江戶時代灶房風貌的廚房、地爐與可實際使用的五右衛門浴，保留昔日日本生活的韻味；備有榻榻米起居室與設置床鋪的西式房間，最多可入住4位旅客。'
    ),
    "ja/hinokinoma/index.html": (
        '熊本県阿蘇市の文化施設・鳴鳳堂の一棟貸し宿泊棟「檜の間」。天然檜の香りと木目に包まれ、檜の内風呂と縁側を備えた、最大2名様の静かな一棟です。日本文化体験とともに、阿蘇の自然に囲まれた静かな滞在をお楽しみください。'
    ),
    "en/hinokinoma/index.html": (
        'Hinokinoma, a whole-building stay at Meihodo, a cultural estate in Aso, Kumamoto: hinoki fragrance and grain, an indoor hinoki bath and an engawa veranda, for up to 2 guests.'
    ),
    "zh-cn/hinokinoma/index.html": (
        '熊本县阿苏市文化设施鸣凤堂的整栋包租住宿「桧木和室」。天然桧木的清香与木纹环绕，设有桧木室内浴与缘侧，最多可入住2位客人。在体验日本文化之余，享受阿苏自然环抱中的宁静时光。'
    ),
    "zh-tw/hinokinoma/index.html": (
        '熊本縣阿蘇市文化設施鳴鳳堂的一棟包棟住宿「檜之間」。天然檜木的清香與木紋環繞，設有檜木室內浴池與緣側，最多可入住2位旅客。在體驗日本文化之餘，享受阿蘇自然環抱下的寧靜時光。'
    ),
    # things-to-do leads with the intent the page answers ("阿蘇 雨の日 観光",
    # "indoor activities in Aso") rather than with the brand, because that is
    # the sentence a search or answer engine has to match. Every fact after it
    # is one the page states: the four indoor experiences and their venues come
    # from the ttd-rainy section, and experience-only booking is stated on the
    # chado / kendo / karate / bonseki pages themselves.
    "ja/things-to-do/index.html": (
        "阿蘇で雨の日に楽しめる観光・室内アクティビティをお探しの方へ。熊本県阿蘇市の"
        "鳴鳳堂では、茶道（茶室 青蓮舎）、盆石（柔術堂）、剣道・空手（武道場）など、"
        "屋内で行う日本文化体験をご用意しています。ご宿泊されない方の体験のみのご予約も"
        "承っております。晴れの日・雨の日それぞれの過ごし方をご紹介します。"
    ),
    "en/things-to-do/index.html": (
        "Looking for things to do in Aso on a rainy day, or for indoor activities in "
        "Kumamoto? Meihodo, a cultural estate in Aso, holds tea ceremony (in the "
        "Seirensha tea house), bonseki (jujutsu hall) and kendo and karate (martial arts "
        "hall) indoors, so the weather need not change your plans. Experience-only "
        "bookings are welcome for visitors who are not staying overnight."
    ),
    "zh-cn/things-to-do/index.html": (
        "在阿苏寻找雨天也能享受的观光与室内活动？位于熊本县阿苏市的鸣凤堂，"
        "将茶道（茶室 青莲舍）、盆石（柔术堂）、剑道与空手道（武道场）安排在室内举行，"
        "即使遇上雨天也能照常安排行程。不住宿的旅客亦可仅预订文化体验。"
        "本页介绍晴天与雨天各自的度过方式。"
    ),
    "zh-tw/things-to-do/index.html": (
        "在阿蘇尋找雨天也能享受的觀光與室內活動？位於熊本縣阿蘇市的鳴鳳堂，"
        "將茶道（茶室 青蓮舍）、盆石（柔術堂）、劍道與空手道（武道場）安排在室內舉行，"
        "即使遇上雨天也能照常安排行程。不住宿的旅客亦可僅預約文化體驗。"
        "本頁介紹晴天與雨天各自的度過方式。"
    ),
    CAMPAIGN_PATH: (
        "熊本県阿蘇市の文化施設・鳴鳳堂は、阿蘇市が実施する"
        "「阿蘇に泊まって支える！熊本応援キャンペーン（阿蘇ふっこう割）」の"
        "対象宿泊施設です。2026年9月7日～9月30日の対象宿泊について、"
        "1名1泊あたり最大5,000円の宿泊割引と2,000円分の地域クーポンを"
        "ご利用いただけます。ご予約はメールまたはお電話での直接予約のみの受付です。"
    ),
    NEWS_KYUSHU_FUKKOWARI_PATH: (
        "鳴鳳堂の公式ホームページでは現在、九州ふっこう割を利用した宿泊予約の受付を"
        "行っておりません。通常の宿泊予約は引き続き受け付けております。"
        "熊本県阿蘇市の鳴鳳堂からのお知らせです。"
    ),
    "en/information/kyushu-fukkowari-reservations/index.html": (
        "Reservations using the Kyushu Fukko-wari discount are currently not being "
        "accepted through the Meihodo official website. Regular accommodation "
        "reservations continue to be accepted. An announcement from Meihodo in Aso, "
        "Kumamoto."
    ),
    "zh-cn/information/kyushu-fukkowari-reservations/index.html": (
        "鸣凤堂官方网站目前暂不受理使用“九州复兴折扣（九州ふっこう割）”的住宿预约。"
        "一般住宿预约仍照常受理。此为熊本县阿苏市鸣凤堂的通知。"
    ),
    "zh-tw/information/kyushu-fukkowari-reservations/index.html": (
        "鳴鳳堂官方網站目前暫不受理使用「九州復興折扣（九州ふっこう割）」的住宿預約。"
        "一般住宿預約仍照常受理。此為熊本縣阿蘇市鳴鳳堂的公告。"
    ),
    NEWS_ALERT_PATH: (
        "2026年9月1日16時00分、福岡管区気象台は阿蘇山・中岳の噴火警戒レベルを"
        "「3（入山規制）」から「2（火口周辺規制）」へ引き下げました。"
        "9月2日午前9時より阿蘇山上広場までの通行が再開されています。"
        "火口周辺では引き続き規制がありますので、阿蘇観光の際は最新の火山情報・"
        "交通情報をご確認ください。熊本県阿蘇市の鳴鳳堂からのお知らせです。"
    ),

    # The translated editions of the two announcements and of the news index.
    # Each is a rendering of the ja summary above it - same facts, same dates,
    # same figures - so the four language editions cannot drift apart.
    "en/information/index.html": (
        "The latest news from Meihodo in Aso, Kumamoto: announcements about stays, "
        "cultural experiences, the restaurant, events, campaigns and how the estate "
        "is operating."
    ),
    "zh-cn/information/index.html": (
        "熊本县阿苏市鸣凤堂的最新消息。您可在此确认住宿、文化体验、餐厅、活动、"
        "优惠企划与设施营运等相关通知。"
    ),
    "zh-tw/information/index.html": (
        "熊本縣阿蘇市鳴鳳堂的最新消息。您可在此確認住宿、文化體驗、餐廳、活動、"
        "優惠企劃與設施營運等相關通知。"
    ),
    "en/information/aso-nakadake-alert-level-2/index.html": (
        "At 16:00 on 1 September 2026 the Fukuoka Regional Headquarters of the Japan "
        "Meteorological Agency lowered the eruption alert level for Mount Aso's "
        "Nakadake from 3 (do not approach the volcano) to 2 (do not approach the "
        "crater). Access as far as Aso Sanjo Plaza reopened at 9:00 a.m. on "
        "2 September. Restrictions remain around the crater, so please check the "
        "latest volcanic and traffic information when travelling in Aso. An "
        "announcement from Meihodo in Aso, Kumamoto."
    ),
    "zh-cn/information/aso-nakadake-alert-level-2/index.html": (
        "2026年9月1日16时00分，福冈管区气象台将阿苏山中岳的喷发警戒等级由"
        "「3（限制入山）」下调至「2（限制靠近火山口）」。自9月2日上午9时起，"
        "通往阿苏山上广场的道路已恢复通行。火山口周边仍持续设有管制，"
        "前往阿苏观光时请确认最新的火山信息与交通信息。此为熊本县阿苏市鸣凤堂的通知。"
    ),
    "zh-tw/information/aso-nakadake-alert-level-2/index.html": (
        "2026年9月1日16時00分，福岡管區氣象台將阿蘇山中岳的噴發警戒等級由"
        "「3（限制入山）」下調至「2（限制靠近火山口）」。自9月2日上午9時起，"
        "通往阿蘇山上廣場的道路已恢復通行。火山口周邊仍持續設有管制，"
        "前往阿蘇觀光時請確認最新的火山資訊與交通資訊。此為熊本縣阿蘇市鳴鳳堂的通知。"
    ),
    "en/campaign/aso-fukkou/index.html": (
        "Meihodo, a cultural estate in Aso City, Kumamoto, is a participating property "
        "in the \u201cStay in Aso and support Kumamoto\u201d campaign (Aso Fukko-wari) run by "
        "Aso City. For qualifying stays from 7 to 30 September 2026, guests receive up "
        "to \u00a55,000 off per person per night plus \u00a52,000 in local coupons. Bookings are "
        "accepted only as direct bookings by email or phone."
    ),
    "zh-cn/campaign/aso-fukkou/index.html": (
        "熊本县阿苏市的文化设施鸣凤堂，是阿苏市推行的「住在阿苏，支援熊本！"
        "熊本应援活动（阿苏复兴折扣）」的指定住宿设施。2026年9月7日～9月30日的"
        "适用住宿，每人每晚最多可享5,000日元的住宿折扣与2,000日元的地区优惠券。"
        "预订仅受理通过电子邮件或电话的直接预订。"
    ),
    "zh-tw/campaign/aso-fukkou/index.html": (
        "熊本縣阿蘇市的文化設施鳴鳳堂，是阿蘇市推行的「住在阿蘇，支援熊本！"
        "熊本應援活動（阿蘇復興折扣）」的指定住宿設施。2026年9月7日～9月30日的"
        "適用住宿，每人每晚最多可享5,000日圓的住宿折扣與2,000日圓的地區優惠券。"
        "預約僅受理透過電子郵件或電話的直接預約。"
    ),
}


# ---------------------------------------------------------------------------
# The page registry.
#
# Every entry is (relative file path, canonical path). The canonical path is
# the URL that actually answers 200 on Vercel: cleanUrls strips ".html" and
# "/index.html", trailingSlash:false means no trailing slash. A canonical
# pointing at a trailing-slash URL would point at a 308, which is what the
# pre-existing tags did.
# ---------------------------------------------------------------------------
# 2026-12 redesign: location / things-to-do were retired (owner
# decision). vercel.json 301s their URLs to each language's top page.
SECTION_PAGES = (
    "about", "access", "accommodations", "experiences", "faq", "restaurant", "privacy", "plans", "contact", "company", "around",
)


def canonical_for(path: str) -> str:
    """Map a repo-relative file path to the URL Vercel serves it at."""
    p = path.replace("\\", "/")
    if p == "index.html":
        return f"{BASE}/"
    p = re.sub(r"/index\.html$", "", p)
    p = re.sub(r"\.html$", "", p)
    # A language root ("ja") is the same document as the site root, which is
    # the URL the brand publishes, so it consolidates there.
    return f"{BASE}/{p}"


class Page:
    """One HTML file plus everything the generators need to know about it."""

    __slots__ = ("path", "lang", "kind", "slug", "canonical", "in_sitemap", "crumbs")

    def __init__(self, path, lang, kind, slug, canonical, in_sitemap, crumbs):
        self.path = path
        self.lang = lang
        self.kind = kind
        self.slug = slug
        self.canonical = canonical
        self.in_sitemap = in_sitemap
        self.crumbs = crumbs

    def __repr__(self):
        return f"<Page {self.path} {self.kind}/{self.slug}>"


def _crumb(lang, *steps):
    """Build a breadcrumb trail. Each step is (label, canonical-url-or-None)."""
    trail = [(CRUMB["home"][lang], f"{BASE}/" if lang == "ja" else f"{BASE}/{lang}")]
    trail.extend(steps)
    return trail


def build_registry() -> list[Page]:
    pages: list[Page] = []

    # The Japanese top page lives at the repo root and is published at "/"
    # only. The old /ja/ duplicate was removed; vercel.json 301s /ja and /ja/
    # to "/". Japanese *sub* pages stay under /ja/... unchanged.
    pages.append(Page("index.html", "ja", "home", "home", f"{BASE}/", True, _crumb("ja")))

    for lang in LANGS:
        home = f"{BASE}/" if lang == "ja" else f"{BASE}/{lang}"
        if lang != "ja":
            pages.append(Page(f"{lang}/index.html", lang, "home", "home", home, True, _crumb(lang)))

        for sec in SECTION_PAGES:
            path = f"{lang}/{sec}/index.html"
            pages.append(Page(path, lang, sec, sec, canonical_for(path), True,
                              _crumb(lang, (CRUMB[sec][lang], canonical_for(path)))))

        # 2026-12-18 施設長の指示: 滝行(滝行部の活動)のページを本番へ。元は sample/takigyo-bu.html (scripts/site/takigyo_page.py)
        tk_path = f"{lang}/takigyo/index.html"
        pages.append(Page(tk_path, lang, "takigyo", "takigyo", canonical_for(tk_path), True,
                          _crumb(lang, (CRUMB["takigyo"][lang], canonical_for(tk_path)))))

        # 2026-12-14 施設長の指示: 「鳴鳳堂での一日」(旅のしおり)と過ごし方の3つのプランを本番へ
        day_path = f"{lang}/ichinichi/index.html"
        pages.append(Page(day_path, lang, "ichinichi", "ichinichi", canonical_for(day_path), True,
                          _crumb(lang, (CRUMB["ichinichi"][lang], canonical_for(day_path)))))
        for slug in ("yukkuri", "sukoshi", "jikkuri"):
            path = f"{lang}/ichinichi/{slug}/index.html"
            pages.append(Page(path, lang, "plan", slug, canonical_for(path), True,
                              _crumb(lang, (CRUMB["ichinichi"][lang], canonical_for(day_path)), (None, canonical_for(path)))))

        # The news index and the articles under it. Every language tree now
        # carries all three, so they go through the same loop as the rest and
        # alternates_for() finds a sibling in each language instead of
        # advertising ja alone.
        info_path = f"{lang}/information/index.html"
        pages.append(Page(
            info_path, lang, "information", "information",
            canonical_for(info_path), True,
            _crumb(lang, (CRUMB["information"][lang], canonical_for(info_path)))))

        news_path = f"{lang}/information/aso-nakadake-alert-level-2/index.html"
        pages.append(Page(
            news_path, lang, "news", "aso-nakadake-alert-level-2",
            canonical_for(news_path), True,
            _crumb(lang,
                   (CRUMB["information"][lang], canonical_for(info_path)),
                   (CRUMB["news-aso-nakadake-alert-level-2"][lang], canonical_for(news_path)))))

        # 「九州ふっこう割の受付について」, all four languages.
        kyushu_path = f"{lang}/information/kyushu-fukkowari-reservations/index.html"
        pages.append(Page(
            kyushu_path, lang, "news", "kyushu-fukkowari-reservations",
            canonical_for(kyushu_path), True,
            _crumb(lang,
                   (CRUMB["information"][lang], canonical_for(info_path)),
                   (CRUMB["news-kyushu-fukkowari-reservations"][lang],
                    canonical_for(kyushu_path)))))

        # The 阿蘇ふっこう割 announcement (/campaign/aso-fukkou/) was retired
        # after the campaign ended; vercel.json 301s it to the news index.

        for slug in EXPERIENCES:
            path = f"{lang}/experiences/{slug}/index.html"
            pages.append(Page(
                path, lang, "experience", slug, canonical_for(path), True,
                _crumb(lang,
                       (CRUMB["experiences"][lang], canonical_for(f"{lang}/experiences/index.html")),
                       (None, canonical_for(path)))))

        for slug in BUILDINGS:
            path = f"{lang}/{slug}/index.html"
            pages.append(Page(
                path, lang, "building", slug, canonical_for(path), True,
                _crumb(lang,
                       (CRUMB["accommodations"][lang], canonical_for(f"{lang}/accommodations/index.html")),
                       (BUILDING_NAMES[slug][lang], canonical_for(path)))))

        # Restaurant sub-pages, location/terms and the stay/geihinkan.html
        # duplicate were retired in the 2026-12 redesign; vercel.json 301s
        # them to the restaurant page, the top page and the geihinkan page.

    # zh-hans/restaurant.html and zh-hant/restaurant.html are retired: Vercel
    # 301s them to the zh-cn / zh-tw restaurant pages (vercel.json) and the files
    # are bare meta-refresh stubs for GitHub Pages, so they are not registered.

    return pages


def alternates_for(page: Page) -> dict[str, str]:
    """hreflang map for a page: language tag -> canonical URL in that language.

    Returns {} for pages that must not advertise alternates (duplicates).
    """
    if page.kind in ("duplicate", "legacy"):
        return {}
    out = {}
    for lang in LANGS:
        if page.kind == "home":
            url = f"{BASE}/" if lang == "ja" else f"{BASE}/{lang}"
        else:
            sibling = re.sub(r"^[a-z-]+/", f"{lang}/", page.path)
            if not (REPO / sibling).exists():
                continue
            url = canonical_for(sibling)
        out[HREFLANG[lang]] = url
    return out


# ---------------------------------------------------------------------------
# Korean (/ko/), added with the 2026-12 redesign. Every string restates what
# the ko pages print. Kept in one block so the four original language tables
# above stay readable; _add_ko() fills each table's "ko" key from here.
# ---------------------------------------------------------------------------
_KO = {
    "ADDRESS": {"street": "나가쿠사 1943-28", "locality": "아소시", "region": "구마모토현"},
    "BRAND": "메이호도",
    "ALT_NAMES": ["Meihodo", "鳴鳳堂"],
    "CITY": "아소시",
    "REGION": "구마모토현",
    "ACTIVITY_URL": ACTIVITY_URL["en"],
    "FACILITY_DESCRIPTION": (
        "구마모토현 아소시에 있는 부지 면적 56,000㎡, 41동의 문화 시설입니다. 사무라이 체험, 궁도·검도·가라테·이아이도 등 "
        "무도 체험, 다도·가도·본세키·와다이코 등 문화 체험과 폭포 수행을 하고 있으며, 독채 숙소와 요정이 있습니다."
    ),
    "AMENITIES": ["무도장", "궁도장", "다실(세이렌샤)", "주주쓰당", "다이코당", "폭포 수행장", "요정", "무료 주차장", "Wi-Fi"],
    "RESTAURANT_NAME": "요정 메이호도",
    "INDOOR_LIST_NAME": "비 오는 날에도 즐길 수 있는 메이호도의 실내 문화 체험",
    "INDOOR_LIST_DESCRIPTION": "메이호도 부지 안의 다실·무도장·주주쓰당 등 실내 시설에서 하는 일본 문화 체험입니다.",
    "EXPERIENCE_DESC_PREFIX": "구마모토현 아소시 문화 시설 메이호도의 {name}. ",
    "EXPERIENCE_DESC_FACTS": " 소요 시간 {duration}, 성인 {price}(세금 포함). ",
    "EXPERIENCE_ONLY": "숙박하지 않으셔도 체험만 예약하실 수 있습니다.",
    "EXPERIENCE_ONLY_DESC": "숙박하지 않으셔도 체험만 예약하실 수 있습니다.",
    "EXPERIENCE_VENUE_NOTE": '체험 장소는 메이호도(구마모토현 아소시 나가쿠사 1943-28)입니다. 오시는 길은 <a href="/ko/access/">오시는 길</a>을 보세요.',
    "BOOKING_LABEL": "숙박 예약",
    "ACTIVITY_LABEL": "체험 예약",
    "BUILDING_NAMES": {"geihinkan": "게이힌칸", "korokan": "고로칸", "edokan": "에도칸", "bunshinkan": "분신칸",
                       "seiseisya": "세이세이샤", "hinokinoma": "히노키노마"},
    "INDOOR_VENUES": {"budojo": "무도장", "seirensha": "다실 세이렌샤", "daikodo": "주주쓰당"},
    "CRUMB": {"home": "홈", "about": "소개", "access": "오시는 길", "accommodations": "숙소", "experiences": "체험",
              "location": "촬영", "faq": "자주 묻는 질문", "privacy": "개인정보 처리방침", "plans": "숙박 플랜", "contact": "문의", "company": "회사 개요", "ichinichi": "메이호도에서의 하루", "takigyo": "폭포 수행", "around": "주변 정보", "things-to-do": "즐기는 법", "restaurant": "요정 메이호도",
              "campaign-aso-fukkou": "아소 부흥 할인", "information": "공지사항",
              "news-aso-nakadake-alert-level-2": "아소산 나카다케 분화 경계 레벨 하향에 대하여",
              "news-kyushu-fukkowari-reservations": "규슈 부흥 할인 접수에 대하여"},
}


def _add_ko() -> None:
    g = globals()
    for name, val in _KO.items():
        table = g.get(name)
        if not isinstance(table, dict):
            continue
        if name in ("BUILDING_NAMES", "INDOOR_VENUES", "CRUMB"):
            for key, ko in val.items():
                if key in table:
                    table[key]["ko"] = ko
        else:
            table["ko"] = val
    for name, table in list(g.items()):
        # Any other per-language table falls back to English rather than
        # raising, so a new key is never silently Japanese on a ko page.
        if isinstance(table, dict) and "zh-tw" in table and "en" in table and "ko" not in table:
            table["ko"] = table["en"]
        if isinstance(table, dict):
            for sub in table.values():
                if isinstance(sub, dict) and "zh-tw" in sub and "en" in sub and "ko" not in sub:
                    sub["ko"] = sub["en"]

_KO_DESC = {
    "experiences/index.html": "구마모토현 아소시 메이호도에서 할 수 있는 일본 문화 체험 목록입니다. 사무라이 체험, 궁도·검도·이아이도·가라테 등 무도 체험과 다도·가도·본세키·와다이코·폭포 수행 등 전통 문화 체험이 있습니다. 사무라이 체험은 약 3시간, 그 밖의 체험은 약 1시간입니다. 숙박하지 않으셔도 체험만 예약하실 수 있습니다.",
    "access/index.html": "메이호도(구마모토현 아소시 나가쿠사 1943-28)로 오시는 길입니다. 아소 구마모토 공항에서 차로 약 40분, 구마모토 시내에서 약 1시간. 가까운 역은 이치노카와역과 아소역이며, 미리 연락 주시면 역까지 무료로 송영해 드립니다. 무료 주차장이 있습니다.",
    "faq/index.html": "구마모토현 아소시의 문화 시설 메이호도에 관한 자주 묻는 질문입니다. 체험만 이용, 체험 시간, 복장, 비 오는 날, 영어 안내, 체크인, 식사와 알레르기, 가까운 역과 송영, 촬영, 취소에 대해 안내합니다.",
    "accommodations/index.html": "구마모토현 아소시 문화 시설 메이호도의 숙소입니다. 아소의 자연에 둘러싸인 일본 건축의 독채 숙소 중에서 고르실 수 있습니다.",
    "seiseisya/index.html": "구마모토현 아소시 메이호도의 독채 숙소 세이세이샤. 자연 소재로 지은 조용한 공간에 둥근 창과 히노키 욕조가 있으며, 최대 4명까지 묵으실 수 있습니다.",
    "geihinkan/index.html": "구마모토현 아소시 메이호도의 독채 숙소 게이힌칸. 양 날개 구조의 저택으로 왼쪽 날개에 노천탕이 있습니다(온천이 아닙니다). 최대 8명까지 묵으실 수 있습니다.",
    "korokan/index.html": "구마모토현 아소시 메이호도의 독채 숙소 고로칸. 큰 히노키 욕조가 있는 차분한 분위기의 독채로, 최대 8명까지 묵으실 수 있습니다.",
    "bunshinkan/index.html": "구마모토현 아소시 메이호도의 독채 숙소 분신칸. 다다미방과 거실이 있는 조용한 독채로, 최대 4명까지 묵으실 수 있습니다.",
    "edokan/index.html": "구마모토현 아소시 메이호도의 독채 숙소 에도칸. 에도 시대 부엌을 재현한 주방과 이로리, 실제로 쓸 수 있는 고에몬부로가 있습니다. 최대 4명까지 묵으실 수 있습니다.",
    "hinokinoma/index.html": "구마모토현 아소시 메이호도의 독채 숙소 히노키노마. 천연 히노키의 향과 나뭇결에 둘러싸여, 히노키 실내탕과 툇마루가 있습니다. 최대 2명까지 묵으실 수 있습니다.",
    "information/index.html": "구마모토현 아소시 메이호도의 공지사항입니다. 숙박, 문화 체험, 요정, 운영에 관한 소식을 알려 드립니다.",
    "information/kyushu-fukkowari-reservations/index.html": "현재 메이호도 공식 홈페이지에서는 규슈 부흥 할인을 이용한 숙박 예약을 받고 있지 않습니다. 일반 숙박 예약은 계속 받고 있습니다.",
    "information/aso-nakadake-alert-level-2/index.html": "2026년 9월 1일 16시, 후쿠오카 관구 기상대가 아소산 나카다케의 분화 경계 레벨을 3(입산 규제)에서 2(화구 주변 규제)로 낮췄습니다. 9월 2일 오전 9시부터 아소산 정상 광장까지 통행이 재개되었습니다. 화구 주변에는 계속 규제가 있으니 최신 정보를 확인해 주세요.",
}
_RESTAURANT_DESC = {
    "ja": "熊本県阿蘇市の鳴鳳堂にある料亭 鳴鳳堂。四季の食材を生かした割烹料理と鮨のおまかせコース、和朝食をご用意しています。すべてのコースは完全予約制です。",
    "en": "Ryotei Meihodo at Meihodo in Aso, Kumamoto: omakase courses of kappo cuisine and sushi made with seasonal ingredients, and a Japanese breakfast. All courses are by reservation only.",
    "zh-cn": "熊本县阿苏市鸣凤堂内的料亭 鸣凤堂。提供使用四季食材的割烹料理与寿司主厨套餐，以及日式早餐。所有套餐均为完全预约制。",
    "zh-tw": "熊本縣阿蘇市鳴鳳堂內的料亭 鳴鳳堂。提供使用四季食材的割烹料理與壽司主廚套餐，以及日式早餐。所有套餐均為完全預約制。",
    "ko": "구마모토현 아소시 메이호도의 요정 메이호도. 사계절 식재료를 살린 갓포 요리와 스시 오마카세 코스, 일본식 조식을 준비합니다. 모든 코스는 완전 예약제입니다.",
}
_ABOUT_DESC = {
    "ja": "鳴鳳堂は熊本県阿蘇市にある、敷地面積56,000平米・41棟からなる文化施設です。武道場、弓道場、大太鼓、茶室の青蓮舎、柔術堂、お滝場、鼓楼など、敷地内の施設をご紹介します。",
    "en": "Meihodo is a cultural centre of 41 buildings on 56,000 m² of grounds in Aso City, Kumamoto. This page introduces the martial arts hall, kyudo range, great taiko drum, tea house Seirensha, jujutsu hall, waterfall and drum tower.",
    "zh-cn": "鸣凤堂是位于熊本县阿苏市、占地面积56,000平方米、由41栋建筑组成的文化设施。本页介绍武道场、弓道场、大太鼓、茶室青莲舍、柔术堂、瀑布修行场、鼓楼等园区内的设施。",
    "zh-tw": "鳴鳳堂是位於熊本縣阿蘇市、佔地面積56,000平方米、由41棟建築組成的文化設施。本頁介紹武道場、弓道場、大太鼓、茶室青蓮舍、柔術堂、瀑布修行場、鼓樓等園區內的設施。",
    "ko": "메이호도는 구마모토현 아소시에 있는 부지 면적 56,000㎡, 41동의 문화 시설입니다. 무도장, 궁도장, 대북, 다실 세이렌샤, 주주쓰당, 폭포 수행장, 고루 등 부지 안의 시설을 소개합니다.",
}
_PRIVACY_DESC = {
    'ja': '株式会社鳴鳳堂（熊本県阿蘇市）のプライバシーポリシーです。ご予約・ご宿泊・体験・お問い合わせの際に取得する個人情報の内容、利用の目的、第三者への提供、開示や訂正のご請求の窓口を記載しています。',
    'en': 'Privacy policy of Meihodo Co., Ltd. in Aso, Kumamoto: the personal information we collect for bookings, stays, experiences and enquiries, how it is used, sharing with third parties, and where to send requests.',
    'zh-cn': '株式会社鸣凤堂（熊本县阿苏市）的隐私政策。说明在预约、住宿、体验及咨询时收集的个人信息、使用目的、向第三方提供的情形，以及查询与更正的联系窗口。',
    'zh-tw': '株式會社鳴鳳堂（熊本縣阿蘇市）的隱私權政策。說明在預約、住宿、體驗及洽詢時蒐集的個人資料、利用目的、提供給第三方的情形，以及查詢與更正的聯絡窗口。',
    'ko': '주식회사 메이호도(구마모토현 아소시)의 개인정보 처리방침입니다. 예약, 숙박, 체험, 문의 시 수집하는 개인정보의 내용, 이용 목적, 제3자 제공, 열람 및 정정 요청 창구를 안내합니다.',
}
for _l, _v in _PRIVACY_DESC.items():
    PAGE_DESCRIPTIONS[_l + "/privacy/index.html"] = _v
_PLANS_DESC = {
    'ja': '鳴鳳堂（熊本県阿蘇市）のご宿泊プランの一覧です。鮨割烹コースまたは割烹コースの夕食付き、和朝食付き、お食事なしの5つのプランから選び、6棟の一棟貸しの宿泊棟ごとに空室と料金を確認して予約できます。',
    'en': 'Stay plans at Meihodo in Aso, Kumamoto: five plans with a sushi kappo or kappo dinner, a Japanese breakfast, or no meals. Choose one of six private buildings and check availability and price to book.',
    'zh-cn': '鸣凤堂（熊本县阿苏市）的住宿方案一览。可从含寿司割烹或割烹晚餐、含日式早餐、不含餐的5个方案中选择，并按6栋包栋住宿分别查看空房与价格后预约。',
    'zh-tw': '鳴鳳堂（熊本縣阿蘇市）的住宿方案一覽。可從含壽司割烹或割烹晚餐、含日式早餐、不含餐的5個方案中選擇，並依6棟包棟住宿分別查看空房與價格後預約。',
    'ko': '메이호도(구마모토현 아소시)의 숙박 플랜 목록입니다. 스시 갓포 또는 갓포 코스 석식 포함, 일본식 조식 포함, 식사 없음의 5개 플랜 중에서 선택하고, 독채 6동별로 빈 객실과 요금을 확인해 예약할 수 있습니다.',
}
# 2026-12-14 「鳴鳳堂での一日」と3つのプラン
_ICHI_DESC = {
    'ja': ('鳴鳳堂（熊本県阿蘇市）での一泊二日の過ごし方の例と、旅のしおりづくり。日にちと人数、お泊まりの棟、お食事、体験を選ぶと、予定表と料金の目安ができ、そのままご予約のリクエストを送れます。',
           {'yukkuri': '阿蘇を巡る一泊二日。鳴鳳堂に泊まり、阿蘇の景色をめぐる過ごし方の例です。', 'sukoshi': '道に触れる一泊二日。宿とお食事に、体験をひとつ加える過ごし方の例です。', 'jikkuri': '道に浸る一泊二日。到着した日から体験を重ねる過ごし方の例です。'}),
    'en': ('Sample one-night stays at Meihodo in Aso, Kumamoto, and a trip planner. Choose your dates, party size, building, meals and experiences to get a schedule and price estimate, then send a booking request.',
           {'yukkuri': 'Touring Aso: a sample one-night stay at Meihodo with time to see the Aso landscape.', 'sukoshi': 'A Taste of the Way: a sample one-night stay with lodging, meals and one experience.', 'jikkuri': 'Immersed in the Way: a sample one-night stay with experiences from the day you arrive.'}),
    'zh-cn': ('鸣凤堂（熊本县阿苏市）一晚两天的度过方式示例与旅行手册制作。选择日期、人数、住宿栋、餐食和体验，即可生成行程表和参考价格，并可直接发送预约请求。',
           {'yukkuri': '游览阿苏的一晚两天：入住鸣凤堂，游览阿苏风景的度过方式示例。', 'sukoshi': '初识“道”的一晚两天：住宿与餐食，再加一项体验的度过方式示例。', 'jikkuri': '沉浸于“道”的一晚两天：从抵达当天开始体验的度过方式示例。'}),
    'zh-tw': ('鳴鳳堂（熊本縣阿蘇市）一晚兩天的度過方式範例與旅行手冊製作。選擇日期、人數、住宿棟、餐食和體驗，即可產生行程表和參考價格，並可直接送出預約請求。',
           {'yukkuri': '遊覽阿蘇的一晚兩天：入住鳴鳳堂，遊覽阿蘇風景的度過方式範例。', 'sukoshi': '初識「道」的一晚兩天：住宿與餐食，再加一項體驗的度過方式範例。', 'jikkuri': '沉浸於「道」的一晚兩天：從抵達當天開始體驗的度過方式範例。'}),
    'ko': ('메이호도(구마모토현 아소시)에서 1박 2일을 보내는 방법의 예와 여행 일정표 만들기. 날짜와 인원, 묵을 동, 식사, 체험을 고르면 일정표와 예상 요금이 나오고, 그대로 예약 요청을 보낼 수 있습니다.',
           {'yukkuri': '아소 둘러보기 1박 2일. 메이호도에 묵으며 아소의 풍경을 둘러보는 방법의 예입니다.', 'sukoshi': '도(道)를 접하다 1박 2일. 숙소와 식사에 체험을 하나 더하는 방법의 예입니다.', 'jikkuri': '도(道)에 잠기다 1박 2일. 도착한 날부터 체험을 이어가는 방법의 예입니다.'}),
}
# 2026-12-18 滝行のページ
for _l, _d in {'ja': '鳴鳳堂の敷地の中のお滝場で、毎週金曜日の朝6時半から行っている滝行。指導は滝行歴45年の仲村竜一先生。ご宿泊のお客様は、金曜日の朝の滝行に無料でご参加いただけます。', 'en': 'Takigyo at the waterfall on the Meihodo grounds in Aso, every Friday from 6:30 a.m. Led by Nakamura Ryuichi-sensei, who has practised takigyo for 45 years. Guests staying with us can join the Friday morning session free of charge.', 'zh-cn': '在阿苏鸣凤堂园区内的瀑布场，每周五早上6点半起进行瀑布修行。由瀑布修行45年的仲村竜一老师指导。住宿的客人可免费参加周五早上的场次。', 'zh-tw': '在阿蘇鳴鳳堂園區內的瀑布場，每週五早上6點半起進行瀑布修行。由瀑布修行45年的仲村竜一老師指導。住宿的客人可免費參加週五早上的場次。', 'ko': '아소 메이호도 부지 안의 폭포 수행장에서 매주 금요일 아침 6시 30분부터 폭포 수행을 하고 있습니다. 지도는 폭포 수행 45년의 나카무라 류이치 선생님. 숙박하시는 분은 금요일 아침 회차에 무료로 참가하실 수 있습니다.'}.items():
    PAGE_DESCRIPTIONS[_l + "/takigyo/index.html"] = _d
for _l, (_d, _ps) in _ICHI_DESC.items():
    PAGE_DESCRIPTIONS[_l + "/ichinichi/index.html"] = _d
    for _k, _v in _ps.items():
        PAGE_DESCRIPTIONS[_l + f"/ichinichi/{_k}/index.html"] = _v
for _l, _v in _PLANS_DESC.items():
    PAGE_DESCRIPTIONS[_l + "/plans/index.html"] = _v
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "site"))
import extra as _EXTRA
for _l, _v in _EXTRA.T.items():
    PAGE_DESCRIPTIONS[_l + "/contact/index.html"] = _v["desc"]
    PAGE_DESCRIPTIONS[_l + "/company/index.html"] = _v["co_desc"]
import near as _NEAR
for _l, _v in _NEAR.T.items():
    PAGE_DESCRIPTIONS[_l + "/around/index.html"] = _v["desc"]
for _l, _v in _ABOUT_DESC.items():
    PAGE_DESCRIPTIONS[_l + "/about/index.html"] = _v
for _l, _v in _RESTAURANT_DESC.items():
    PAGE_DESCRIPTIONS[_l + "/restaurant/index.html"] = _v
for _k, _v in _KO_DESC.items():
    PAGE_DESCRIPTIONS["ko/" + _k] = _v
NEWS_ALERT_ARTICLE["headline"]["ko"] = "아소산 나카다케의 분화 경계 레벨이 「3」에서 「2」로 낮아졌습니다｜메이호도"
NEWS_ALERT_ARTICLE["alternativeHeadline"]["ko"] = "후쿠오카 관구 기상대가 아소산 나카다케의 분화 경계 레벨을 2로 낮추고, 아소산 정상 광장까지 통행이 재개되었습니다"
NEWS_ALERT_ARTICLE["keywords"]["ko"] = ["아소산", "나카다케", "분화 경계 레벨", "아소 관광", "아소시", "메이호도"]
NEWS_ALERT_ARTICLE["section"]["ko"] = "기타"
NEWS_KYUSHU_FUKKOWARI_ARTICLE["headline"]["ko"] = "규슈 부흥 할인 접수에 대하여｜메이호도"
NEWS_KYUSHU_FUKKOWARI_ARTICLE["alternativeHeadline"]["ko"] = "메이호도 공식 홈페이지에서는 현재 규슈 부흥 할인을 이용한 숙박 예약을 받고 있지 않습니다(일반 숙박 예약은 계속 받습니다)"
NEWS_KYUSHU_FUKKOWARI_ARTICLE["keywords"]["ko"] = ["규슈 부흥 할인", "九州ふっこう割", "숙박 예약", "공식 홈페이지", "아소시", "메이호도"]
NEWS_KYUSHU_FUKKOWARI_ARTICLE["section"]["ko"] = "공지"


_add_ko()


if __name__ == "__main__":
    reg = build_registry()
    missing = [p.path for p in reg if not (REPO / p.path).exists()]
    print(f"{len(reg)} pages registered, {len(missing)} missing")
    for m in missing:
        print("  MISSING", m)
