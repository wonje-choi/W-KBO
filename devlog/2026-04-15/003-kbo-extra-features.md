# KBO 추가 기능 구현 (FN-0032~0034)

- **ID**: 003
- **날짜**: 2026-04-15
- **유형**: 기능 추가

## 작업 요약
KBO 사이트에 3가지 추가 기능을 구현: 구단 상세 페이지(team detail), 메인 대시보드 자동 갱신(30초 polling), 나의 예측 기록 페이지(my predictions). 사이드바에 "나의 예측" 메뉴 추가, 순위/메인 페이지에서 구단명 클릭 시 구단 상세로 이동하는 링크 추가.

## 변경 파일 목록

### 신규 생성 - 구단 상세 페이지 (FN-0032)
- `src/app/page.kbo.team/app.json` - viewuri: /kbo/team/:id, layout: layout.kbo, controller: base
- `src/app/page.kbo.team/view.ts` - 구단 정보/시즌성적/주요선수/최근경기/10년히스토리 로드
- `src/app/page.kbo.team/view.pug` - 구단 헤더, 시즌 스탯, 선수+경기 2단, 순위 바 차트
- `src/app/page.kbo.team/view.scss` - :host 블록명세
- `src/app/page.kbo.team/api.py` - team_info, team_season, top_players, recent_games, history

### 신규 생성 - 나의 예측 기록 (FN-0034)
- `src/app/page.kbo.mypredict/app.json` - viewuri: /kbo/mypredict, controller: user
- `src/app/page.kbo.mypredict/view.ts` - 예측 목록 로드, 결과 배지 헬퍼
- `src/app/page.kbo.mypredict/view.pug` - 통계 카드 4개, 예측 히스토리, 구단별 적중률
- `src/app/page.kbo.mypredict/view.scss` - :host 블록명세
- `src/app/page.kbo.mypredict/api.py` - my_predictions (전체 통계 + 구단별 분석)

### 수정 - 자동 갱신 폴링 (FN-0033)
- `src/app/page.kbo.main/view.ts` - OnDestroy, 30초 polling (라이브 경기 존재 시), startPolling/stopPolling
- `src/app/page.kbo.main/view.pug` - 순위 요약 테이블 구단명에 routerLink 추가

### 수정 - 네비게이션 연결
- `src/app/component.kbo.sidebar/view.pug` - "나의 예측" 메뉴 항목 추가 (로그인 시 노출)
- `src/app/page.kbo.standings/view.pug` - 순위표/예측차트 구단명에 /kbo/team/:id 링크 추가
