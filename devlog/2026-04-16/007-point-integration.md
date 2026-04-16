# 포인트 시스템 연동 (가입/로그인/커뮤니티)

- **ID**: 007
- **날짜**: 2026-04-16
- **유형**: 기능 추가

## 작업 요약
포인트 Struct를 auth(가입100p/로그인5p)와 커뮤니티(글작성3p/댓글3p)에 연동.

## 변경 파일 목록
- `src/app/component.kbo.auth/api.py`: login()에 일일 로그인 5p, signup()에 가입 100p 지급 추가
- `src/app/page.kbo.community.item/api.py`: create()에 글 작성 3p, add_comment()에 댓글 3p 지급 추가
