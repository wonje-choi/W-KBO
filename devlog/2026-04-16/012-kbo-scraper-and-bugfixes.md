# KBO 웹 스크래퍼 구현 + 전체 버그 수정

- **ID**: 012
- **날짜**: 2026-04-16
- **유형**: 기능 추가 / 버그 수정

## 작업 요약
KBO 공식 사이트(koreabaseball.com)에서 팀 순위, 타자/투수 기록, 경기 일정을 스크래핑하여 DB에 동기화하는 기능을 구현하고, 관리자 페이지에 동기화 UI를 추가했다. 또한 전체 코드 리뷰에서 발견된 6개 CRITICAL, 5개 MODERATE, 4개 MINOR 버그를 수정했다.

## 변경 파일 목록

### 신규 파일
- `src/portal/kbo/model/struct/kbo_scraper.py` — KBO 웹 스크래퍼 (팀순위/타자/투수/경기일정 수집)

### Struct 등록
- `src/portal/kbo/model/struct.py` — `_KboScraper` 로딩 + `scraper` 프로퍼티 추가

### 관리자 페이지 (FN-0014)
- `src/app/page.kbo.admin/api.py` — `sync_standings()`, `sync_hitters()`, `sync_pitchers()`, `sync_games()`, `sync_all()` 추가
- `src/app/page.kbo.admin/view.ts` — 동기화 상태변수/메서드, `getLastSync()` 추가
- `src/app/page.kbo.admin/view.pug` — 데이터 동기화 카드 UI (4개 개별 + 전체) 추가, 포인트 페이지네이션 최대 페이지 제한 추가

### 버그 수정
- `src/app/component.kbo.auth/api.py` — (FN-0015) `wiz.model("struct")` → `wiz.model("portal/kbo/struct")` 수정
- `src/portal/kbo/model/struct/point.py` — (FN-0016) `use_points()`에 `reason` 파라미터 추가, (FN-0019) `orderby` 형식 수정
- `src/portal/kbo/model/struct/community.py` — (FN-0017) LIKE 검색 형식 수정 + count에 검색 필터 적용
- `src/app/layout.kbo/view.pug` — (FN-0018) 모바일 사이드바 `*ngIf` 반전 수정
- `src/app/component.kbo.sidebar/view.ts` — (FN-0019) `/kbo` 정확 매칭으로 isActive 수정
- `src/app/page.kbo.community.item/api.py` — (FN-0020) like() 로그인 체크 추가
- `src/app/page.kbo.predict/api.py` — (FN-0020) 0P 베팅 방지
