# 승부 예측 포인트 베팅 시스템 UI

- **ID**: 009
- **날짜**: 2026-04-16
- **유형**: 기능 추가

## 작업 요약
승부 예측 페이지에 포인트 베팅 시스템 구현. AI 예측 기반 배당률 계산, 베팅 금액 선택(10/20/50/100P), 포인트 차감/적중 보상, 잔액 표시 UI 추가.

## 변경 파일 목록
- `src/portal/kbo/model/db/prediction.py`: bet_amount, earned 필드 추가
- `src/portal/kbo/model/struct/match_predictor.py`: get_odds() 추가, save_prediction() 베팅 로직, 랭킹 포인트 반영
- `src/app/page.kbo.predict/api.py`: odds/balance 반환, bet_amount 파라미터, balance() 함수 추가
- `src/app/page.kbo.predict/view.ts`: 베팅 상태/로직 추가, event.emit→event.call 수정
- `src/app/page.kbo.predict/view.pug`: 포인트 잔액, 베팅 선택기, 배당률, 베팅 금액 표시 UI
