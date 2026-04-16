# 경기 일정 수정 (월요일 휴무 반영 + 4/21~4/26 추가)

- **ID**: 010
- **날짜**: 2026-04-16
- **유형**: 버그 수정

## 작업 요약
KBO 월요일 휴무일 반영: 4/20(월) 경기 5개를 DB에서 삭제하고, data_collector.py의 seed_2026_games()에서 4/20 경기를 제거. 4/21(화)~4/26(일) 6일간 30경기를 추가하여 경기 일정을 확장.

## 변경 파일 목록
### DB
- `data/kbo.db`: 4/20 경기 5개 삭제 (DELETE FROM game/prediction)

### Model
- `src/portal/kbo/model/struct/data_collector.py`: seed_2026_games() - 4/20 블록 제거, 4/21~4/26 경기 30개 추가 (화~일, 토/일 오후 시간대)
