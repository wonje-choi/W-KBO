# KBO 데이터베이스 & Struct 비즈니스 로직 구현

- **ID**: 001
- **날짜**: 2026-04-15
- **유형**: 기능 추가

## 작업 요약
KBO 프로야구 예측 사이트의 데이터 기반 계층을 구현. SQLite DB 설정, 8개 DB 모델, 데이터 수집기, 6개 Sub-Struct + Main Struct 싱글톤 생성.

## 변경 파일 목록

### Database Config
- `config/database.py`: kbo namespace 추가 (SQLite: data/kbo.db)

### Portal Package 생성
- `src/portal/kbo/portal.json`: 패키지 메타데이터

### DB Models (src/portal/kbo/model/db/)
- `team.py`: 구단 테이블 (10개 KBO 팀)
- `player.py`: 선수 테이블 (투수/타자 구분)
- `game.py`: 경기 테이블 (일정/스코어/상태)
- `team_season.py`: 시즌별 팀 성적
- `pitcher_stat.py`: 투수 시즌 성적
- `hitter_stat.py`: 타자 시즌 성적
- `community_post.py`: 커뮤니티 게시글
- `community_comment.py`: 커뮤니티 댓글
- `prediction.py`: 승부예측

### Struct (src/portal/kbo/model/)
- `struct.py`: Composite Struct 싱글톤 (team, game, stats, community, predictor, match_predictor 접근)
- `struct/team.py`: 구단 CRUD, 시즌 순위
- `struct/game.py`: 경기 조회 (날짜별, 기간별), 스코어 업데이트
- `struct/stats.py`: 투수/타자 Top 리더, 7개 카테고리별 1위
- `struct/predictor.py`: 우승 확률 엔진 (5가지 가중치 팩터)
- `struct/match_predictor.py`: 개별 경기 승부 예측 (시즌 승률, 홈 이점, 연승)
- `struct/community.py`: 게시글/댓글 CRUD, 페이지네이션, 권한 검증
- `struct/data_collector.py`: 10팀, ~45선수, 10년 시즌 데이터 시드

### Route
- `src/portal/kbo/route/seed/`: 데이터 시드 실행 엔드포인트
