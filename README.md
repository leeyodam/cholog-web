# 초록(Cholog) 공식 웹사이트

하루 1초 영상 일기 앱 **초록(Cholog)** 의 공식 랜딩 페이지, 이용약관, 개인정보처리방침, 지원 페이지입니다.
GitHub Pages로 게시하며 주소는 <https://cholog.yodams.com/> 입니다.

| 파일 | 내용 |
| --- | --- |
| `index.html`, `en/`, `ja/`, `de/`, `fr/`, `es/`, `zh-hant/`, `pt/` | 언어별 랜딩 페이지 (기능, 요금, FAQ, JSON-LD) |
| `DESIGN.md` | 사이트 디자인 토큰 |
| `scripts/build_site.py` | 언어별 랜딩 페이지, sitemap, robots.txt, llms.txt, llms-full.txt 생성 |
| `terms.html`, `terms/index.html` | 이용약관. 앱의 `https://cholog.yodams.com/terms` 링크를 위해 `terms/index.html` 사본을 둡니다. |
| `privacy.html`, `privacy/index.html` | 개인정보처리방침. Google Play는 `https://cholog.yodams.com/privacy`, App Store는 `https://cholog.yodams.com/privacy.html`을 씁니다. 두 주소 모두 HTTP 200으로 같은 방침을 보여 주도록 루트 `privacy.html`과 `privacy/index.html`을 함께 둡니다. |
| `support.html` | 지원 및 자주 묻는 질문 |
| `404.html` | 없는 주소 안내 |
| `styles.css`, `assets/` | 공통 스타일, 아이콘, OG 이미지 |
| `CNAME` | 사용자 도메인 `cholog.yodams.com` |
| `robots.txt`, `sitemap.xml`, `llms.txt`, `llms-full.txt` | 검색엔진·AI 검색(GEO)용 파일 |
| `.nojekyll` | GitHub Pages의 Jekyll 처리 비활성화 |

약관이나 개인정보처리방침을 수정하면 `.html` 파일과 폴더 안 `index.html` 사본을 함께 바꿔 주세요.

```bash
cp terms.html terms/index.html
cp privacy.html privacy/index.html
```

## GitHub Pages 설정

1. 저장소 **Settings → Pages**
2. Source: **Deploy from a branch**, Branch: `main`, 폴더: `/ (root)`
3. Custom domain: `cholog.yodams.com`

## DNS 설정

도메인 DNS 관리 화면(yodams.com, AWS Route 53)에서 다음 레코드를 추가합니다.

| 유형 | 이름 | 값 |
| --- | --- | --- |
| CNAME | `cholog` | `leeyodam.github.io` |

DNS 확인이 끝나면 **Settings → Pages → Enforce HTTPS** 를 켭니다.

## 로컬에서 확인하기

```bash
python -m http.server 8000
```

## 문의

info@yodams.com
