---
name: verify
description: "lecture-harness 변경이 실제로 동작하는지 E2E로 확인한다. 정적 점검 빌드 → 로컬 HTTP 서버 실행 → 실제 요청과 응답 내용 확인 → ready_ms 수치 목표 비교. 파일만 열어보고 통과라고 말하지 않는다."
---

# verify — 실제로 돌려서 확인한다

`index.html` 을 고쳤다고 말하기 전에 이 스킬을 쓴다. 절차와 수치는 같은 폴더의 `verify.recipe.json` 에 있다.

## 규칙

1. 레시피의 `build` → `launch` → `checks` 순서대로 **실제로 실행**한다. 파일을 읽어보거나 마크업만 세는 것으로 대신하지 않는다.
2. 한 번에 돌리려면: `python3 <툴킷>/skills/agentic-repo-standard/scripts/repo_standard.py run --project . --out out/verify`
3. **건너뜀(skip)은 통과가 아니다.** 서버가 안 떴거나 확인을 못 했으면 FAIL 로 보고한다.
4. `budgets` 의 `ready_ms` 를 넘으면 FAIL 이다. `ci_p90_minutes` 처럼 이 레시피가 직접 못 재는 목표는 «못 쟀다(미측정)» 고 보고하고 통과로 세지 않는다.
5. 실패하면 고치고 `checks` 를 다시 돌린다. 결과는 `verify-report.json` 에 남는다.

## 이 저장소의 확인 항목

- 빌드: 이 저장소는 빌드 도구 없이 정적 HTML 1장이다 — `node` 없이 `python3` 로 `index.html` 의 UTF-8 판독·문서 구조·필수 파일 존재만 점검한다.
- 서빙: `python3 -m http.server 8080 --bind 127.0.0.1 --directory .` 로 로컬에서 GitHub Pages 와 같은 루트 서빙을 흉내 낸다. 포트 8080 이 막혀 있으면 레시피의 포트를 바꾼다.
- 확인: `/` 와 `/index.html` 200 · 프로필 이미지 200(57,882 B — 로컬 `http.server` 는 webp MIME 을 `application/octet-stream` 으로 주므로 상태코드·바이트 수로 확인하고, 운영 Pages 의 `image/webp` 는 배포 확인에서 따로 본다) · 페이지 제목과 절 id 7개(`top·curriculum·who·track·speaker·faq·contact`) · 외부 요청 0건(원격 script·stylesheet·img·font 없음).
- 수치 목표: `ready_ms` <= 1500 · `ci_p90_minutes` <= 5(미측정, CI 결과로 따로 확인).

## 수치 목표

`budgets` 는 레시피를 고칠 때만 바꾼다. 바꾸면 이유를 한 줄 적는다(예: 로컬 장비 특성상 ready_ms 여유).
