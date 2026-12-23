# lecture-harness — 「하네스로 시작하는 실무 AI」 특강 랜딩

공개 URL: **https://harness.archives.ai.kr/**

기관 맞춤 생성형 AI 특강 상품화 랜딩(단일 HTML, 외부 요청 0). 원본: `deliverables/lecture-product-20261224/landing/`.

## 구성
- `index.html` — 랜딩 본문 (인라인 CSS·JS, 상대경로 이미지 1장)
- `assets/profile-bw-square.webp` — 강사 프로필 사진
- `CNAME` — `harness.archives.ai.kr`
- `.nojekyll` — Jekyll 처리 없이 정적 파일 그대로 서빙

## 배포 방법
- 호스팅: GitHub Pages (`main` 브랜치 루트, `Enforce HTTPS`)
- DNS: Cloudflare `archives.ai.kr` 존에 `CNAME harness → changgi.github.io` (DNS only)
- 갱신: 이 저장소 `main`에 파일을 푸시하면 Pages가 자동 반영

## 관계
- 기존 `https://lecture.archives.ai.kr/`(강연 허브, `changgi/archive-ai-conf`)는 그대로 유지한다.
- 문의 링크는 `changgi.archives.ai.kr` 포트폴리오 의뢰 폼으로 연결된다.
