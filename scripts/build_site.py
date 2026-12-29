#!/usr/bin/env python3
"""Generate the 8 language landing pages, sitemap, and llms.txt."""
from __future__ import annotations

import json
from pathlib import Path

from analytics import GA_SNIPPET, VERIFICATION

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://cholog.yodams.com"
APP_STORE = "https://apps.apple.com/app/id6853110525"
PLAY = "https://play.google.com/store/apps/details?id=app.cholog.diary"
EMAIL = "info@yodams.com"

LANGS = [
    {"code": "ko", "html": "ko", "path": "/", "hreflang": "ko", "og": "ko_KR", "dir": ""},
    {"code": "en", "html": "en", "path": "/en/", "hreflang": "en", "og": "en_US", "dir": "en"},
    {"code": "ja", "html": "ja", "path": "/ja/", "hreflang": "ja", "og": "ja_JP", "dir": "ja"},
    {"code": "de", "html": "de", "path": "/de/", "hreflang": "de", "og": "de_DE", "dir": "de"},
    {"code": "fr", "html": "fr", "path": "/fr/", "hreflang": "fr", "og": "fr_FR", "dir": "fr"},
    {"code": "es", "html": "es", "path": "/es/", "hreflang": "es", "og": "es_ES", "dir": "es"},
    {"code": "zh", "html": "zh-Hant", "path": "/zh-hant/", "hreflang": "zh-Hant", "og": "zh_TW", "dir": "zh-hant"},
    {"code": "pt", "html": "pt-BR", "path": "/pt/", "hreflang": "pt", "og": "pt_BR", "dir": "pt"},
]

APPLE_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M16.4 12.7c0-2.3 1.9-3.4 2-3.5-1.1-1.6-2.8-1.8-3.4-1.8-1.4-.1-2.8.9-3.5.9-.7 0-1.8-.8-3-.8-1.5 0-3 .9-3.8 2.3-1.6 2.8-.4 7 1.2 9.3.8 1.1 1.7 2.4 2.9 2.3 1.2 0 1.6-.7 3-.7s1.8.7 3 .7c1.3 0 2.1-1.1 2.8-2.3.9-1.3 1.3-2.6 1.3-2.6 0 0-2.5-1-2.5-3.8zM14.1 5.9c.6-.8 1.1-1.9 1-3-.9 0-2.1.6-2.7 1.4-.6.7-1.1 1.8-1 2.9 1 .1 2.1-.5 2.7-1.3z"/></svg>'
PLAY_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 3.5v17c0 .5.3.9.7 1.1L14.6 12 4.7 2.4C4.3 2.6 4 3 4 3.5z" fill="#34C77B"/><path d="M17.8 8.9 14.6 12l3.2 3.1 3-1.7c1-.6 1-1.9 0-2.5l-3-1.7z" fill="#F5C542"/><path d="M4.7 2.4 14.6 12l3.2-3.1L6.6 1.9c-.7-.4-1.4-.2-1.9.5z" fill="#E5534B"/><path d="m4.7 21.6 9.9-9.6 3.2 3.1-11.2 7c-.7.4-1.4.2-1.9-.5z" fill="#4C8DF6"/></svg>'


def esc(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


# Copy is written as everyday search language. No competitor trademarks.
T = {}

T["ko"] = {
    "native": "한국어",
    "brand": "초록",
    "brand_full": "초록 (Cholog)",
    "title": "1초 영상 일기 앱 초록 | 하루 1초 브이로그, 매일 1초 기록",
    "description": "초록은 1초 영상 일기 앱입니다. 사진이나 영상에서 하루 1초를 골라 기록하고, 한 달이나 1년치를 합쳐 아기 성장 영상, 강아지 일상 기록, 타임랩스 일기를 만들 수 있습니다.",
    "og_alt": "초록 앱의 사진 캘린더 화면과 하루 1초 영상 일기 소개",
    "skip": "본문으로 건너뛰기",
    "nav_label": "주요 메뉴",
    "menu_label": "메뉴",
    "nav": [("기능", "#features"), ("요금", "#pricing"), ("질문", "#faq"), ("지원", "/support.html")],
    "lang_label": "언어",
    "h1": "하루 1초 영상 일기 앱 초록",
    "lead": "사진이나 영상에서 1초를 골라 매일 남기고, 모은 기록을 한 편의 필름으로 합칩니다.",
    "store_apple_small": "다운로드",
    "store_apple": "App Store",
    "store_play_small": "다운로드",
    "store_play": "Google Play",
    "hero_caption": "기록한 날이 썸네일로 채워진 초록 캘린더 화면",
    "hero_alt": "초록 앱 캘린더. 날짜마다 사진 썸네일이 있고 연속 기록 일수가 표시됩니다.",
    "how_h2": "매일 1초 기록은 이렇게 합니다",
    "steps": [
        ("오늘의 1초 고르기", "갤러리에서 사진이나 영상을 골라 1초 구간을 정하거나, 카메라로 1초를 바로 촬영합니다."),
        ("캘린더에 쌓기", "기록한 날이 썸네일로 달력에 채워집니다. 놓친 지난 날짜도 나중에 채울 수 있습니다."),
        ("동영상으로 합치기", "이번 달, 올해, 또는 직접 고른 기간의 클립을 이어 한 편의 필름으로 만듭니다."),
    ],
    "features_h2": "영상 일기 앱에서 쓰는 기능",
    "features_lead": "짧은 메모, 캘린더, 알림, 홈 화면 위젯까지 매일 기록을 이어 가는 데 필요한 기능을 담았습니다.",
    "features": [
        {
            "h3": "사진과 영상에서 1초 고르기",
            "p": "카메라로 1초를 촬영하거나, 이미 찍어 둔 사진과 동영상에서 기억에 남는 1초를 고릅니다. 짧은 메모도 함께 남길 수 있습니다.",
            "items": ["하루 1클립 기록(무료)", "사진과 동영상 모두 사용", "짧은 메모 작성"],
            "shot": "record",
            "alt": "초록 앱에서 오늘의 1초를 촬영하거나 앨범에서 고르는 기록 화면",
            "caption": "카메라 촬영 또는 앨범에서 1초 선택",
        },
        {
            "h3": "썸네일 캘린더와 연속 기록",
            "p": "기록한 날이 달력에 사진으로 보입니다. 연속 기록 일수로 습관을 이어 가고, 빠진 날짜는 나중에 채웁니다.",
            "items": ["날짜별 썸네일", "연속 기록 일수", "지난 날짜 채우기"],
            "shot": "calendar",
            "alt": "초록 앱의 월간 캘린더. 기록한 날에 사진 썸네일이 있습니다.",
            "caption": "한눈에 보는 사진 캘린더",
        },
        {
            "h3": "동영상 합치기로 필름 만들기",
            "p": "한 달, 1년, 직접 고른 기간의 1초 클립을 이어 붙입니다. 메모 자막과 날짜 스탬프를 넣고 저장하거나 공유할 수 있습니다.",
            "items": ["월, 연, 직접 선택 기간", "메모 자막과 날짜 스탬프", "저장과 공유"],
            "shot": "compile",
            "alt": "초록 앱 합치기 화면. 이번 달 클립을 이어 필름을 만드는 모습입니다.",
            "caption": "기간을 골라 한 편의 필름으로 합치기",
        },
        {
            "h3": "완성한 필름 다시 보기",
            "p": "합친 필름은 보관함에 모입니다. 월별, 연별 기록을 다시 보고 저장하거나 공유할 수 있습니다.",
            "items": ["완성한 필름 목록", "다시 재생", "저장과 공유"],
            "shot": "library",
            "alt": "초록 앱 필름 보관함. 월별로 합친 영상이 목록으로 보입니다.",
            "caption": "합친 필름을 보관함에서 다시 보기",
        },
    ],
    "uses_h2": "이런 기록에 많이 씁니다",
    "uses": [
        ("아기 성장 영상 만들기", "매일 달라지는 아이 모습을 1초씩 모아 성장 영상으로 만듭니다."),
        ("강아지 일상 기록 앱으로 쓰기", "강아지나 고양이의 하루를 캘린더에 남기고, 나중에 한 편으로 이어 봅니다."),
        ("하루 1초 브이로그와 여행 기록", "여행, 커플 기념일, 운동처럼 매일 조금씩 달라지는 하루를 짧게 남깁니다."),
        ("타임랩스 일기", "긴 글을 쓰지 않아도 사진과 짧은 메모로 매일 1초 기록을 이어 갈 수 있습니다."),
    ],
    "pricing_h2": "무료와 초록 Pro 요금",
    "pricing_lead": "무료로 매일 1초를 기록하고 필름으로 합칠 수 있습니다. 프로젝트를 나누거나 클립을 더 쓰고 싶으면 Pro를 선택합니다.",
    "th_feature": "기능",
    "th_free": "무료",
    "th_pro": "초록 Pro",
    "rows": [
        ("하루 클립", "1개", "여러 개"),
        ("프로젝트", "기본 기록", "여러 프로젝트"),
        ("클립 길이", "1초", "0.5초에서 3초"),
        ("내보내기", "필름 합치기, 저장, 공유", "4K 내보내기, 워터마크 없음"),
        ("백업", "ZIP 백업 파일 내보내기", "iCloud, Google Drive 백업"),
        ("광고", "배너 광고, 합친 뒤 전면 광고", "광고 없음"),
    ],
    "plans": [
        ("Pro 월간", "₩3,900", "매월 결제"),
        ("Pro 연간", "₩24,000", "월 약 ₩2,000"),
        ("Pro 평생", "₩49,000", "한 번 결제"),
    ],
    "price_note": "미국 스토어 가격은 $3.99, $24.99, $49.99입니다. 국가와 세금에 따라 스토어 표시 금액이 달라질 수 있습니다.",
    "privacy_h2": "기록은 기기에 저장됩니다",
    "privacy_items": [
        "사진, 영상, 메모는 기본적으로 사용자 기기에 저장됩니다.",
        "무료로 ZIP 백업 파일을 내보낼 수 있습니다.",
        "Pro에서는 iCloud 또는 Google Drive에 백업할 수 있습니다.",
        "다크 모드, 매일 알림, 홈 화면 위젯을 지원합니다.",
    ],
    "privacy_more": "자세한 내용은 개인정보처리방침에서 확인할 수 있습니다.",
    "faq_h2": "자주 묻는 질문",
    "faq": [
        ("1초 영상 일기 앱은 어떻게 사용하나요?", "매일 사진이나 영상에서 1초를 고르거나 카메라로 1초를 촬영합니다. 기록이 쌓이면 기간을 골라 한 편의 필름으로 합칩니다."),
        ("아기 성장 영상을 만들 수 있나요?", "네. 매일 아이 모습을 1초씩 남기면 한 달이나 1년 기록을 이어 성장 영상으로 만들 수 있습니다."),
        ("강아지 일상도 기록할 수 있나요?", "네. 반려동물 사진을 캘린더에 쌓고, 원하는 기간을 골라 일상 기록 영상으로 합칠 수 있습니다."),
        ("동영상 합치기는 어떻게 하나요?", "합치기 화면에서 이번 달, 올해, 또는 직접 고른 기간을 선택합니다. 메모 자막과 날짜 스탬프를 넣은 뒤 저장하거나 공유합니다."),
        ("초록은 무료인가요?", "네. 무료로 하루 1클립을 기록하고 필름으로 합칠 수 있습니다. 무료 버전에는 배너 광고와 합친 뒤 전면 광고가 있습니다."),
        ("초록 Pro 가격은 얼마인가요?", "한국 기준 월간 3,900원, 연간 24,000원, 평생 49,000원입니다. 미국 가격은 월 $3.99, 연 $24.99, 평생 $49.99입니다."),
        ("기록한 영상은 어디에 저장되나요?", "기본적으로 사용자 기기에 저장됩니다. 무료 ZIP 백업 내보내기를 쓸 수 있고, Pro에서는 iCloud 또는 Google Drive 백업을 쓸 수 있습니다."),
        ("지난 날짜도 나중에 채울 수 있나요?", "네. 놓친 날짜를 나중에 열어 사진이나 영상에서 1초를 채워 넣을 수 있습니다."),
    ],
    "cta_h2": "오늘 1초부터 기록해 보세요",
    "cta_p": "App Store와 Google Play에서 초록을 받을 수 있습니다.",
    "footer_support": "지원",
    "footer_terms": "이용약관",
    "footer_privacy": "개인정보처리방침",
    "legal_note": "",
    "json_name": "초록",
    "json_alt": "Cholog",
    "json_desc": "매일 사진이나 영상에서 1초를 기록하고, 모은 클립을 한 편의 필름으로 합치는 영상 일기 앱",
    "offer_free": "무료",
    "offer_month": "Pro 월간",
    "offer_year": "Pro 연간",
    "offer_life": "Pro 평생",
    "currency": "KRW",
    "prices": ("0", "3900", "24000", "49000"),
}

T["en"] = {
    "native": "English",
    "brand": "Cholog",
    "brand_full": "Cholog",
    "title": "1 Second a Day App | Cholog Daily Video Journal",
    "description": "Cholog is a 1 second a day app and daily video journal. Save one second from a photo or video, then make a baby growth video, pet diary, or year in review video.",
    "og_alt": "Cholog calendar screen and 1 second a day video diary",
    "skip": "Skip to content",
    "nav_label": "Main menu",
    "menu_label": "Menu",
    "nav": [("Features", "#features"), ("Pricing", "#pricing"), ("FAQ", "#faq"), ("Support", "/support.html")],
    "lang_label": "Language",
    "h1": "1 second a day video diary",
    "lead": "Pick one second from a photo or video each day, then join a month or a year into one film.",
    "store_apple_small": "Download on the",
    "store_apple": "App Store",
    "store_play_small": "Get it on",
    "store_play": "Google Play",
    "hero_caption": "Cholog calendar with a photo thumbnail on each recorded day",
    "hero_alt": "Cholog calendar with photo thumbnails and a recording streak.",
    "how_h2": "How to keep a one second video diary",
    "steps": [
        ("Pick today's second", "Choose a 1 second clip from a photo or video, or shoot 1 second with the camera."),
        ("Fill the calendar", "Each recorded day appears as a thumbnail. You can backfill days you missed."),
        ("Make one film", "Join clips from this month, this year, or a custom range into one video."),
    ],
    "features_h2": "What the daily video journal app does",
    "features_lead": "Short notes, a photo calendar, reminders, and a home screen widget help you keep the habit going.",
    "features": [
        {
            "h3": "Pick or shoot 1 second",
            "p": "Capture 1 second with the camera, or choose the second you want from a photo or video you already have. Add a short memo if you want.",
            "items": ["1 clip per day on the free plan", "Photos and videos", "Short daily memo"],
            "shot": "record",
            "alt": "Cholog record sheet for shooting 1 second or picking a clip from the library.",
            "caption": "Shoot 1 second or pick it from your library",
        },
        {
            "h3": "Calendar with thumbnails and streaks",
            "p": "Recorded days show up as photos on the calendar. Streaks help you keep going, and missed days can be filled in later.",
            "items": ["Daily thumbnails", "Streak count", "Backfill past days"],
            "shot": "calendar",
            "alt": "Cholog monthly calendar with photo thumbnails on recorded days.",
            "caption": "See the month as a photo calendar",
        },
        {
            "h3": "Video montage maker for any date range",
            "p": "Join 1 second clips from a month, a year, or a custom range. Add memo captions and date stamps, then save or share the film.",
            "items": ["Month, year, or custom range", "Memo captions and date stamps", "Save and share"],
            "shot": "compile",
            "alt": "Cholog compile screen joining this month's clips into one film.",
            "caption": "Join a date range into one film",
        },
        {
            "h3": "Watch finished films again",
            "p": "Compiled films stay in the library. Open a month or year recap, then save or share it.",
            "items": ["Film library", "Play again", "Save and share"],
            "shot": "library",
            "alt": "Cholog film library with monthly videos ready to play.",
            "caption": "Replay films from the library",
        },
    ],
    "uses_h2": "Common ways people use it",
    "uses": [
        ("Baby growth video", "Save 1 second of your child each day and turn a month or a year into a growth video."),
        ("Pet diary", "Keep a daily record of your dog or cat on the calendar, then join the clips later."),
        ("Daily vlog and travel recap", "Log travel days, couple dates, or workouts without editing a long video."),
        ("Year in review video", "At the end of a month or year, make one film from the seconds you saved."),
    ],
    "pricing_h2": "Free plan and Cholog Pro pricing",
    "pricing_lead": "You can record 1 second a day and make films for free. Choose Pro for multiple projects, more clips, 4K export, and cloud backup.",
    "th_feature": "Feature",
    "th_free": "Free",
    "th_pro": "Cholog Pro",
    "rows": [
        ("Clips per day", "1", "Multiple"),
        ("Projects", "One diary", "Multiple projects"),
        ("Clip length", "1 second", "0.5 to 3 seconds"),
        ("Export", "Compile, save, and share", "4K export, no watermark"),
        ("Backup", "ZIP backup export", "iCloud and Google Drive backup"),
        ("Ads", "Banner ads and an interstitial after compile", "No ads"),
    ],
    "plans": [
        ("Pro Monthly", "$3.99", "Billed every month"),
        ("Pro Yearly", "$24.99", "About $2.08 a month"),
        ("Pro Lifetime", "$49.99", "One-time purchase"),
    ],
    "price_note": "Korean store prices are ₩3,900, ₩24,000, and ₩49,000. Store prices can vary by country and tax.",
    "privacy_h2": "Your recordings stay on your device",
    "privacy_items": [
        "Photos, videos, and memos are stored on your device by default.",
        "Free ZIP backup export is included.",
        "Pro can back up to iCloud or Google Drive.",
        "Dark mode, daily reminders, and a home screen widget are included.",
    ],
    "privacy_more": "Read the Privacy Policy for details.",
    "faq_h2": "Frequently asked questions",
    "faq": [
        ("How does a 1 second a day app work?", "Each day you pick 1 second from a photo or video, or shoot 1 second with the camera. When you have enough clips, you join a date range into one film."),
        ("Can I make a baby growth video?", "Yes. Save 1 second of your child each day, then join a month or a year into a growth video."),
        ("Can I keep a pet diary?", "Yes. Add daily photos of your dog or cat to the calendar, then compile the days you want."),
        ("How do I make a year in review video?", "Open compile, choose this year or a custom range, add memo captions and date stamps, then save or share the film."),
        ("Is Cholog free?", "Yes. The free plan lets you save 1 clip a day and compile films. It shows banner ads and an interstitial after compile."),
        ("How much does Cholog Pro cost?", "In the US, Pro is $3.99 a month, $24.99 a year, or $49.99 for lifetime. Korean prices are ₩3,900, ₩24,000, and ₩49,000."),
        ("Where are my videos stored?", "By default they stay on your device. You can export a ZIP backup for free. Pro adds iCloud or Google Drive backup."),
        ("Can I fill in a day I missed?", "Yes. Open a past date and add 1 second from a photo or video later."),
    ],
    "cta_h2": "Start with today's 1 second",
    "cta_p": "Get Cholog on the App Store and Google Play.",
    "footer_support": "Support",
    "footer_terms": "Terms of Service",
    "footer_privacy": "Privacy Policy",
    "legal_note": "The Privacy Policy, Terms of Service, and Support pages are in Korean.",
    "json_name": "Cholog",
    "json_alt": "초록",
    "json_desc": "A 1 second a day video diary that joins daily clips into one film.",
    "offer_free": "Free",
    "offer_month": "Pro Monthly",
    "offer_year": "Pro Yearly",
    "offer_life": "Pro Lifetime",
    "currency": "USD",
    "prices": ("0", "3.99", "24.99", "49.99"),
}

# Remaining languages follow the same structure with local search phrasing.
T["ja"] = {
    "native": "日本語",
    "brand": "Cholog",
    "brand_full": "Cholog",
    "title": "毎日1秒の動画日記アプリ Cholog | 1秒動画と成長記録",
    "description": "Chologは毎日1秒の動画日記アプリです。写真や動画から1秒を残し、1か月や1年分をつないで赤ちゃんの成長動画、ペットの記録、振り返りフィルムを作れます。",
    "og_alt": "Chologの写真カレンダー画面と毎日1秒の動画日記",
    "skip": "本文へスキップ",
    "nav_label": "メインメニュー",
    "menu_label": "メニュー",
    "nav": [("機能", "#features"), ("料金", "#pricing"), ("質問", "#faq"), ("サポート", "/support.html")],
    "lang_label": "言語",
    "h1": "毎日1秒の動画日記アプリ",
    "lead": "写真や動画から1秒を選んで毎日残し、たまった記録を1本のフィルムにまとめます。",
    "store_apple_small": "ダウンロード",
    "store_apple": "App Store",
    "store_play_small": "ダウンロード",
    "store_play": "Google Play",
    "hero_caption": "記録した日がサムネイルで並ぶChologのカレンダー画面",
    "hero_alt": "Chologのカレンダー。記録した日に写真サムネイルがあり、連続記録日数が表示されています。",
    "how_h2": "毎日1秒の記録のしかた",
    "steps": [
        ("今日の1秒を選ぶ", "写真や動画から1秒を選ぶか、カメラで1秒撮影します。"),
        ("カレンダーにためる", "記録した日がサムネイルでカレンダーに並びます。忘れた日もあとから埋められます。"),
        ("1本の動画にまとめる", "今月、今年、または自分で決めた期間のクリップをつないで1本のフィルムにします。"),
    ],
    "features_h2": "動画日記アプリでできること",
    "features_lead": "短いメモ、写真カレンダー、リマインダー、ホーム画面ウィジェットで毎日の記録を続けやすくします。",
    "features": [
        {
            "h3": "写真や動画から1秒を選ぶ",
            "p": "カメラで1秒撮影するか、すでに撮った写真や動画から残したい1秒を選びます。短いメモも一緒に残せます。",
            "items": ["無料版は1日1クリップ", "写真と動画の両方", "短いメモ"],
            "shot": "record",
            "alt": "Chologで今日の1秒を撮影するかアルバムから選ぶ記録画面",
            "caption": "カメラ撮影、またはアルバムから1秒を選択",
        },
        {
            "h3": "サムネイル付きカレンダーと連続記録",
            "p": "記録した日がカレンダーに写真で表示されます。連続記録日数で続けやすく、抜けた日はあとから埋められます。",
            "items": ["日付ごとのサムネイル", "連続記録日数", "過去の日付を埋める"],
            "shot": "calendar",
            "alt": "Chologの月間カレンダー。記録した日に写真サムネイルがあります。",
            "caption": "ひと目でわかる写真カレンダー",
        },
        {
            "h3": "期間を選んで動画をつなぐ",
            "p": "1か月、1年、自分で決めた期間の1秒クリップをつなぎます。メモ字幕と日付スタンプを付けて保存や共有ができます。",
            "items": ["月、年、指定期間", "メモ字幕と日付スタンプ", "保存と共有"],
            "shot": "compile",
            "alt": "Chologの結合画面。今月のクリップを1本のフィルムにしています。",
            "caption": "期間を選んで1本のフィルムに結合",
        },
        {
            "h3": "完成したフィルムを見返す",
            "p": "まとめたフィルムはライブラリに残ります。月ごと、年ごとの記録を再生し、保存や共有ができます。",
            "items": ["フィルム一覧", "再生", "保存と共有"],
            "shot": "library",
            "alt": "Chologのフィルムライブラリ。月ごとにまとめた動画が並んでいます。",
            "caption": "ライブラリでフィルムを見返す",
        },
    ],
    "uses_h2": "こんな記録によく使われます",
    "uses": [
        ("赤ちゃんの成長動画", "毎日変わる子どもの様子を1秒ずつ残し、成長動画にします。"),
        ("ペットの日常記録", "犬や猫の一日をカレンダーに残し、あとから1本につなげます。"),
        ("毎日のVlogと旅行記録", "旅行、記念日、運動など、少しずつ変わる毎日を短く残せます。"),
        ("1年の振り返り動画", "1か月や1年の終わりに、ためた1秒を1本のフィルムにします。"),
    ],
    "pricing_h2": "無料版とCholog Proの料金",
    "pricing_lead": "無料でも毎日1秒を記録し、フィルムにまとめられます。プロジェクトを分けたい場合はProを選びます。",
    "th_feature": "機能",
    "th_free": "無料",
    "th_pro": "Cholog Pro",
    "rows": [
        ("1日のクリップ", "1本", "複数"),
        ("プロジェクト", "基本の記録", "複数プロジェクト"),
        ("クリップの長さ", "1秒", "0.5秒から3秒"),
        ("書き出し", "結合、保存、共有", "4K書き出し、ウォーターマークなし"),
        ("バックアップ", "ZIPバックアップの書き出し", "iCloud、Google Driveバックアップ"),
        ("広告", "バナー広告、結合後の全画面広告", "広告なし"),
    ],
    "plans": [
        ("Pro 月額", "$3.99", "毎月払い"),
        ("Pro 年額", "$24.99", "月あたり約$2.08"),
        ("Pro 買い切り", "$49.99", "一度の購入"),
    ],
    "price_note": "韓国ストアの価格は₩3,900、₩24,000、₩49,000です。国や税によってストア表示が変わることがあります。",
    "privacy_h2": "記録は端末に保存されます",
    "privacy_items": [
        "写真、動画、メモは初期設定で端末内に保存されます。",
        "ZIPバックアップの書き出しは無料です。",
        "ProではiCloudまたはGoogle Driveにバックアップできます。",
        "ダークモード、毎日のリマインダー、ホーム画面ウィジェットに対応しています。",
    ],
    "privacy_more": "詳細はプライバシーポリシーをご覧ください。",
    "faq_h2": "よくある質問",
    "faq": [
        ("毎日1秒の動画日記アプリはどう使いますか？", "毎日、写真や動画から1秒を選ぶか、カメラで1秒撮影します。記録がたまったら期間を選んで1本のフィルムにまとめます。"),
        ("赤ちゃんの成長動画は作れますか？", "はい。毎日子どもの様子を1秒ずつ残すと、1か月や1年分をつないで成長動画にできます。"),
        ("ペットの日常も記録できますか？", "はい。犬や猫の写真をカレンダーにためて、好きな期間を1本の動画にできます。"),
        ("動画のつなぎ方は？", "結合画面で今月、今年、または指定期間を選びます。メモ字幕と日付スタンプを付けて保存や共有ができます。"),
        ("Chologは無料ですか？", "はい。無料で1日1クリップを記録し、フィルムにまとめられます。無料版ではバナー広告と、結合後の全画面広告が表示されます。"),
        ("Cholog Proの料金はいくらですか？", "米国価格は月額$3.99、年額$24.99、買い切り$49.99です。韓国価格は月額3,900ウォン、年額24,000ウォン、買い切り49,000ウォンです。"),
        ("記録した動画はどこに保存されますか？", "初期設定では端末内に保存されます。無料でZIPバックアップを書き出せます。ProではiCloudまたはGoogle Driveにバックアップできます。"),
        ("忘れた日もあとから埋められますか？", "はい。過去の日付を開いて、写真や動画から1秒をあとから追加できます。"),
    ],
    "cta_h2": "今日の1秒から記録してみましょう",
    "cta_p": "App StoreとGoogle PlayでChologを入手できます。",
    "footer_support": "サポート",
    "footer_terms": "利用規約",
    "footer_privacy": "プライバシーポリシー",
    "legal_note": "プライバシーポリシー、利用規約、サポートページは韓国語です。",
    "json_name": "Cholog",
    "json_alt": "초록",
    "json_desc": "毎日1秒を記録し、たまったクリップを1本のフィルムにまとめる動画日記アプリ",
    "offer_free": "無料",
    "offer_month": "Pro 月額",
    "offer_year": "Pro 年額",
    "offer_life": "Pro 買い切り",
    "currency": "USD",
    "prices": ("0", "3.99", "24.99", "49.99"),
}

T["de"] = {
    "native": "Deutsch",
    "brand": "Cholog",
    "brand_full": "Cholog",
    "title": "1 Sekunde am Tag App | Cholog Videotagebuch",
    "description": "Cholog ist ein Videotagebuch mit 1 Sekunde am Tag. Wähle 1 Sekunde aus Foto oder Video und erstelle ein Baby-Zeitraffer, ein Haustier-Tagebuch oder einen Jahresrückblick.",
    "og_alt": "Cholog-Kalender und Videotagebuch mit 1 Sekunde am Tag",
    "skip": "Zum Inhalt springen",
    "nav_label": "Hauptmenü",
    "menu_label": "Menü",
    "nav": [("Funktionen", "#features"), ("Preise", "#pricing"), ("FAQ", "#faq"), ("Support", "/support.html")],
    "lang_label": "Sprache",
    "h1": "Videotagebuch mit 1 Sekunde am Tag",
    "lead": "Wähle jeden Tag 1 Sekunde aus Foto oder Video und verbinde einen Monat oder ein Jahr zu einem Film.",
    "store_apple_small": "Laden im",
    "store_apple": "App Store",
    "store_play_small": "Jetzt bei",
    "store_play": "Google Play",
    "hero_caption": "Cholog-Kalender mit Foto-Vorschaubild an jedem aufgenommenen Tag",
    "hero_alt": "Cholog-Kalender mit Foto-Vorschaubildern und Aufnahmeserie.",
    "how_h2": "So führst du das 1-Sekunden-Tagebuch",
    "steps": [
        ("Die heutige Sekunde wählen", "Wähle 1 Sekunde aus einem Foto oder Video oder nimm 1 Sekunde mit der Kamera auf."),
        ("Den Kalender füllen", "Jeder aufgenommene Tag erscheint als Vorschaubild. Verpasste Tage kannst du später nachtragen."),
        ("Einen Film erstellen", "Verbinde Clips aus diesem Monat, diesem Jahr oder einem eigenen Zeitraum zu einem Video."),
    ],
    "features_h2": "Funktionen des Videotagebuchs",
    "features_lead": "Kurze Notizen, ein Fotokalender, Erinnerungen und ein Homescreen-Widget helfen dir, jeden Tag festzuhalten.",
    "features": [
        {
            "h3": "1 Sekunde wählen oder aufnehmen",
            "p": "Nimm 1 Sekunde mit der Kamera auf oder wähle den Moment aus einem vorhandenen Foto oder Video. Eine kurze Notiz ist optional.",
            "items": ["1 Clip pro Tag in der Gratisversion", "Fotos und Videos", "Kurze Notiz"],
            "shot": "record",
            "alt": "Cholog-Aufnahmeblatt zum Filmen von 1 Sekunde oder zur Auswahl aus der Galerie.",
            "caption": "1 Sekunde filmen oder aus der Galerie wählen",
        },
        {
            "h3": "Kalender mit Vorschaubildern und Serie",
            "p": "Aufgenommene Tage erscheinen als Fotos im Kalender. Die Serie hilft dir dranzubleiben, verpasste Tage kannst du nachtragen.",
            "items": ["Tägliche Vorschaubilder", "Aufnahmeserie", "Vergangene Tage nachtragen"],
            "shot": "calendar",
            "alt": "Monatskalender von Cholog mit Foto-Vorschaubildern an aufgenommenen Tagen.",
            "caption": "Den Monat als Fotokalender sehen",
        },
        {
            "h3": "Clips zu einem Film verbinden",
            "p": "Verbinde 1-Sekunden-Clips aus einem Monat, einem Jahr oder einem eigenen Zeitraum. Notizen und Datumsstempel kommen dazu, danach speichern oder teilen.",
            "items": ["Monat, Jahr oder eigener Zeitraum", "Notizen und Datumsstempel", "Speichern und teilen"],
            "shot": "compile",
            "alt": "Cholog-Bildschirm zum Verbinden der Clips dieses Monats zu einem Film.",
            "caption": "Einen Zeitraum zu einem Film verbinden",
        },
        {
            "h3": "Fertige Filme erneut ansehen",
            "p": "Fertige Filme bleiben in der Bibliothek. Du kannst einen Monats- oder Jahresrückblick öffnen, speichern oder teilen.",
            "items": ["Filmbibliothek", "Erneut abspielen", "Speichern und teilen"],
            "shot": "library",
            "alt": "Cholog-Bibliothek mit monatlichen Filmen zum Abspielen.",
            "caption": "Filme in der Bibliothek erneut ansehen",
        },
    ],
    "uses_h2": "Wofür die App oft genutzt wird",
    "uses": [
        ("Baby-Zeitraffer", "Halte jeden Tag 1 Sekunde deines Kindes fest und mache daraus einen Wachstumsfilm."),
        ("Haustier-Tagebuch", "Speichere den Alltag von Hund oder Katze im Kalender und verbinde die Clips später."),
        ("Tagesvlog und Reise", "Halte Reisen, Jahrestage oder Training fest, ohne ein langes Video zu schneiden."),
        ("Jahresrückblick", "Am Ende eines Monats oder Jahres wird aus den gesammelten Sekunden ein Film."),
    ],
    "pricing_h2": "Gratisversion und Preise für Cholog Pro",
    "pricing_lead": "Du kannst jeden Tag 1 Sekunde aufnehmen und Filme erstellen, ohne zu zahlen. Pro bietet mehrere Projekte, mehr Clips, 4K-Export und Cloud-Backup.",
    "th_feature": "Funktion",
    "th_free": "Gratis",
    "th_pro": "Cholog Pro",
    "rows": [
        ("Clips pro Tag", "1", "Mehrere"),
        ("Projekte", "Ein Tagebuch", "Mehrere Projekte"),
        ("Cliplänge", "1 Sekunde", "0,5 bis 3 Sekunden"),
        ("Export", "Verbinden, speichern, teilen", "4K-Export, ohne Wasserzeichen"),
        ("Backup", "ZIP-Backup exportieren", "iCloud- und Google-Drive-Backup"),
        ("Werbung", "Banner und Vollbildwerbung nach dem Verbinden", "Keine Werbung"),
    ],
    "plans": [
        ("Pro Monatlich", "$3.99", "Monatliche Zahlung"),
        ("Pro Jährlich", "$24.99", "Etwa $2.08 pro Monat"),
        ("Pro Dauerhaft", "$49.99", "Einmaliger Kauf"),
    ],
    "price_note": "In Korea kosten die Pläne ₩3,900, ₩24,000 und ₩49,000. Store-Preise können je nach Land und Steuer abweichen.",
    "privacy_h2": "Deine Aufnahmen bleiben auf dem Gerät",
    "privacy_items": [
        "Fotos, Videos und Notizen werden standardmäßig auf deinem Gerät gespeichert.",
        "Der ZIP-Backup-Export ist kostenlos.",
        "Mit Pro kannst du in iCloud oder Google Drive sichern.",
        "Dunkelmodus, tägliche Erinnerung und Homescreen-Widget sind enthalten.",
    ],
    "privacy_more": "Details stehen in der Datenschutzerklärung.",
    "faq_h2": "Häufige Fragen",
    "faq": [
        ("Wie funktioniert eine App mit 1 Sekunde am Tag?", "Jeden Tag wählst du 1 Sekunde aus einem Foto oder Video oder nimmst 1 Sekunde mit der Kamera auf. Später verbindest du einen Zeitraum zu einem Film."),
        ("Kann ich einen Baby-Zeitraffer erstellen?", "Ja. Speichere jeden Tag 1 Sekunde deines Kindes und verbinde einen Monat oder ein Jahr zu einem Wachstumsfilm."),
        ("Kann ich ein Haustier-Tagebuch führen?", "Ja. Füge tägliche Fotos von Hund oder Katze zum Kalender hinzu und verbinde die gewünschten Tage."),
        ("Wie erstelle ich einen Jahresrückblick?", "Öffne das Verbinden, wähle dieses Jahr oder einen eigenen Zeitraum, füge Notizen und Datumsstempel hinzu und speichere oder teile den Film."),
        ("Ist Cholog kostenlos?", "Ja. In der Gratisversion speicherst du 1 Clip pro Tag und erstellst Filme. Es gibt Bannerwerbung und nach dem Verbinden eine Vollbildanzeige."),
        ("Was kostet Cholog Pro?", "In den USA kostet Pro $3.99 im Monat, $24.99 im Jahr oder $49.99 dauerhaft. In Korea sind es ₩3,900, ₩24,000 und ₩49,000."),
        ("Wo werden meine Videos gespeichert?", "Standardmäßig bleiben sie auf deinem Gerät. Du kannst kostenlos ein ZIP-Backup exportieren. Pro ergänzt iCloud- oder Google-Drive-Backup."),
        ("Kann ich einen verpassten Tag nachtragen?", "Ja. Öffne ein vergangenes Datum und füge später 1 Sekunde aus einem Foto oder Video hinzu."),
    ],
    "cta_h2": "Beginne mit der heutigen Sekunde",
    "cta_p": "Hol dir Cholog im App Store und bei Google Play.",
    "footer_support": "Support",
    "footer_terms": "Nutzungsbedingungen",
    "footer_privacy": "Datenschutzerklärung",
    "legal_note": "Datenschutzerklärung, Nutzungsbedingungen und Support sind auf Koreanisch.",
    "json_name": "Cholog",
    "json_alt": "초록",
    "json_desc": "Ein Videotagebuch mit 1 Sekunde am Tag, das tägliche Clips zu einem Film verbindet.",
    "offer_free": "Gratis",
    "offer_month": "Pro Monatlich",
    "offer_year": "Pro Jährlich",
    "offer_life": "Pro Dauerhaft",
    "currency": "USD",
    "prices": ("0", "3.99", "24.99", "49.99"),
}

T["fr"] = {
    "native": "Français",
    "brand": "Cholog",
    "brand_full": "Cholog",
    "title": "App 1 seconde par jour | Journal vidéo Cholog",
    "description": "Cholog est un journal vidéo d'une seconde par jour. Gardez 1 seconde d'une photo ou d'une vidéo, puis créez une vidéo de croissance de bébé, un journal d'animal ou un film de l'année.",
    "og_alt": "Calendrier Cholog et journal vidéo d'une seconde par jour",
    "skip": "Aller au contenu",
    "nav_label": "Menu principal",
    "menu_label": "Menu",
    "nav": [("Fonctions", "#features"), ("Tarifs", "#pricing"), ("FAQ", "#faq"), ("Assistance", "/support.html")],
    "lang_label": "Langue",
    "h1": "Journal vidéo d'une seconde par jour",
    "lead": "Choisissez 1 seconde d'une photo ou d'une vidéo chaque jour, puis assemblez un mois ou une année en un film.",
    "store_apple_small": "Télécharger dans l'",
    "store_apple": "App Store",
    "store_play_small": "Disponible sur",
    "store_play": "Google Play",
    "hero_caption": "Calendrier Cholog avec une vignette photo pour chaque jour enregistré",
    "hero_alt": "Calendrier Cholog avec vignettes photo et série de jours consécutifs.",
    "how_h2": "Comment tenir le journal d'une seconde",
    "steps": [
        ("Choisir la seconde du jour", "Choisissez 1 seconde dans une photo ou une vidéo, ou filmez 1 seconde avec la caméra."),
        ("Remplir le calendrier", "Chaque jour enregistré apparaît en vignette. Vous pouvez compléter plus tard les jours oubliés."),
        ("Créer un film", "Assemblez les clips du mois, de l'année ou d'une période choisie en une seule vidéo."),
    ],
    "features_h2": "Ce que fait le journal vidéo",
    "features_lead": "Notes courtes, calendrier photo, rappels et widget d'écran d'accueil aident à garder l'habitude.",
    "features": [
        {
            "h3": "Choisir ou filmer 1 seconde",
            "p": "Filmez 1 seconde avec la caméra, ou choisissez le moment voulu dans une photo ou une vidéo déjà prise. Une courte note est facultative.",
            "items": ["1 clip par jour en version gratuite", "Photos et vidéos", "Note courte"],
            "shot": "record",
            "alt": "Écran Cholog pour filmer 1 seconde ou choisir un clip dans la galerie.",
            "caption": "Filmer 1 seconde ou la choisir dans la galerie",
        },
        {
            "h3": "Calendrier avec vignettes et série",
            "p": "Les jours enregistrés apparaissent en photos sur le calendrier. La série aide à continuer, et les jours manqués peuvent être ajoutés plus tard.",
            "items": ["Vignettes quotidiennes", "Jours consécutifs", "Compléter les jours passés"],
            "shot": "calendar",
            "alt": "Calendrier mensuel Cholog avec vignettes photo sur les jours enregistrés.",
            "caption": "Voir le mois comme un calendrier photo",
        },
        {
            "h3": "Assembler les clips en un film",
            "p": "Assemblez les clips d'un mois, d'une année ou d'une période choisie. Ajoutez les notes et la date, puis enregistrez ou partagez le film.",
            "items": ["Mois, année ou période libre", "Sous-titres et date", "Enregistrer et partager"],
            "shot": "compile",
            "alt": "Écran d'assemblage Cholog qui réunit les clips du mois en un film.",
            "caption": "Assembler une période en un film",
        },
        {
            "h3": "Revoir les films terminés",
            "p": "Les films assemblés restent dans la bibliothèque. Vous pouvez revoir un mois ou une année, puis enregistrer ou partager.",
            "items": ["Bibliothèque de films", "Relecture", "Enregistrer et partager"],
            "shot": "library",
            "alt": "Bibliothèque Cholog avec des films mensuels prêts à lire.",
            "caption": "Revoir les films dans la bibliothèque",
        },
    ],
    "uses_h2": "Usages fréquents",
    "uses": [
        ("Vidéo de croissance de bébé", "Gardez 1 seconde de votre enfant chaque jour et créez un film de croissance."),
        ("Journal de votre animal", "Notez le quotidien de votre chien ou chat dans le calendrier, puis assemblez les clips."),
        ("Vlog quotidien et voyage", "Gardez les jours de voyage, les dates en couple ou le sport sans monter une longue vidéo."),
        ("Film de l'année", "À la fin d'un mois ou d'une année, assemblez les secondes enregistrées en un film."),
    ],
    "pricing_h2": "Version gratuite et tarifs Cholog Pro",
    "pricing_lead": "Vous pouvez enregistrer 1 seconde par jour et créer des films gratuitement. Pro ajoute plusieurs projets, plus de clips, l'export 4K et la sauvegarde cloud.",
    "th_feature": "Fonction",
    "th_free": "Gratuit",
    "th_pro": "Cholog Pro",
    "rows": [
        ("Clips par jour", "1", "Plusieurs"),
        ("Projets", "Un journal", "Plusieurs projets"),
        ("Durée du clip", "1 seconde", "0,5 à 3 secondes"),
        ("Export", "Assembler, enregistrer, partager", "Export 4K, sans filigrane"),
        ("Sauvegarde", "Export de sauvegarde ZIP", "Sauvegarde iCloud et Google Drive"),
        ("Publicité", "Bannières et plein écran après l'assemblage", "Sans publicité"),
    ],
    "plans": [
        ("Pro mensuel", "$3.99", "Paiement chaque mois"),
        ("Pro annuel", "$24.99", "Environ $2.08 par mois"),
        ("Pro à vie", "$49.99", "Achat unique"),
    ],
    "price_note": "En Corée, les tarifs sont ₩3,900, ₩24,000 et ₩49,000. Les prix du store peuvent varier selon le pays et les taxes.",
    "privacy_h2": "Vos enregistrements restent sur l'appareil",
    "privacy_items": [
        "Photos, vidéos et notes sont stockées sur votre appareil par défaut.",
        "L'export d'une sauvegarde ZIP est gratuit.",
        "Pro permet une sauvegarde iCloud ou Google Drive.",
        "Mode sombre, rappel quotidien et widget d'écran d'accueil sont inclus.",
    ],
    "privacy_more": "Les détails sont dans la politique de confidentialité.",
    "faq_h2": "Questions fréquentes",
    "faq": [
        ("Comment fonctionne une app d'une seconde par jour ?", "Chaque jour, vous choisissez 1 seconde dans une photo ou une vidéo, ou vous filmez 1 seconde. Ensuite, vous assemblez une période en un film."),
        ("Puis-je créer une vidéo de croissance de bébé ?", "Oui. Gardez 1 seconde de votre enfant chaque jour, puis assemblez un mois ou une année en film de croissance."),
        ("Puis-je tenir un journal de mon animal ?", "Oui. Ajoutez chaque jour une photo de votre chien ou chat au calendrier, puis assemblez les jours voulus."),
        ("Comment faire un film de l'année ?", "Ouvrez l'assemblage, choisissez l'année ou une période, ajoutez les notes et la date, puis enregistrez ou partagez le film."),
        ("Cholog est-il gratuit ?", "Oui. La version gratuite permet 1 clip par jour et l'assemblage de films. Elle affiche des bannières et une publicité plein écran après l'assemblage."),
        ("Combien coûte Cholog Pro ?", "Aux États-Unis, Pro coûte $3.99 par mois, $24.99 par an ou $49.99 à vie. En Corée, les prix sont ₩3,900, ₩24,000 et ₩49,000."),
        ("Où sont stockées mes vidéos ?", "Par défaut, elles restent sur votre appareil. Vous pouvez exporter une sauvegarde ZIP gratuitement. Pro ajoute iCloud ou Google Drive."),
        ("Puis-je remplir un jour oublié ?", "Oui. Ouvrez une date passée et ajoutez plus tard 1 seconde d'une photo ou d'une vidéo."),
    ],
    "cta_h2": "Commencez par la seconde d'aujourd'hui",
    "cta_p": "Téléchargez Cholog sur l'App Store et Google Play.",
    "footer_support": "Assistance",
    "footer_terms": "Conditions d'utilisation",
    "footer_privacy": "Politique de confidentialité",
    "legal_note": "La politique de confidentialité, les conditions et l'assistance sont en coréen.",
    "json_name": "Cholog",
    "json_alt": "초록",
    "json_desc": "Un journal vidéo d'une seconde par jour qui assemble les clips quotidiens en un film.",
    "offer_free": "Gratuit",
    "offer_month": "Pro mensuel",
    "offer_year": "Pro annuel",
    "offer_life": "Pro à vie",
    "currency": "USD",
    "prices": ("0", "3.99", "24.99", "49.99"),
}

T["es"] = {
    "native": "Español",
    "brand": "Cholog",
    "brand_full": "Cholog",
    "title": "App de 1 segundo al día | Diario en vídeo Cholog",
    "description": "Cholog es un diario en vídeo de 1 segundo al día. Guarda 1 segundo de una foto o un vídeo y crea un vídeo del crecimiento del bebé, un diario de mascotas o un resumen del año.",
    "og_alt": "Calendario de Cholog y diario en vídeo de 1 segundo al día",
    "skip": "Saltar al contenido",
    "nav_label": "Menú principal",
    "menu_label": "Menú",
    "nav": [("Funciones", "#features"), ("Precios", "#pricing"), ("Preguntas", "#faq"), ("Ayuda", "/support.html")],
    "lang_label": "Idioma",
    "h1": "Diario en vídeo de 1 segundo al día",
    "lead": "Elige 1 segundo de una foto o un vídeo cada día y une un mes o un año en una sola película.",
    "store_apple_small": "Descargar en",
    "store_apple": "App Store",
    "store_play_small": "Disponible en",
    "store_play": "Google Play",
    "hero_caption": "Calendario de Cholog con miniatura de foto en cada día registrado",
    "hero_alt": "Calendario de Cholog con miniaturas de fotos y racha de días seguidos.",
    "how_h2": "Cómo llevar el diario de 1 segundo",
    "steps": [
        ("Elegir el segundo de hoy", "Elige 1 segundo de una foto o un vídeo, o graba 1 segundo con la cámara."),
        ("Llenar el calendario", "Cada día registrado aparece como miniatura. Puedes completar después los días que olvidaste."),
        ("Crear una película", "Une los clips de este mes, de este año o de un periodo propio en un solo vídeo."),
    ],
    "features_h2": "Qué hace el diario en vídeo",
    "features_lead": "Notas cortas, calendario de fotos, recordatorios y widget de pantalla de inicio ayudan a mantener el hábito.",
    "features": [
        {
            "h3": "Elegir o grabar 1 segundo",
            "p": "Graba 1 segundo con la cámara o elige el momento en una foto o un vídeo que ya tienes. Puedes añadir una nota corta.",
            "items": ["1 clip al día en la versión gratis", "Fotos y vídeos", "Nota corta"],
            "shot": "record",
            "alt": "Pantalla de Cholog para grabar 1 segundo o elegir un clip de la galería.",
            "caption": "Grabar 1 segundo o elegirlo de la galería",
        },
        {
            "h3": "Calendario con miniaturas y racha",
            "p": "Los días registrados aparecen como fotos en el calendario. La racha ayuda a seguir, y los días perdidos se pueden completar después.",
            "items": ["Miniaturas diarias", "Racha de días", "Completar días pasados"],
            "shot": "calendar",
            "alt": "Calendario mensual de Cholog con miniaturas de fotos en los días registrados.",
            "caption": "Ver el mes como un calendario de fotos",
        },
        {
            "h3": "Unir clips en una película",
            "p": "Une clips de 1 segundo de un mes, un año o un periodo propio. Añade subtítulos y fecha, luego guarda o comparte la película.",
            "items": ["Mes, año o periodo propio", "Subtítulos y fecha", "Guardar y compartir"],
            "shot": "compile",
            "alt": "Pantalla de Cholog para unir los clips de este mes en una película.",
            "caption": "Unir un periodo en una película",
        },
        {
            "h3": "Volver a ver las películas",
            "p": "Las películas unidas quedan en la biblioteca. Puedes abrir el resumen de un mes o un año, guardarlo o compartirlo.",
            "items": ["Biblioteca de películas", "Reproducir de nuevo", "Guardar y compartir"],
            "shot": "library",
            "alt": "Biblioteca de Cholog con vídeos mensuales listos para reproducir.",
            "caption": "Volver a ver las películas en la biblioteca",
        },
    ],
    "uses_h2": "Usos habituales",
    "uses": [
        ("Vídeo del crecimiento del bebé", "Guarda 1 segundo de tu hijo cada día y crea un vídeo de crecimiento."),
        ("Diario de mascotas", "Deja el día a día de tu perro o gato en el calendario y une los clips después."),
        ("Vlog diario y viajes", "Registra viajes, aniversarios o deporte sin editar un vídeo largo."),
        ("Resumen del año", "Al final de un mes o un año, une los segundos guardados en una película."),
    ],
    "pricing_h2": "Versión gratis y precios de Cholog Pro",
    "pricing_lead": "Puedes grabar 1 segundo al día y crear películas gratis. Pro añade varios proyectos, más clips, exportación 4K y copia en la nube.",
    "th_feature": "Función",
    "th_free": "Gratis",
    "th_pro": "Cholog Pro",
    "rows": [
        ("Clips al día", "1", "Varios"),
        ("Proyectos", "Un diario", "Varios proyectos"),
        ("Duración del clip", "1 segundo", "De 0,5 a 3 segundos"),
        ("Exportación", "Unir, guardar y compartir", "Exportación 4K, sin marca de agua"),
        ("Copia de seguridad", "Exportar copia ZIP", "Copia en iCloud y Google Drive"),
        ("Anuncios", "Banners y anuncio a pantalla completa tras unir", "Sin anuncios"),
    ],
    "plans": [
        ("Pro mensual", "$3.99", "Pago cada mes"),
        ("Pro anual", "$24.99", "Unos $2.08 al mes"),
        ("Pro de por vida", "$49.99", "Pago único"),
    ],
    "price_note": "En Corea los precios son ₩3,900, ₩24,000 y ₩49,000. El precio de la tienda puede cambiar según el país y los impuestos.",
    "privacy_h2": "Tus grabaciones se quedan en el dispositivo",
    "privacy_items": [
        "Fotos, vídeos y notas se guardan en tu dispositivo de forma predeterminada.",
        "La exportación de copia ZIP es gratis.",
        "Pro puede copiar en iCloud o Google Drive.",
        "Incluye modo oscuro, recordatorio diario y widget de pantalla de inicio.",
    ],
    "privacy_more": "Consulta la política de privacidad para más detalles.",
    "faq_h2": "Preguntas frecuentes",
    "faq": [
        ("¿Cómo funciona una app de 1 segundo al día?", "Cada día eliges 1 segundo de una foto o un vídeo, o grabas 1 segundo con la cámara. Luego unes un periodo en una película."),
        ("¿Puedo crear un vídeo del crecimiento del bebé?", "Sí. Guarda 1 segundo de tu hijo cada día y une un mes o un año en un vídeo de crecimiento."),
        ("¿Puedo llevar un diario de mascotas?", "Sí. Añade fotos diarias de tu perro o gato al calendario y une los días que quieras."),
        ("¿Cómo hago un resumen del año?", "Abre la unión, elige este año o un periodo propio, añade subtítulos y fecha, y guarda o comparte la película."),
        ("¿Cholog es gratis?", "Sí. La versión gratis permite 1 clip al día y unir películas. Muestra banners y un anuncio a pantalla completa después de unir."),
        ("¿Cuánto cuesta Cholog Pro?", "En EE. UU., Pro cuesta $3.99 al mes, $24.99 al año o $49.99 de por vida. En Corea los precios son ₩3,900, ₩24,000 y ₩49,000."),
        ("¿Dónde se guardan mis vídeos?", "De forma predeterminada se quedan en tu dispositivo. Puedes exportar una copia ZIP gratis. Pro añade copia en iCloud o Google Drive."),
        ("¿Puedo completar un día que olvidé?", "Sí. Abre una fecha pasada y añade después 1 segundo de una foto o un vídeo."),
    ],
    "cta_h2": "Empieza con el segundo de hoy",
    "cta_p": "Descarga Cholog en App Store y Google Play.",
    "footer_support": "Ayuda",
    "footer_terms": "Términos de uso",
    "footer_privacy": "Política de privacidad",
    "legal_note": "La política de privacidad, los términos y la ayuda están en coreano.",
    "json_name": "Cholog",
    "json_alt": "초록",
    "json_desc": "Un diario en vídeo de 1 segundo al día que une los clips diarios en una película.",
    "offer_free": "Gratis",
    "offer_month": "Pro mensual",
    "offer_year": "Pro anual",
    "offer_life": "Pro de por vida",
    "currency": "USD",
    "prices": ("0", "3.99", "24.99", "49.99"),
}

T["zh"] = {
    "native": "繁體中文",
    "brand": "Cholog",
    "brand_full": "Cholog",
    "title": "每天一秒影片日記 App | Cholog 日常 Vlog",
    "description": "Cholog 是每天記錄一秒的影片日記 App。從照片或影片挑出一秒，再把一個月或一年串成寶寶成長影片、寵物日常或年度回顧。",
    "og_alt": "Cholog 照片日曆畫面與每天一秒影片日記",
    "skip": "跳到主要內容",
    "nav_label": "主要選單",
    "menu_label": "選單",
    "nav": [("功能", "#features"), ("價格", "#pricing"), ("常見問題", "#faq"), ("支援", "/support.html")],
    "lang_label": "語言",
    "h1": "每天一秒影片日記 App",
    "lead": "每天從照片或影片選一秒留下來，再把累積的紀錄串成一部影片。",
    "store_apple_small": "下載",
    "store_apple": "App Store",
    "store_play_small": "下載",
    "store_play": "Google Play",
    "hero_caption": "已記錄日期會以縮圖顯示的 Cholog 日曆畫面",
    "hero_alt": "Cholog 日曆，已記錄的日期有照片縮圖，並顯示連續記錄天數。",
    "how_h2": "每天一秒要怎麼記",
    "steps": [
        ("選今天的一秒", "從照片或影片選出一秒，或用相機直接拍一秒。"),
        ("填滿日曆", "有記錄的日子會以縮圖出現在日曆上。漏掉的日期也可以之後補上。"),
        ("合成一部影片", "把這個月、今年或自訂期間的片段串成一部影片。"),
    ],
    "features_h2": "影片日記 App 能做的事",
    "features_lead": "簡短備註、照片日曆、提醒和主畫面小工具，方便你每天持續記錄。",
    "features": [
        {
            "h3": "從照片或影片選一秒",
            "p": "用相機拍一秒，或從已拍好的照片和影片中選出想留的一秒。也可以加上簡短備註。",
            "items": ["免費版每天 1 段", "照片和影片都可以", "簡短備註"],
            "shot": "record",
            "alt": "Cholog 記錄畫面，可拍攝一秒或從相簿選擇片段。",
            "caption": "拍攝一秒，或從相簿選擇",
        },
        {
            "h3": "縮圖日曆與連續記錄",
            "p": "有記錄的日子會以照片出現在日曆上。連續記錄天數能幫助你持續下去，漏掉的日期也可以之後補上。",
            "items": ["每日縮圖", "連續記錄天數", "補上過去日期"],
            "shot": "calendar",
            "alt": "Cholog 月曆，已記錄的日期有照片縮圖。",
            "caption": "用照片日曆看整個月",
        },
        {
            "h3": "依期間合併成一部影片",
            "p": "把一個月、一年或自訂期間的一秒片段串起來。可加上備註字幕和日期，再儲存或分享。",
            "items": ["月、年或自訂期間", "備註字幕和日期", "儲存與分享"],
            "shot": "compile",
            "alt": "Cholog 合併畫面，把這個月的片段串成一部影片。",
            "caption": "選擇期間，合成一部影片",
        },
        {
            "h3": "重看完成的影片",
            "p": "合成好的影片會留在收藏庫。你可以重看月份或年度紀錄，再儲存或分享。",
            "items": ["影片收藏庫", "重新播放", "儲存與分享"],
            "shot": "library",
            "alt": "Cholog 影片收藏庫，列出可播放的月份影片。",
            "caption": "在收藏庫重看合成影片",
        },
    ],
    "uses_h2": "常見的使用方式",
    "uses": [
        ("寶寶成長影片", "每天留下孩子的一秒，再做成成長影片。"),
        ("寵物日常紀錄", "把狗狗或貓咪的一天記在日曆上，之後再串成影片。"),
        ("每日 Vlog 與旅行紀錄", "旅行、紀念日或運動，都能用短片段留下每天的變化。"),
        ("年度回顧影片", "一個月或一年結束時，把累積的一秒合成一部影片。"),
    ],
    "pricing_h2": "免費版與 Cholog Pro 價格",
    "pricing_lead": "免費就能每天記錄一秒並合成影片。若要分開多個專案、使用更多片段、4K 輸出和雲端備份，可選擇 Pro。",
    "th_feature": "功能",
    "th_free": "免費",
    "th_pro": "Cholog Pro",
    "rows": [
        ("每天片段", "1 段", "多段"),
        ("專案", "一本日記", "多個專案"),
        ("片段長度", "1 秒", "0.5 到 3 秒"),
        ("輸出", "合併、儲存、分享", "4K 輸出，無浮水印"),
        ("備份", "匯出 ZIP 備份", "iCloud 與 Google Drive 備份"),
        ("廣告", "橫幅廣告，合併後全螢幕廣告", "無廣告"),
    ],
    "plans": [
        ("Pro 月訂閱", "$3.99", "每月付款"),
        ("Pro 年訂閱", "$24.99", "每月約 $2.08"),
        ("Pro 永久", "$49.99", "一次購買"),
    ],
    "price_note": "韓國商店價格為 ₩3,900、₩24,000、₩49,000。實際金額可能因國家與稅金而不同。",
    "privacy_h2": "紀錄會存在你的裝置上",
    "privacy_items": [
        "照片、影片和備註預設儲存在你的裝置上。",
        "可免費匯出 ZIP 備份。",
        "Pro 可備份到 iCloud 或 Google Drive。",
        "支援深色模式、每日提醒和主畫面小工具。",
    ],
    "privacy_more": "詳細內容請見隱私權政策。",
    "faq_h2": "常見問題",
    "faq": [
        ("每天一秒影片日記 App 要怎麼用？", "每天從照片或影片選一秒，或用相機拍一秒。累積之後，再選期間合成一部影片。"),
        ("可以做寶寶成長影片嗎？", "可以。每天留下孩子的一秒，就能把一個月或一年合成成長影片。"),
        ("可以記錄寵物日常嗎？", "可以。把狗狗或貓咪的每日照片放進日曆，再合併想要的日期。"),
        ("年度回顧影片怎麼做？", "打開合併，選擇今年或自訂期間，加上備註字幕和日期，再儲存或分享。"),
        ("Cholog 免費嗎？", "可以。免費版每天可記錄 1 段並合成影片。免費版會顯示橫幅廣告，合併後會出現全螢幕廣告。"),
        ("Cholog Pro 多少錢？", "美國價格為每月 $3.99、每年 $24.99、永久 $49.99。韓國價格為每月 3,900 韓元、每年 24,000 韓元、永久 49,000 韓元。"),
        ("影片存在哪裡？", "預設存在你的裝置上。可免費匯出 ZIP 備份。Pro 可備份到 iCloud 或 Google Drive。"),
        ("漏掉的日期可以之後補上嗎？", "可以。打開過去的日期，之後再從照片或影片補上一秒。"),
    ],
    "cta_h2": "從今天的一秒開始記錄",
    "cta_p": "可在 App Store 與 Google Play 下載 Cholog。",
    "footer_support": "支援",
    "footer_terms": "服務條款",
    "footer_privacy": "隱私權政策",
    "legal_note": "隱私權政策、服務條款與支援頁面目前為韓文。",
    "json_name": "Cholog",
    "json_alt": "초록",
    "json_desc": "每天記錄一秒，並把每日片段合成一部影片的影片日記 App。",
    "offer_free": "免費",
    "offer_month": "Pro 月訂閱",
    "offer_year": "Pro 年訂閱",
    "offer_life": "Pro 永久",
    "currency": "USD",
    "prices": ("0", "3.99", "24.99", "49.99"),
}

T["pt"] = {
    "native": "Português",
    "brand": "Cholog",
    "brand_full": "Cholog",
    "title": "App de 1 segundo por dia | Diário em vídeo Cholog",
    "description": "O Cholog é um diário em vídeo de 1 segundo por dia. Salve 1 segundo de uma foto ou vídeo e crie um vídeo do crescimento do bebê, um diário do pet ou um resumo do ano.",
    "og_alt": "Calendário do Cholog e diário em vídeo de 1 segundo por dia",
    "skip": "Ir para o conteúdo",
    "nav_label": "Menu principal",
    "menu_label": "Menu",
    "nav": [("Recursos", "#features"), ("Preços", "#pricing"), ("Perguntas", "#faq"), ("Suporte", "/support.html")],
    "lang_label": "Idioma",
    "h1": "Diário em vídeo de 1 segundo por dia",
    "lead": "Escolha 1 segundo de uma foto ou vídeo todo dia e junte um mês ou um ano em um único filme.",
    "store_apple_small": "Baixar na",
    "store_apple": "App Store",
    "store_play_small": "Disponível no",
    "store_play": "Google Play",
    "hero_caption": "Calendário do Cholog com miniatura de foto em cada dia registrado",
    "hero_alt": "Calendário do Cholog com miniaturas de fotos e sequência de dias seguidos.",
    "how_h2": "Como fazer o diário de 1 segundo",
    "steps": [
        ("Escolher o segundo de hoje", "Escolha 1 segundo de uma foto ou vídeo, ou grave 1 segundo com a câmera."),
        ("Preencher o calendário", "Cada dia registrado aparece como miniatura. Você pode preencher depois os dias que esqueceu."),
        ("Criar um filme", "Junte os clipes deste mês, deste ano ou de um período escolhido em um único vídeo."),
    ],
    "features_h2": "O que o diário em vídeo faz",
    "features_lead": "Notas curtas, calendário de fotos, lembretes e widget na tela inicial ajudam a manter o hábito.",
    "features": [
        {
            "h3": "Escolher ou gravar 1 segundo",
            "p": "Grave 1 segundo com a câmera ou escolha o momento em uma foto ou vídeo que você já tem. Uma nota curta é opcional.",
            "items": ["1 clipe por dia no plano grátis", "Fotos e vídeos", "Nota curta"],
            "shot": "record",
            "alt": "Tela do Cholog para gravar 1 segundo ou escolher um clipe da galeria.",
            "caption": "Gravar 1 segundo ou escolher da galeria",
        },
        {
            "h3": "Calendário com miniaturas e sequência",
            "p": "Os dias registrados aparecem como fotos no calendário. A sequência ajuda a continuar, e os dias perdidos podem ser preenchidos depois.",
            "items": ["Miniaturas diárias", "Sequência de dias", "Preencher dias passados"],
            "shot": "calendar",
            "alt": "Calendário mensal do Cholog com miniaturas de fotos nos dias registrados.",
            "caption": "Ver o mês como um calendário de fotos",
        },
        {
            "h3": "Juntar clipes em um filme",
            "p": "Junte clipes de 1 segundo de um mês, um ano ou um período escolhido. Adicione legendas e data, depois salve ou compartilhe o filme.",
            "items": ["Mês, ano ou período próprio", "Legendas e data", "Salvar e compartilhar"],
            "shot": "compile",
            "alt": "Tela do Cholog para juntar os clipes deste mês em um filme.",
            "caption": "Juntar um período em um filme",
        },
        {
            "h3": "Rever os filmes prontos",
            "p": "Os filmes juntados ficam na biblioteca. Você pode abrir o resumo de um mês ou ano, salvar ou compartilhar.",
            "items": ["Biblioteca de filmes", "Assistir de novo", "Salvar e compartilhar"],
            "shot": "library",
            "alt": "Biblioteca do Cholog com vídeos mensais prontos para assistir.",
            "caption": "Rever os filmes na biblioteca",
        },
    ],
    "uses_h2": "Usos comuns",
    "uses": [
        ("Vídeo do crescimento do bebê", "Salve 1 segundo do seu filho todo dia e crie um vídeo de crescimento."),
        ("Diário do pet", "Registre o dia a dia do seu cachorro ou gato no calendário e junte os clipes depois."),
        ("Vlog diário e viagem", "Registre viagens, datas a dois ou treinos sem editar um vídeo longo."),
        ("Retrospectiva do ano", "No fim de um mês ou ano, junte os segundos salvos em um filme."),
    ],
    "pricing_h2": "Plano grátis e preços do Cholog Pro",
    "pricing_lead": "Você pode gravar 1 segundo por dia e criar filmes de graça. O Pro adiciona vários projetos, mais clipes, exportação 4K e backup na nuvem.",
    "th_feature": "Recurso",
    "th_free": "Grátis",
    "th_pro": "Cholog Pro",
    "rows": [
        ("Clipes por dia", "1", "Vários"),
        ("Projetos", "Um diário", "Vários projetos"),
        ("Duração do clipe", "1 segundo", "De 0,5 a 3 segundos"),
        ("Exportação", "Juntar, salvar e compartilhar", "Exportação 4K, sem marca-d'água"),
        ("Backup", "Exportar backup ZIP", "Backup no iCloud e Google Drive"),
        ("Anúncios", "Banners e anúncio em tela cheia depois de juntar", "Sem anúncios"),
    ],
    "plans": [
        ("Pro mensal", "$3.99", "Cobrança todo mês"),
        ("Pro anual", "$24.99", "Cerca de $2.08 por mês"),
        ("Pro vitalício", "$49.99", "Pagamento único"),
    ],
    "price_note": "Na Coreia, os preços são ₩3,900, ₩24,000 e ₩49,000. O valor da loja pode mudar conforme o país e os impostos.",
    "privacy_h2": "Seus registros ficam no aparelho",
    "privacy_items": [
        "Fotos, vídeos e notas ficam salvos no seu aparelho por padrão.",
        "A exportação de backup ZIP é grátis.",
        "O Pro pode fazer backup no iCloud ou Google Drive.",
        "Inclui modo escuro, lembrete diário e widget na tela inicial.",
    ],
    "privacy_more": "Veja a política de privacidade para mais detalhes.",
    "faq_h2": "Perguntas frequentes",
    "faq": [
        ("Como funciona um app de 1 segundo por dia?", "Todo dia você escolhe 1 segundo de uma foto ou vídeo, ou grava 1 segundo com a câmera. Depois junta um período em um filme."),
        ("Posso criar um vídeo do crescimento do bebê?", "Sim. Salve 1 segundo do seu filho todo dia e junte um mês ou um ano em um vídeo de crescimento."),
        ("Posso manter um diário do pet?", "Sim. Adicione fotos diárias do seu cachorro ou gato ao calendário e junte os dias que quiser."),
        ("Como faço uma retrospectiva do ano?", "Abra a junção, escolha este ano ou um período próprio, adicione legendas e data, e salve ou compartilhe o filme."),
        ("O Cholog é grátis?", "Sim. O plano grátis permite 1 clipe por dia e a criação de filmes. Ele mostra banners e um anúncio em tela cheia depois de juntar."),
        ("Quanto custa o Cholog Pro?", "Nos EUA, o Pro custa $3.99 por mês, $24.99 por ano ou $49.99 vitalício. Na Coreia, os preços são ₩3,900, ₩24,000 e ₩49,000."),
        ("Onde meus vídeos ficam salvos?", "Por padrão, eles ficam no seu aparelho. Você pode exportar um backup ZIP de graça. O Pro adiciona backup no iCloud ou Google Drive."),
        ("Posso preencher um dia que esqueci?", "Sim. Abra uma data passada e adicione depois 1 segundo de uma foto ou vídeo."),
    ],
    "cta_h2": "Comece pelo segundo de hoje",
    "cta_p": "Baixe o Cholog na App Store e no Google Play.",
    "footer_support": "Suporte",
    "footer_terms": "Termos de uso",
    "footer_privacy": "Política de privacidade",
    "legal_note": "A política de privacidade, os termos e o suporte estão em coreano.",
    "json_name": "Cholog",
    "json_alt": "초록",
    "json_desc": "Um diário em vídeo de 1 segundo por dia que junta os clipes diários em um filme.",
    "offer_free": "Grátis",
    "offer_month": "Pro mensal",
    "offer_year": "Pro anual",
    "offer_life": "Pro vitalício",
    "currency": "USD",
    "prices": ("0", "3.99", "24.99", "49.99"),
}


def hreflang_links() -> str:
    lines = []
    for lang in LANGS:
        lines.append(
            f'<link rel="alternate" hreflang="{lang["hreflang"]}" href="{SITE}{lang["path"]}">'
        )
    lines.append(f'<link rel="alternate" hreflang="x-default" href="{SITE}/">')
    return "\n".join(lines)


def og_locales(current: dict) -> str:
    tags = [f'<meta property="og:locale" content="{current["og"]}">']
    for lang in LANGS:
        if lang["og"] != current["og"]:
            tags.append(f'<meta property="og:locale:alternate" content="{lang["og"]}">')
    return "\n".join(tags)


def picture(shot: str, alt: str, eager: bool = False) -> str:
    if eager:
        srcset = (
            f"/assets/shots/{shot}-390.webp 390w, "
            f"/assets/shots/{shot}-520.webp 520w, "
            f"/assets/shots/{shot}-780.webp 780w"
        )
        fallback = f"/assets/shots/{shot}-780.jpg"
        loading = 'fetchpriority="high"'
        width, height = 780, 1690
    else:
        srcset = f"/assets/shots/{shot}-390.webp 390w"
        fallback = f"/assets/shots/{shot}-390.jpg"
        loading = 'loading="lazy" decoding="async" fetchpriority="low"'
        width, height = 390, 845
    return f'''<picture>
  <source type="image/webp" srcset="{srcset}" sizes="(max-width: 640px) calc(min(280px, 72vw) - 16px), 264px">
  <img src="{fallback}" width="{width}" height="{height}" alt="{esc(alt)}" {loading}>
</picture>'''


def stores(t: dict) -> str:
    return f'''<div class="stores">
  <a class="store-btn" href="{APP_STORE}">{APPLE_SVG}<span><small>{esc(t["store_apple_small"])}</small><strong>{esc(t["store_apple"])}</strong></span></a>
  <a class="store-btn" href="{PLAY}">{PLAY_SVG}<span><small>{esc(t["store_play_small"])}</small><strong>{esc(t["store_play"])}</strong></span></a>
</div>'''


def lang_switcher(current: dict, t: dict) -> str:
    items = []
    for lang in LANGS:
        cur = ' aria-current="page"' if lang["code"] == current["code"] else ""
        items.append(
            f'<a href="{lang["path"]}" lang="{lang["html"]}" hreflang="{lang["hreflang"]}"{cur}>{esc(T[lang["code"]]["native"])}</a>'
        )
    return f'''<details class="lang">
  <summary aria-label="{esc(t["lang_label"])}: {esc(t["native"])}">{esc(t["native"])}</summary>
  <div class="lang-menu">{"".join(items)}</div>
</details>'''


def json_ld(lang: dict, t: dict) -> str:
    url = SITE + lang["path"]
    faq = []
    for q, a in t["faq"]:
        faq.append(
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
        )
    prices = t["prices"]
    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Organization",
                "@id": f"{SITE}/#org",
                "name": "YODAM",
                "email": EMAIL,
                "url": SITE + "/",
            },
            {
                "@type": "WebSite",
                "@id": f"{SITE}/#website",
                "url": SITE + "/",
                "name": "초록 (Cholog)",
                "inLanguage": ["ko", "en", "ja", "de", "fr", "es", "zh-Hant", "pt-BR"],
                "publisher": {"@id": f"{SITE}/#org"},
            },
            {
                "@type": ["MobileApplication", "SoftwareApplication"],
                "@id": f"{SITE}/#app",
                "name": t["json_name"],
                "alternateName": t["json_alt"],
                "description": t["json_desc"],
                "url": url,
                "image": f"{SITE}/assets/icon-512.png",
                "applicationCategory": "MultimediaApplication",
                "operatingSystem": "iOS, Android",
                "inLanguage": ["ko", "en", "ja", "de", "fr", "es", "zh-Hant", "pt-BR"],
                "installUrl": [APP_STORE, PLAY],
                "offers": [
                    {
                        "@type": "Offer",
                        "name": t["offer_free"],
                        "price": prices[0],
                        "priceCurrency": t["currency"],
                        "availability": "https://schema.org/OnlineOnly",
                    },
                    {
                        "@type": "Offer",
                        "name": t["offer_month"],
                        "price": prices[1],
                        "priceCurrency": t["currency"],
                    },
                    {
                        "@type": "Offer",
                        "name": t["offer_year"],
                        "price": prices[2],
                        "priceCurrency": t["currency"],
                    },
                    {
                        "@type": "Offer",
                        "name": t["offer_life"],
                        "price": prices[3],
                        "priceCurrency": t["currency"],
                    },
                ],
                "publisher": {"@id": f"{SITE}/#org"},
            },
            {
                "@type": "FAQPage",
                "@id": f"{url}#faq",
                "inLanguage": lang["html"],
                "mainEntity": faq,
            },
        ],
    }
    return json.dumps(graph, ensure_ascii=False, indent=2)


def render(lang: dict) -> str:
    t = T[lang["code"]]
    url = SITE + lang["path"]
    home = lang["path"]
    nav = "".join(f'<a href="{href}">{esc(label)}</a>' for label, href in t["nav"])
    menu = f'''<details class="menu">
        <summary aria-label="{esc(t["menu_label"])}">{esc(t["menu_label"])}</summary>
        <div class="menu-panel">{nav}</div>
      </details>'''
    steps = "".join(
        f"<li><h3>{esc(h)}</h3><p>{esc(p)}</p></li>" for h, p in t["steps"]
    )
    features = []
    for i, feat in enumerate(t["features"]):
        reverse = " reverse" if i % 2 else ""
        items = "".join(f"<li>{esc(item)}</li>" for item in feat["items"])
        block = f'''<article class="feature-block{reverse}">
  <div>
    <h3>{esc(feat["h3"])}</h3>
    <p>{esc(feat["p"])}</p>
    <ul>{items}</ul>
  </div>
  <figure class="shot">
    <div class="phone">{picture(feat["shot"], feat["alt"])}</div>
    <figcaption>{esc(feat["caption"])}</figcaption>
  </figure>
</article>'''
        if i % 2:
            block = f'''<article class="feature-block reverse">
  <figure class="shot">
    <div class="phone">{picture(feat["shot"], feat["alt"])}</div>
    <figcaption>{esc(feat["caption"])}</figcaption>
  </figure>
  <div>
    <h3>{esc(feat["h3"])}</h3>
    <p>{esc(feat["p"])}</p>
    <ul>{items}</ul>
  </div>
</article>'''
        features.append(block)
    uses = "".join(
        f'<article><h3>{esc(h)}</h3><p>{esc(p)}</p></article>' for h, p in t["uses"]
    )
    rows = "".join(
        f'<tr><th scope="row">{esc(a)}</th><td>{esc(b)}</td><td class="pro">{esc(c)}</td></tr>'
        for a, b, c in t["rows"]
    )
    plans = []
    for i, (name, price, note) in enumerate(t["plans"]):
        reco = " reco" if i == 1 else ""
        plans.append(
            f'<div class="plan{reco}"><p class="name">{esc(name)}</p><p class="price">{esc(price)}</p><p class="note">{esc(note)}</p></div>'
        )
    privacy_items = "".join(f"<li>{esc(item)}</li>" for item in t["privacy_items"])
    faq = "".join(
        f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in t["faq"]
    )
    legal_note = (
        f'    <p class="footer-language">{esc(t["legal_note"])}</p>\n' if t["legal_note"] else ""
    )
    privacy_href = "/privacy.html"
    return f'''<!DOCTYPE html>
<html lang="{lang["html"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{GA_SNIPPET}
{VERIFICATION}
<title>{esc(t["title"])}</title>
<meta name="description" content="{esc(t["description"])}">
<meta name="theme-color" content="#f7f8f6" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#101412" media="(prefers-color-scheme: dark)">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="icon" type="image/png" sizes="64x64" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="canonical" href="{url}">
{hreflang_links()}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(t["brand_full"])}">
<meta property="og:title" content="{esc(t["title"])}">
<meta property="og:description" content="{esc(t["description"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(t["og_alt"])}">
{og_locales(lang)}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(t["title"])}">
<meta name="twitter:description" content="{esc(t["description"])}">
<meta name="twitter:image" content="{SITE}/assets/og-image.png">
<meta name="twitter:image:alt" content="{esc(t["og_alt"])}">
<link rel="preload" as="image" type="image/webp" imagesrcset="/assets/shots/calendar-390.webp 390w, /assets/shots/calendar-520.webp 520w, /assets/shots/calendar-780.webp 780w" imagesizes="(max-width: 640px) calc(min(280px, 72vw) - 16px), 264px" fetchpriority="high">
<link rel="preload" href="/styles.css" as="style">
<link rel="stylesheet" href="/styles.css">
<script type="application/ld+json">
{json_ld(lang, t)}
</script>
</head>
<body>
<a class="skip-link" href="#main">{esc(t["skip"])}</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{home}"><img src="/assets/icon-96.png" width="40" height="40" alt="">{esc(t["brand"])}{" <small>Cholog</small>" if lang["code"]=="ko" else ""}</a>
    <nav class="nav" aria-label="{esc(t["nav_label"])}">
      <div class="nav-links">{nav}</div>
      {lang_switcher(lang, t)}
      {menu}
    </nav>
  </div>
</header>
<main id="main">
  <section class="hero" aria-labelledby="hero-title">
    <div class="wrap">
      <div class="hero-copy">
        <h1 id="hero-title">{esc(t["h1"])}</h1>
        <p class="lead">{esc(t["lead"])}</p>
        {stores(t)}
      </div>
      <figure class="hero-visual">
        <div class="phone">{picture("calendar", t["hero_alt"], eager=True)}</div>
        <figcaption>{esc(t["hero_caption"])}</figcaption>
      </figure>
    </div>
  </section>

  <section class="section section-surface" aria-labelledby="how-title">
    <div class="wrap">
      <div class="section-head"><h2 id="how-title">{esc(t["how_h2"])}</h2></div>
      <ol class="steps">{steps}</ol>
    </div>
  </section>

  <section class="section" id="features" aria-labelledby="features-title">
    <div class="wrap">
      <div class="section-head">
        <h2 id="features-title">{esc(t["features_h2"])}</h2>
        <p>{esc(t["features_lead"])}</p>
      </div>
      {"".join(features)}
    </div>
  </section>

  <section class="section section-surface" aria-labelledby="uses-title">
    <div class="wrap">
      <div class="section-head"><h2 id="uses-title">{esc(t["uses_h2"])}</h2></div>
      <div class="uses">{uses}</div>
    </div>
  </section>

  <section class="section" id="pricing" aria-labelledby="pricing-title">
    <div class="wrap">
      <div class="section-head">
        <h2 id="pricing-title">{esc(t["pricing_h2"])}</h2>
        <p>{esc(t["pricing_lead"])}</p>
      </div>
      <div class="table-scroll">
        <table>
          <thead><tr><th scope="col">{esc(t["th_feature"])}</th><th scope="col">{esc(t["th_free"])}</th><th scope="col" class="pro">{esc(t["th_pro"])}</th></tr></thead>
          <tbody>{rows}</tbody>
        </table>
      </div>
      <div class="plans">{"".join(plans)}</div>
      <p class="fine">{esc(t["price_note"])}</p>
    </div>
  </section>

  <section class="section section-surface" aria-labelledby="privacy-title">
    <div class="wrap">
      <div class="section-head">
        <h2 id="privacy-title">{esc(t["privacy_h2"])}</h2>
        <p>{esc(t["privacy_more"])} <a href="{privacy_href}">{esc(t["footer_privacy"])}</a></p>
      </div>
      <ul class="note-list">{privacy_items}</ul>
    </div>
  </section>

  <section class="section" id="faq" aria-labelledby="faq-title">
    <div class="wrap">
      <div class="section-head"><h2 id="faq-title">{esc(t["faq_h2"])}</h2></div>
      <div class="faq">{faq}</div>
    </div>
  </section>

  <section class="cta" aria-labelledby="cta-title">
    <div class="wrap">
      <h2 id="cta-title">{esc(t["cta_h2"])}</h2>
      <p>{esc(t["cta_p"])}</p>
      {stores(t)}
    </div>
  </section>
</main>
<footer class="site-footer">
  <div class="wrap footer-inner">
    <div>
      <p class="footer-brand">{esc(t["brand"])}</p>
      <a class="footer-mail" href="mailto:{EMAIL}">{EMAIL}</a>
    </div>
    <nav class="footer-links" aria-label="{esc(t["footer_support"])}">
      <a href="/support.html">{esc(t["footer_support"])}</a>
      <a href="/terms.html">{esc(t["footer_terms"])}</a>
      <a href="/privacy.html">{esc(t["footer_privacy"])}</a>
    </nav>
{legal_note}    <p class="footer-copy">© 2026 YODAM</p>
  </div>
</footer>
</body>
</html>
'''


def write_sitemap() -> None:
    urls = []
    alts = "\n".join(
        [
            *[
                f'    <xhtml:link rel="alternate" hreflang="{lang["hreflang"]}" href="{SITE}{lang["path"]}"/>'
                for lang in LANGS
            ],
            f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/"/>',
        ]
    )
    for lang in LANGS:
        urls.append(
            f"""  <url>
    <loc>{SITE}{lang["path"]}</loc>
    <lastmod>2026-12-29</lastmod>
{alts}
  </url>"""
        )
    for path in ("/privacy", "/privacy.html", "/terms", "/terms.html", "/support.html", "/app-ads.txt"):
        urls.append(
            f"""  <url>
    <loc>{SITE}{path}</loc>
    <lastmod>2026-12-29</lastmod>
  </url>"""
        )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )
    (ROOT / "sitemap.xml").write_text(xml, encoding="utf-8")


def write_llms() -> None:
    text = """# 초록 (Cholog)

> 초록(Cholog)은 매일 사진이나 영상에서 1초를 기록하고, 모은 클립을 한 편의 필름으로 합치는 영상 일기 앱입니다. iOS와 Android에서 사용합니다. Cholog is a 1 second a day video diary for iOS and Android. You save one second from a photo or video each day, then join a month, a year, or a custom range into one film.

## Facts

- Name: 초록 in Korean, Cholog in other languages
- Developer: YODAM
- Contact: info@yodams.com
- Package / bundle ID: app.cholog.diary
- Platforms: iOS, Android
- App Store: https://apps.apple.com/app/id6853110525
- Google Play: https://play.google.com/store/apps/details?id=app.cholog.diary
- Official site: https://cholog.yodams.com/
- Languages on the site and in the app listing: Korean, English, Japanese, German, French, Spanish, Traditional Chinese, Portuguese (Brazil)

## How it works

1. Pick 1 second from a photo or video, or shoot 1 second with the camera. A short memo is optional.
2. Recorded days appear as thumbnails on a calendar with a streak count. Missed days can be filled in later.
3. Compile this month, this year, or a custom range into one film with memo captions and date stamps. Save or share the film.

## Features

- 1 second a day from photos or videos
- Short memo
- Calendar with thumbnails and streaks
- Backfill past days
- Compile month, year, or custom range
- Memo captions and date stamps
- Save and share
- Daily reminder
- Home screen widget
- Dark mode
- Data stored on device
- Free ZIP backup export

## Pricing

- Free: 1 clip per day. Banner ads, plus an interstitial after compile.
- Pro: multiple projects, multiple clips per day, clip length 0.5 to 3 seconds, 4K export, no watermark, iCloud or Google Drive backup, no ads.
- Korea: ₩3,900/month, ₩24,000/year (about ₩2,000/month), ₩49,000 lifetime
- US: $3.99/month, $24.99/year, $49.99 lifetime
- Store prices can vary by country and tax.

## Pages

- Korean: https://cholog.yodams.com/
- English: https://cholog.yodams.com/en/
- Japanese: https://cholog.yodams.com/ja/
- German: https://cholog.yodams.com/de/
- French: https://cholog.yodams.com/fr/
- Spanish: https://cholog.yodams.com/es/
- Traditional Chinese: https://cholog.yodams.com/zh-hant/
- Portuguese: https://cholog.yodams.com/pt/
- Privacy (Google Play): https://cholog.yodams.com/privacy
- Privacy (App Store): https://cholog.yodams.com/privacy.html
- Terms: https://cholog.yodams.com/terms.html
- Terms (no extension): https://cholog.yodams.com/terms
- Support: https://cholog.yodams.com/support.html
- app-ads.txt: https://cholog.yodams.com/app-ads.txt
"""
    (ROOT / "llms.txt").write_text(text, encoding="utf-8")


def main() -> None:
    for lang in LANGS:
        html = render(lang)
        if lang["dir"]:
            path = ROOT / lang["dir"] / "index.html"
        else:
            path = ROOT / "index.html"
        path.write_text(html, encoding="utf-8")
        print("wrote", path)
    write_sitemap()
    write_llms()
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\nSitemap: https://cholog.yodams.com/sitemap.xml\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
