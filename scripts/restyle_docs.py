#!/usr/bin/env python3
"""Restyle privacy, terms, support, and 404 without changing legal body copy."""
from __future__ import annotations

import re
from pathlib import Path

from analytics import GA_SNIPPET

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

HEAD_COMMON = HEAD_COMMON.replace(
    '<meta name="theme-color" content="#f7f8f6" media="(prefers-color-scheme: light)">',
    GA_SNIPPET + '\n<meta name="theme-color" content="#f7f8f6" media="(prefers-color-scheme: light)">',
    1,
)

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


PRIVACY_MARKER = "<!-- analytics-privacy -->"


def update_privacy(main: str) -> str:
    """Add analytics disclosures while preserving the existing articles."""
    if PRIVACY_MARKER in main:
        return main

    def replace(old: str, new: str) -> None:
        nonlocal main
        if main.count(old) != 1:
            raise SystemExit(f"privacy text not found or ambiguous: {old}")
        main = main.replace(old, new, 1)

    def add_before(anchor: str, addition: str) -> None:
        replace(anchor, addition + anchor)

    replace(
        '<p class="meta">시행일: 2026년 12월 24일 · 광고 관련 내용 개정: 2026년 12월 28일</p>',
        '<p class="meta">시행일: 2026년 12월 29일</p>',
    )
    purpose_anchor = '      <li><strong>고객 문의 응대</strong>'
    add_before(
        purpose_anchor,
        '      ' + PRIVACY_MARKER + '\n      <li><strong>이용 통계 분석 및 서비스 개선</strong>: 개발자는 웹사이트에서 Google LLC의 Google Analytics를, 앱에서 Google LLC의 Google Firebase Analytics를 사용하여 익명의 이용 통계를 수집합니다. 수집한 정보는 방문과 기능 이용 현황을 파악하고 웹사이트와 앱을 개선하는 데 사용합니다.</li>\n',
    )
    ad_retention = "<li><strong>광고 관련 정보(Google AdMob)</strong>: Google의 광고 데이터 보관 정책에 따라 보관됩니다.</li>\n"
    replace(
        ad_retention,
        ad_retention + "      <li><strong>이용 통계(Google Analytics, Google Firebase Analytics)</strong>: Google Analytics에 설정된 데이터 보관 기간에 따라 보관됩니다.</li>\n",
    )
    add_before(
        "      <li><strong>기기 권한</strong>",
        """      <li><strong>자동으로 수집되는 항목(이용 통계)</strong>
        <ul>
          <li>웹사이트(Google Analytics): 방문한 페이지, 유입 경로, 웹사이트 이용 기록, 쿠키 식별자, 브라우저 및 기기·운영체제 정보, 대략적인 지역</li>
          <li>앱(Google Firebase Analytics): 앱 사용 이벤트, 기기 및 운영체제 정보, 앱 인스턴스 ID, 대략적인 지역</li>
        </ul>
        개발자는 이용자가 기록한 사진·영상·메모·필름을 Google Analytics나 Google Firebase Analytics에 전달하지 않습니다.
      </li>
""",
    )
    add_before(
        '    <h2 id="p5">',
        """    <p class="note mt-10">※ 이용 통계의 국외 이전: Google LLC(미국)는 웹사이트와 앱의 이용 통계 분석을 위해 제3조의 이용 통계 항목을 처리하며, 이 정보는 미국 등 Google이 운영하는 국외 서버로 전송될 수 있습니다. 전송은 이용자가 웹사이트에 방문하거나 앱을 사용할 때 네트워크를 통해 이루어집니다. 보유 기간은 Google의 데이터 보관 정책에 따르며, 수집을 거부하는 방법은 제5조와 제7조에서 확인할 수 있습니다. 자세한 내용은 <a href="https://firebase.google.com/support/privacy" rel="noopener">Firebase 개인정보 및 보안 안내</a>를 참고해 주세요.</p>

""",
    )
    replace(
        """    <p>개발자는 현재 개인정보 처리 업무를 외부 업체에 위탁하고 있지 않습니다. 다만 무료 버전의 앱은 광고 게재를 위해 Google AdMob SDK를 사용합니다.</p>
    <ul>
      <li>위탁받는 자(수탁자): 해당 없음</li>
      <li>위탁하는 업무의 내용: 해당 없음</li>
    </ul>""",
        """    <p>개발자는 이용 통계 분석을 위해 다음과 같이 개인정보 처리 업무를 위탁하고 있습니다. 무료 버전의 앱은 이와 별도로 광고 게재를 위해 Google AdMob SDK를 사용합니다.</p>
    <ul>
      <li>위탁받는 자(수탁자): Google LLC (Google Analytics, Google Firebase Analytics)</li>
      <li>위탁하는 업무의 내용: 웹사이트 방문 및 앱 사용 통계의 수집과 분석</li>
    </ul>""",
    )
    replace(
        "웹사이트는 방문 통계 분석 도구나 광고를 사용하지 않습니다.</p>",
        """웹사이트는 광고를 게재하지 않습니다.</p>
    <p><strong>자동 수집 장치(쿠키 등)의 사용</strong>: 공식 웹사이트는 Google LLC의 Google Analytics 쿠키를 사용하여 방문 페이지와 유입 경로 등 익명의 방문 통계를 수집합니다. 앱은 Google LLC의 Google Firebase Analytics를 사용하여 앱 인스턴스 ID를 기준으로 익명의 사용 통계를 수집합니다.</p>
    <p>웹사이트의 쿠키 수집을 원하지 않으면 브라우저 설정에서 쿠키 저장을 거부하거나 저장된 쿠키를 삭제할 수 있습니다. <a href="https://tools.google.com/dlpage/gaoptout?hl=ko" rel="noopener">Google Analytics 차단 브라우저 부가기능</a>을 설치하여 Google Analytics의 정보 수집을 거부할 수도 있습니다.</p>""",
    )
    add_before(
        "      <li>권리 행사는 정보주체의 법정대리인이나 위임을 받은 자 등 대리인을 통하여 할 수 있습니다.</li>",
        """      <li><strong>이용 통계 수집 제한</strong>: 웹사이트에서는 제5조에 안내된 브라우저 쿠키 설정이나 Google Analytics 차단 브라우저 부가기능을 사용할 수 있습니다. 앱에서는 Android 기기의 설정에서 광고 ID를 재설정하거나 삭제할 수 있고, iPhone에서는 설정 &gt; 개인정보 보호 및 보안 &gt; 추적에서 광고 추적을 제한할 수 있습니다. 광고 ID를 재설정하거나 추적을 제한해도 앱 인스턴스 ID를 이용한 사용 통계 수집이 모두 중단되지는 않습니다. 앱을 삭제하면 해당 기기에서 더 이상 사용 통계가 전송되지 않으며, 이미 수집된 이용 통계의 삭제나 처리 중단은 <a href="mailto:info@yodams.com">info@yodams.com</a>으로 요청할 수 있습니다.</li>
""",
    )
    replace(
        "이 개인정보처리방침은 2026년 12월 24일부터 적용됩니다.",
        "이 개인정보처리방침은 2026년 12월 29일부터 적용됩니다.",
    )
    replace(
        "2026년 12월 28일 Google AdMob 광고 및 광고 ID 처리 관련 내용 추가.</li>",
        "2026년 12월 28일 Google AdMob 광고 및 광고 ID 처리 관련 내용 추가. 2026년 12월 29일 Google Analytics 및 Google Firebase Analytics 이용 관련 내용 추가.</li>",
    )
    return main

def restyle(path: Path, title: str, description: str, canonical: str, current: str) -> None:
    html = path.read_text(encoding="utf-8")
    main = extract_main(html)
    if current == "privacy":
        main = update_privacy(main)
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
