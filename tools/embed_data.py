#!/usr/bin/env python3
"""data.json 을 index.html 의 내장 폴백 블록에 그대로 복사한다.

    python3 tools/embed_data.py

정기 발행이 data.json 에 새 회차를 추가한 뒤 이 스크립트를 돌려 커밋하면
data.json 을 못 읽는 상황(파일 직접 열기·오프라인 첫 실행)에서도
최신 내용이 화면에 나온다. 스크립트를 건너뛰어도 index.html 은
data.json 을 먼저 읽으므로 온라인에서는 항상 최신이다.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data.json")
HTML = os.path.join(ROOT, "index.html")

OPEN = '<script id="embedded-data" type="application/json">'
CLOSE = "</script>"


def main() -> int:
    with open(DATA, encoding="utf-8") as f:
        data = json.load(f)

    posts = data.get("posts", [])
    ids = [p.get("id") for p in posts]
    if len(ids) != len(set(ids)):
        print("data.json: 중복된 post id 가 있습니다", file=sys.stderr)
        return 1

    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))

    with open(HTML, encoding="utf-8") as f:
        html = f.read()

    pattern = re.compile(re.escape(OPEN) + r".*?" + re.escape(CLOSE), re.S)
    if not pattern.search(html):
        print("index.html 에서 embedded-data 블록을 찾지 못했습니다", file=sys.stderr)
        return 1

    new = pattern.sub(lambda _m: OPEN + payload + CLOSE, html, count=1)
    if new == html:
        print("이미 최신입니다 (변경 없음)")
        return 0

    with open(HTML, "w", encoding="utf-8") as f:
        f.write(new)
    print(f"index.html 내장 데이터 갱신 · {len(posts)}회차 · {len(payload):,} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
