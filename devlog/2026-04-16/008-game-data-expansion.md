# 경기 일정 데이터 확충 (4/15~4/20)

- **ID**: 008
- **날짜**: 2026-04-16
- **유형**: 기능 추가

## 작업 요약
data_collector.py의 seed_2026_games()를 4/15 5경기에서 4/15~4/20 총 30경기로 확충. 4/15 종료, 4/16 진행중/종료 혼합, 4/17~4/20 예정 상태.

## 변경 파일 목록
- `src/portal/kbo/model/struct/data_collector.py`: seed_2026_games() - 4/16~4/20 경기 25개 추가, 4/15 status를 finished로 변경
