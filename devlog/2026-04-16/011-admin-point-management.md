# 관리자 포인트 관리 기능

- **ID**: 011
- **날짜**: 2026-04-16
- **유형**: 기능 추가

## 작업 요약
관리자 페이지에 "포인트 관리" 탭 추가. 유저 포인트 목록 조회(검색/페이징), 포인트 지급/차감(사유 입력), 유저별 포인트 내역 조회(모달) 기능 구현. 대시보드에 가입 유저 수 통계 추가.

## 변경 파일 목록
### API
- `src/app/page.kbo.admin/api.py`: point_users(), point_adjust(), point_history() 함수 추가, dashboard()에 total_users 통계 추가

### Frontend
- `src/app/page.kbo.admin/view.ts`: point 탭 추가, pointUsers/pointSearch/adjustUserId 등 상태 변수, loadPoints(), searchPoints(), adjustPoints(), viewHistory(), closeHistory(), quickAdjust() 메서드 추가
- `src/app/page.kbo.admin/view.pug`: 포인트 관리 섹션 UI (지급/차감 폼, 사용자 목록 테이블, 포인트 내역 모달), 대시보드 grid 5열로 확장
