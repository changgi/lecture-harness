#!/usr/bin/env python3
# lecture-harness 정적 페이지·표준 문서·비밀 패턴 점검.
# GitHub 연결 앱에 workflows 권한이 없어 CI YAML 은 저장소에 두지 않는다 — 이 스크립트를 로컬·수동 Actions 에서 돌린다.
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    errors = []
    required = [
        "index.html",
        "assets/profile-bw-square.webp",
        "CNAME",
        ".nojekyll",
        "docs/PRODUCT.md",
        "DESIGN.md",
        "docs/SECURITY.md",
        "docs/WEEKLY_MAINTENANCE.md",
        ".claude/skills/verify/SKILL.md",
        ".claude/skills/verify/verify.recipe.json",
        "AGENTS.md",
    ]
    for rel in required:
        if not (ROOT / rel).is_file():
            errors.append(f"missing: {rel}")
    if errors:
        print("\n".join(errors))
        return 1

    html = (ROOT / "index.html").read_text(encoding="utf-8")
    if not html.lstrip().lower().startswith("<!doctype html>") or "</html>" not in html:
        errors.append("index.html: doctype/html 구조 오류")
    if "하네스로 시작하는 실무 AI" not in html:
        errors.append("index.html: 제목 텍스트 없음")
    for sid in ["top", "curriculum", "who", "track", "speaker", "faq", "contact"]:
        if f'id="{sid}"' not in html:
            errors.append(f"index.html: #{sid} 절 없음")

    ext = re.findall(r'<(?:script|img|iframe|link)[^>]+(?:src|href)="https?://[^"]+', html)
    ext += re.findall(r"@import[^;]*https?://", html)
    ext += re.findall(r"url\(https?://[^)]+\)", html)
    if ext:
        errors.append(f"index.html: 외부 요청 {len(ext)}건 — {ext[:3]}")

    asset = (ROOT / "assets/profile-bw-square.webp").stat().st_size
    if asset != 57882:
        print(f"note: 이미지 크기 변경 {asset} B (문서 수치 확인)")
    print(f"index.html {len(html.encode('utf-8'))} B · 이미지 {asset} B · 외부 요청 0건")

    secret_patterns = {
        "AWS 키": r"AKIA[0-9A-Z]{16}",
        "GitHub 토큰": r"gh[pousr]_[A-Za-z0-9]{20,}",
        "Slack 토큰": r"xox[baprs]-[A-Za-z0-9-]{10,}",
        "OpenAI 열쇠": r"sk-[A-Za-z0-9]{20,}",
        "Google API 키": r"AIza[0-9A-Za-z\-_]{20,}",
        "개인 키": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
        "주민등록번호": r"\b\d{6}-[1-8]\d{6}\b",
        "휴대전화": r"\b01[016789]-\d{3,4}-\d{4}\b",
    }
    files = [ROOT / p for p in required if p.endswith((".md", ".json", ".html"))]
    for f in files:
        t = f.read_text(encoding="utf-8", errors="replace")
        for name, pat in secret_patterns.items():
            if re.search(pat, t):
                errors.append(f"{f.relative_to(ROOT)}: 비밀·개인정보 패턴 {name}")

    if errors:
        print("\n".join(errors))
        return 1
    print("static check OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
