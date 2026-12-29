# Design tokens

초록(Cholog) 공식 사이트의 시각 규칙입니다.

## Color

| Token | Light | Dark | Use |
| --- | --- | --- | --- |
| `--bg` | `#f7f8f6` | `#101412` | Page background |
| `--surface` | `#eef2ee` | `#1a211c` | Alternate sections |
| `--raised` | `#ffffff` | `#171d19` | Tables, menus, plans |
| `--ink` | `#142018` | `#f2f5f3` | Body text |
| `--muted` | `#4a554e` | `#b7c0ba` | Secondary text |
| `--line` | `#d5ddd7` | `#2c3831` | Borders |
| `--green` | `#0a7f42` | `#7ddba4` | Brand accent |
| `--green-ink` | `#086a37` | `#7ddba4` | Links and Pro labels |
| `--btn` | `#0a7f42` | `#0a7f42` | Primary buttons |
| `--store` | `#142018` | `#f2f5f3` | Store buttons |

Dark mode follows `prefers-color-scheme`. Contrast for body and muted text is at least 4.5:1.

## Type

- Family: system UI fonts with CJK fallbacks (`Apple SD Gothic Neo`, `Malgun Gothic`, `Noto Sans KR`, `Noto Sans CJK KR`, `Noto Sans JP`, `Noto Sans CJK JP`, `Noto Sans TC`, `Noto Sans CJK TC`, `Hiragino Sans`, `PingFang TC`)
- Body: `clamp(1rem, 0.96rem + 0.2vw, 1.0625rem)`, line-height `1.65`
- Small: `0.9375rem`
- H1: `clamp(2rem, 1.35rem + 2.6vw, 3.25rem)`
- H2: `clamp(1.5rem, 1.25rem + 1.1vw, 2rem)`
- H3: `clamp(1.125rem, 1.05rem + 0.3vw, 1.25rem)`
- Body line length: `66ch`
- Korean: `word-break: keep-all`, `overflow-wrap: anywhere`, `line-break: strict`
- Japanese and Traditional Chinese: `word-break: auto-phrase`, `line-break: strict`
- Headings: `text-wrap: balance`. Paragraphs: `text-wrap: pretty`

## Layout

- Content width: `1080px`
- Header height: `72px`
- Tap targets: at least `48px`
- Hero: heading, short lead, store buttons, then the product screenshot
- Header: one line on desktop and mobile. Mobile uses the language switcher and a compact menu.
- Radius: `16px` cards, `32px` phone frames

## Motion

- Duration: `180ms`
- Easing: `ease-out`
- Properties: `transform`, `opacity`, `color`, `background-color`
- `prefers-reduced-motion: reduce` turns motion off
