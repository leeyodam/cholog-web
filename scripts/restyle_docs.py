#!/usr/bin/env python3
"""Restyle privacy, terms, support, and 404 without changing legal body copy."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://cholog.yodams.com"

HEAD_COMMON = """<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#f7f8f6" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#101412" media="(prefers-color-scheme: dark)">
<meta name="referrer" content="strict-origin-when-cross-origin">
<link rel="icon" type="image/png" sizes="64x64" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta property="og:image" content="https://cholog.yodams.com/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="초록 앱의 사진 캘린더 화면과 하루 1초 영상 일기 소개">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://cholog.yodams.com/assets/og-image.png">
<link rel="stylesheet" href="/styles.css">"""

HEADER = """<a class="skip-link" href="#main">본문으로 건너뛰기</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/"><img src="/assets/icon-96.png" width="40" height="40" alt="">초록 <small>Cholog</small></a>
    <nav class="nav" aria-label="주요 메뉴">
      <div class="nav-links">
        <a href="/#features">기능</a>
        <a href="/support.html"{support_cur}>지원</a>
        <a href="/privacy.html"{privacy_cur}>개인정보처리방침</a>
        <a href="/terms.html"{terms_cur}>이용약관</a>
      </div>
      <details class="menu">
        <summary aria-label="메뉴">메뉴</summary>
        <div class="menu-panel">
          <a href="/#features">기능</a>
          <a href="/support.html"{support_cur}>지원</a>
          <a href="/privacy.html"{privacy_cur}>개인정보처리방침</a>
          <a href="/terms.html"{terms_cur}>이용약관</a>
        </div>
      </details>
    </nav>
  </div>
</header>"""

FOOTER = """<footer class="site-footer">
  <div class="wrap footer-inner">
    <div>
      <p class="footer-brand">초록</p>
      <a class="footer-mail" href="mailto:info@yodams.com">info@yodams.com</a>
    </div>
    <nav class="footer-links" aria-label="바닥글 메뉴">
      <a href="/">홈</a>
      <a href="/support.html">지원</a>
      <a href="/terms.html">이용약관</a>
      <a href="/privacy.html">개인정보처리방침</a>
    </nav>
    <p class="footer-copy">© 2026 YODAM</p>
  </div>
</footer>"""


def extract_main(html: str) -> str:
    m = re.search(r"<main[\s\S]*?</main>", html)
    if not m:
        raise SystemExit("main not found")
    main = m.group(0)
    main = main.replace('class="wrap" style="max-width: 860px"', 'class="wrap doc-wrap"')
    main = main.replace('class="wrap" style="max-width:860px"', 'class="wrap doc-wrap"')
    main = main.replace('class="wrap" class="doc-wrap"', 'class="wrap doc-wrap"')
    main = main.replace(' style="margin-top:10px"', ' mt-10')
    main = main.replace(' style="margin-top:12px"', ' mt-12')
    main = main.replace(' style="margin-top:16px"', ' mt-16')
    main = re.sub(r'class="([^"]*)"', lambda m: 'class="' + m.group(1).replace(' mt-10', ' mt-10').replace(' mt-12', ' mt-12') + '"', main)
    # attach spacing classes that were previously inline styles
    main = main.replace('class="table-scroll" mt-12', 'class="table-scroll mt-12"')
    main = main.replace('class="note" mt-10', 'class="note mt-10"')
    main = main.replace('class="note" mt-12', 'class="note mt-12"')
    main = main.replace('<p mt-12>', '<p class="mt-12">')
    main = main.replace('<p mt-16>', '<p class="mt-16">')
    return main


def page(title: str, description: str, canonical: str, current: str, main: str, robots: str = "index, follow") -> str:
    header = HEADER.format(
        support_cur=' aria-current="page"' if current == "support" else "",
        privacy_cur=' aria-current="page"' if current == "privacy" else "",
        terms_cur=' aria-current="page"' if current == "terms" else "",
    )
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
{HEAD_COMMON}
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="초록 (Cholog)">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{description}">
</head>
<body>
{header}
{main}
{FOOTER}
</body>
</html>
"""


def restyle(path: Path, title: str, description: str, canonical: str, current: str) -> None:
    html = path.read_text(encoding="utf-8")
    main = extract_main(html)
    path.write_text(page(title, description, canonical, current, main), encoding="utf-8")
    print("restyled", path)


def main() -> None:
    restyle(
        ROOT / "privacy.html",
        "개인정보처리방침 | 초록 1초 영상 일기 앱",
        "초록 1초 영상 일기 앱의 개인정보처리방침입니다. 기록은 기본적으로 기기에 저장되고, 백업은 이용자 본인의 Google Drive 또는 iCloud에 저장됩니다.",
        f"{SITE}/privacy.html",
        "privacy",
    )
    restyle(
        ROOT / "terms.html",
        "이용약관 | 초록 1초 영상 일기 앱",
        "초록 1초 영상 일기 앱 이용약관입니다. 무료와 Pro 구독, 자동 갱신 해지, 환불 기준을 안내합니다.",
        f"{SITE}/terms.html",
        "terms",
    )
    restyle(
        ROOT / "support.html",
        "지원 | 초록 1초 영상 일기 앱",
        "초록 고객지원. 백업과 복원, 구독 해지, 환불, 구매 복원 방법과 문의 이메일 info@yodams.com을 안내합니다.",
        f"{SITE}/support.html",
        "support",
    )
    (ROOT / "privacy" / "index.html").write_text((ROOT / "privacy.html").read_text(encoding="utf-8"), encoding="utf-8")
    (ROOT / "terms" / "index.html").write_text((ROOT / "terms.html").read_text(encoding="utf-8"), encoding="utf-8")

    not_found = f"""<!DOCTYPE html>
<html lang="ko">
<head>
{HEAD_COMMON}
<title>페이지를 찾을 수 없어요 | 초록</title>
<meta name="robots" content="noindex">
</head>
<body>
<a class="skip-link" href="#main">본문으로 건너뛰기</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/"><img src="/assets/icon-96.png" width="40" height="40" alt="">초록 <small>Cholog</small></a>
  </div>
</header>
<main id="main" class="doc">
  <div class="wrap doc-wrap">
    <h1>페이지를 찾을 수 없어요</h1>
    <p class="muted mt-14">주소가 바뀌었거나 잘못 입력되었을 수 있어요.</p>
    <p class="mt-20"><a href="/">홈으로 가기</a> · <a href="/support.html">지원</a> · <a href="/privacy.html">개인정보처리방침</a> · <a href="/terms.html">이용약관</a></p>
  </div>
</main>
{FOOTER}
</body>
</html>
"""
    (ROOT / "404.html").write_text(not_found, encoding="utf-8")
    print("wrote 404")


if __name__ == "__main__":
    main()
