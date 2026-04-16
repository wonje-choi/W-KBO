# KBO UI 인프라 및 전체 페이지 생성

- **ID**: 002
- **날짜**: 2026-04-15
- **유형**: 기능 추가

## 작업 요약
KBO 사이트의 레이아웃, 사이드바, 인증 컴포넌트, 7개 페이지(메인, 구단순위, 선수기록, 커뮤니티 목록/상세, 승부예측, 관리자)를 전부 생성하고, Pug 중복 속성 에러를 수정한 뒤 클린 빌드 성공 및 데이터 시드 완료.

## 변경 파일 목록

### Layout & Component
- `src/app/layout.kbo/`: 다크 테마 레이아웃 (사이드바 + router-outlet + modal/loading/auth)
- `src/app/component.kbo.sidebar/`: 5개 메뉴 + 관리자 메뉴 + 로그인/로그아웃
- `src/app/component.kbo.auth/`: 로그인/회원가입/관리자 3탭 모달

### Pages
- `src/app/page.kbo.main/`: 메인 대시보드 (날짜 네비게이션, 경기 카드, 순위 요약)
- `src/app/page.kbo.standings/`: 구단 순위 (시즌 선택, 우승 예측 차트)
- `src/app/page.kbo.players/`: 선수 기록 (투수/타자 탭, 리더 카드, 정렬 테이블)
- `src/app/page.kbo.community/`: 커뮤니티 목록 (팀 탭, 검색, 페이지네이션)
- `src/app/page.kbo.community.item/`: 게시글 상세/작성/수정 (댓글, 좋아요)
- `src/app/page.kbo.predict/`: 승부예측 (7일 날짜 탭, AI 예측, 유저 예측, 랭킹)
- `src/app/page.kbo.admin/`: 관리자 (대시보드, 커뮤니티 관리, 데이터 관리/시드)

### 빌드 수정
- `page.kbo.main/view.pug`: 중복 `[class.text-black]` 속성 → `[ngClass]="getMedalClass(row.rank)"` 변환
- `page.kbo.main/view.ts`: `getMedalClass()` 메서드 추가

### 데이터 시드
- admin API `run_seed` 호출로 10팀, ~45선수, 2016-2025 시즌 성적, 2026 시즌 데이터, 오늘 경기 5건 삽입 완료
