# lecture-harness — 디자인 규칙 (DESIGN.md)

> 단일 정적 페이지 `index.html` 의 인라인 CSS `:root` 토큰과 컴포넌트 규칙. 화면 변경은 이 문서의 토큰 안에서 한다.
> 최종 갱신: 2026-12-25

## 색 (Color)

- **배경·표면**: `--ink #0b0b0d`(본문 배경) · `--ink8 #111114`(행·보드 안쪽) · `--ink7 #17171b`(카드·문의 상자) · `--line #2a2a31`(헤어라인·테두리)
- **글자**: `--paper #f2efe6`(본문) · `--muted #8e8a80`(보조 설명) · 보조 투명선 `rgba(242,239,230,.06/.08/.1)`
- **강조**: `--flare #a288f2`(버튼·링크·섹션 번호·아이콘·포커스 링)
- **상태**: `--ok #6ee7a8` · `--warn #ffc857` · `--bad #ff6b6b` — 강의 실습 화면의 상태 표시에만 쓰고 랜딩 본문 강조에는 쓰지 않는다.
- 새 색은 `:root` 변수로만 추가한다. 하드코딩 hex 금지.

## 글꼴 (Font)

- 글꼴 가족: `Inter, Pretendard, system-ui, -apple-system, "Segoe UI", sans-serif` — 웹폰트를 내려받지 않고 시스템 글꼴 폴백만 쓴다(외부 요청 0 원칙).
- 코드·모노: `ui-monospace, SFMono-Regular, Menlo, monospace`, `.86em`.
- 크기 단계: h1 `52px`(모바일 38 → 31px) · h2 `34px`(28 → 24px) · h3 `19~24px` · 카드 제목 `15~16px` · 본문 `13.5~14.5px`(line-height 1.6~1.7) · 라벨·캡션 `11~12.5px`.
- 굵기: 600(라벨·요약) · 700(버튼·강조) · 800/850(로고·h1·큰 수치). 자간은 큰 제목 `-.03em`, 영문 라벨은 `.12~.14em` 대문자.

## 간격 (Spacing)

- 2·4·8px 배수를 기본 눈금으로 쓴다: 패딩 `6/10/12/14/18/20/22/24px`, 간격 `gap 10~44px`.
- 컨테이너 `.wrap{max-width:1120px; margin:0 auto; padding:0 24px}` — 520px 이하에서 좌우 `16px`.
- 섹션 상하 여백은 `section` 공통 패딩, 900px 이하 `56px`, 520px 이하 `44px`. 히어로는 `padding:84px 0 64px`(900px 이하 상단 52px).
- 반경: 행·버튼 `10px` · 카드 `14px` · 알약(태그·아이콘·eyebrow) `999px`/`8px`.

## 컴포넌트 (Component)

- **버튼 `.btn` / `.btn.ghost`**: 배경 `--flare` + 글자 `--ink`, 굵기 700, `padding:12px 18px`, 반경 10px. ghost 는 투명 배경 + `--line` 테두리. hover 는 밝기 +6% 또는 테두리 `--flare`, 520px 이하 `10px 14px`·13px.
- **상단 내비 `nav`**: 로고 + 섹션 앵커(`#curriculum #who #track #speaker #faq`) + 강의 문의 버튼. 900px 이하에서 `.navlinks` 숨김.
- **카드 `.card` · `.mod` · `.cbox` · `.review`**: 배경 `--ink7` 또는 `--ink8`, 1px `--line`, 반경 14px, 안쪽 여백 16~24px.
- **접이식 `.ver` · `.faq`**: `<details>/<summary>`, `summary:after` 로 `+` 표시, 열림 상태는 기본 브라우저 동작.
- **상태**: 기본 · hover(`--flare` 테두리·밑줄) · 초점(`:focus-visible` 2px `--flare`, offset 3px) · 모바일(≤900px · ≤520px 두 단계). 로딩·오류 상태는 없다(정적 HTML).

## 접근성 (Accessibility)

- WCAG AA 본문 4.5:1 기준 계산값: `--paper`/`--ink` **17.10:1** · `--muted`/`--ink` **5.71:1** · `--muted`/`--ink7` **5.19:1** · `--flare`/`--ink` **6.87:1** · `--ink`/`--flare`(버튼 글자) **6.87:1** — 2026-12-25 실측.
- `:focus-visible` 2px `--flare` 실선 + `outline-offset:3px`, 본문 건너뛰기 링크 `.skip`(포커스 시 노출).
- 시맨틱 구조: `nav[aria-label="주요"]` · `header` · `main#main` · `section[aria-labelledby]` · `footer`, 페이지에 `h1` 하나.
- 이미지 대체 텍스트: 프로필 사진 `alt="송창기 프로필 사진 — 국가기록원 기록관리교육센터 인공지능 담당"`, 실적 보드 `aria-label` 요약.
- `prefers-reduced-motion: reduce` 에서 `scroll-behavior:auto`, 외부로 나가는 링크는 `rel="noopener"`.
