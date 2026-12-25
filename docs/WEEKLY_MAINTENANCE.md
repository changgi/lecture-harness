# 주간 유지보수 (WEEKLY_MAINTENANCE.md)

> 매주 한 번, 사람이 아니라 **에이전트가 돌려도 되는** 점검 목록. 결과는 숫자로 적는다(예: "35,403 → 35,403 B").
> 규칙: 읽고 재는 것만 자동으로 한다. **커밋 · 푸시 · 배포 · 삭제는 사람의 승인 뒤에** 한다.
> 대상: `changgi/lecture-harness` 단일 정적 페이지(`index.html` + 이미지 1장 + 표준 문서).
> 최종 갱신: 2026-12-25

## 체크리스트

- [ ] **죽은 코드(dead code)** — `index.html` 인라인 `<style>` 의 선택자 중 HTML 클래스·id 어디에도 없는 규칙 수와 줄 수
- [ ] **안 쓰는 의존성** — `package.json` · `requirements.txt` 없음(의존성 0). 있다면 한 번도 쓰지 않는 패키지
- [ ] **불안정 테스트(flaky)** — `verify.recipe.json` `run` 을 3번 돌려 `verdict` 와 `ready_ms` 가 같은지 확인하고 다른 값을 표시
- [ ] **CI 시간** — GitHub Actions `CI` 와 `pages-build-deployment` 의 최근 실행 시간(초)과 지난주 대비 증감
- [ ] **번들 · 저장소 용량** — `index.html` 35,403 B + `assets/profile-bw-square.webp` 57,882 B = 93,285 B 와 큰 파일 TOP 3
- [ ] **문서 최신화** — README · PRODUCT.md · DESIGN.md · SECURITY.md 의 용량 · 수치 · 링크가 `index.html` 과 실제 배포와 맞나
- [ ] **의존성 · 보안** — `lint` RS-10 비밀·개인정보 패턴 0, `index.html` 외부 요청(원격 script·stylesheet·img·font) 0건, 외부 링크 `rel="noopener"`
- [ ] **남겨 둔 표시** — `index.html`·문서의 TODO · FIXME · 임시 주석 개수와 늘어난 것
- [ ] **크래시 · 오류 로그** — GitHub Pages 빌드 실패·404 수, `https://harness.archives.ai.kr/` 응답 코드와 인증서 만료일

## 보고 형식

| 항목 | 지난주 | 이번 주 | 조치(했나 / 사람이 정할 것) |
|---|---|---|---|
| index.html B | 35,403 | 35,403 | 변경 없음 |
| 외부 요청 수 | 0 | 0 | 유지 |
| lint 점수 | 18.0 | 100.0 | 표준 문서 보완 |
