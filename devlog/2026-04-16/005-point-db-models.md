# 포인트 시스템 DB 모델 생성

- **ID**: 005
- **날짜**: 2026-04-16
- **유형**: 기능 추가

## 작업 요약
포인트 시스템을 위한 DB 모델 2개 생성. user_point(잔액), point_log(이력). struct.py _init_tables에 자동 생성 등록.

## 변경 파일 목록
- `src/portal/kbo/model/db/user_point.py`: 신규 — 유저 포인트 잔액 테이블
- `src/portal/kbo/model/db/point_log.py`: 신규 — 포인트 이력 테이블
- `src/portal/kbo/model/struct.py`: _init_tables에 user_point, point_log 추가
