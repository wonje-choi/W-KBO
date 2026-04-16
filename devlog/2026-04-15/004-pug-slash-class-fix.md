# Pug 템플릿 슬래시/hover 클래스 바인딩 오류 수정

- **ID**: 004
- **날짜**: 2026-04-15
- **유형**: 버그 수정

## 작업 요약
KBO 페이지에서 Pug 템플릿의 `[class.bg-zinc-800/50]`, `[class.hover:bg-zinc-800]` 등 슬래시·콜론 포함 Angular 클래스 바인딩이 Pug 파서에 의해 잘못 해석되어 JIT 컴파일 에러가 발생하던 문제를 수정. 전체 KBO Pug 파일 전수 검사 완료.

## 변경 파일 목록

### 버그 수정
- `src/app/page.kbo.predict/view.pug` - `[class.bg-zinc-800/50]` → `[ngClass]="{'bg-zinc-800/50': i < 3}"` 수정
- `src/app/page.kbo.community/view.pug` - 페이지네이션 버튼의 4개 `[class.xxx]` 바인딩 → `[ngClass]` 삼항 통합
