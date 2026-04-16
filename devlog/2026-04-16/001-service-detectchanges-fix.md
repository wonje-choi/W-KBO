# service.render() detectChanges 에러 수정

- **ID**: 001
- **날짜**: 2026-04-16
- **유형**: 버그 수정

## 작업 요약
`layout.kbo/view.ts`의 constructor에 `ChangeDetectorRef`(as `ref`)와 `Router`(as `router`)가 주입되지 않아, Service 싱글톤의 `render()` 메서드에서 `this.app.ref.detectChanges()` 호출 시 TypeError 발생. 두 의존성을 constructor에 추가하여 해결.

## 변경 파일 목록

### UI (App)
- `src/app/layout.kbo/view.ts`: constructor에 `ChangeDetectorRef` (as `ref`), `Router` (as `router`) 주입 추가
