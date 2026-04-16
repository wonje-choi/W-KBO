# manifest.json 에러 수정 및 루트 URL KBO 메인 라우팅

- **ID**: 005
- **날짜**: 2026-04-15
- **유형**: 버그 수정

## 작업 요약
1. `src/angular/index.pug`에서 존재하지 않는 `/manifest.json` link와 `/sw.js` 서비스워커 등록 스크립트를 제거하여 콘솔 에러 해소.
2. `src/angular/app/app-routing.module.ts`의 `INDEX_PAGE`를 `"dashboard"`에서 `"kbo"`로 변경하여, 루트 URL(`/`) 접속 시 로그인 없이 KBO 메인 페이지로 이동되도록 수정.

## 변경 파일 목록

### 수정
- `src/angular/index.pug` — `link(rel="manifest")` 및 serviceWorker 등록 script 블록 제거
- `src/angular/app/app-routing.module.ts` — `INDEX_PAGE = "dashboard"` → `INDEX_PAGE = "kbo"`
