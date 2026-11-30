# 🛒 쿠팡파트너스 SNS 현황판

쿠팡파트너스 SNS 자동 발행(네이버 블로그 `베컴NO7` · 스레드 `@lee_kh21` · 인스타그램 `@lee_kh21`)의
회차별 상품·가격·링크를 한 화면에서 보는 iPhone용 PWA 현황판입니다.

- 저장소: https://github.com/momlee/Coupangsns
- 라이브: Netlify에 연결하면 `https://<site>.netlify.app` (연결 후 주소 기입)
- 발행 일정: **화·금 09:00 · 13:00 · 17:00 · 21:00** (주 2일, 하루 4회)
- 현재 수록: 6회차 (2026-11-26 1~2회차, 2026-11-27 1~4회차)

## 화면 구성

| 영역 | 내용 |
| --- | --- |
| 헤더 | 제목, 일정 배지(`화·금 09·13·17·21시`), **다음 발행** 시각, 마지막 업데이트 |
| KPI | 총 발행 회차 / 채널 발행 수(블로그·스레드·인스타) / 카테고리 종수 / 평균 할인율 |
| 필터 | 검색(상품명·카테고리·스펙), 날짜 칩, 카테고리 칩 |
| 카드 | 회차·발행일시·카테고리, 상품명, 핵심 스펙, 정가→판매가·할인율, **쿠팡 / 블로그 / 스레드 / 인스타** 바로가기 |
| 푸터 | 대가성 문구 |

카드는 최신 회차가 위로 오도록 정렬되고, 날짜별로 묶여 표시됩니다.

## 파일

```
index.html            화면 전체(HTML+CSS+JS, 외부 라이브러리 없음)
data.json             회차 데이터(원본) — 새 회차는 여기에만 추가
manifest.webmanifest  PWA 매니페스트 (standalone, 아이콘)
sw.js                 서비스 워커 — 네트워크 우선, 실패 시 캐시
icon.svg              512 벡터 아이콘
icon-180.png          apple-touch-icon (iOS 홈 화면)
icon-192.png          매니페스트 아이콘
icon-512.png          매니페스트 아이콘
tools/embed_data.py   data.json → index.html 내장 폴백 복사
tools/make_icons.py   아이콘 PNG 재생성
```

`index.html`은 `./data.json?t=<timestamp>`를 먼저 읽고, 실패하면 파일에 내장된
같은 데이터로 그립니다. 그래서 `data.json`만 갱신해도 온라인 화면은 항상 최신입니다.

## 새 회차 추가 (정기 발행이 하는 일)

1. `data.json`의 `posts` 배열 **맨 앞**에 항목을 추가합니다.

```json
{
  "id": "20261201-1",
  "round": 7,
  "dayRound": 1,
  "date": "2026-12-01",
  "time": "09:00",
  "publishedAt": "2026-12-01T09:00:00+09:00",
  "emoji": "💧",
  "product": "상품명 그대로",
  "category": "생활가전",
  "categorySlug": "appliance",
  "spec": "핵심 스펙 · 세 줄 이내",
  "listPrice": 49500,
  "salePrice": 22800,
  "discountPct": 53,
  "note": "로켓배송 · 내일 도착",
  "reviews": "5.1만 개",
  "links": {
    "coupang": "https://link.coupang.com/a/xxxx",
    "blog": "https://blog.naver.com/beckhamno777/2244xxxxxxx",
    "threads": "https://www.threads.com/@lee_kh21/post/xxxx",
    "instagram": "https://www.instagram.com/p/xxxx/"
  },
  "channels": { "blog": true, "threads": true, "instagram": true }
}
```

2. 아래 두 값을 갱신합니다.
   - `updatedAt` — 헤더의 "마지막 업데이트"
   - `posts` 정렬은 `publishedAt` 기준이므로 순서는 자유
3. 새 카테고리면 `categories`에 `{ "slug", "label", "color" }`를 추가합니다.
   (없으면 회색 `기타`로 표시됩니다)
4. 내장 폴백까지 맞추고 커밋·푸시합니다.

```bash
python3 tools/embed_data.py
git add -A && git commit -m "7회차 발행 추가" && git push
```

Netlify는 `main` 브랜치 push를 감지해 자동 배포합니다(수 초).

## 1회 설정

### Netlify 연결 (사용자 1회)

1. https://app.netlify.com/start → **Import an existing project** → **GitHub**
2. `momlee/Coupangsns` 선택 (비공개로 바꿀 경우 GitHub 권한 승인 필요)
3. Build command 비움 / Publish directory `.` → **Deploy**
4. 발급된 `https://....netlify.app` 주소를 iPhone Safari로 열기

### iPhone 홈 화면에 추가

Safari 하단 **공유** → **홈 화면에 추가** → 이름 `쿠파스 현황판` → 추가.
이후 홈 화면 아이콘으로 앱처럼(주소창 없이) 열립니다.

## 참고

- 모든 채널 본문에 대가성 문구가 포함됩니다:
  "이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다."
- 데이터 원본·발행 기록: `scheduled-actions/🛒-쿠팡파트너스-sns-자동-발행/notes.md`
- `data.json`의 가격·할인율은 발행 시점 기준이며, 쿠팡 가격은 수시로 바뀝니다.
