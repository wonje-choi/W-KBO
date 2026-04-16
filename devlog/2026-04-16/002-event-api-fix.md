# Event API 불일치 수정 (on/emit → bind/call)

- **ID**: 002
- **날짜**: 2026-04-16
- **유형**: 버그 수정

## 작업 요약
`service.event`의 실제 API(`bind`/`unbind`/`call`)와 코드에서 사용한 메서드명(`on`/`emit`)이 불일치하여 "is not a function" 에러 발생. auth와 sidebar 컴포넌트의 이벤트 호출을 올바른 API로 수정.

## 변경 파일 목록

### UI (Component)
- `src/app/component.kbo.auth/view.ts`: `event.on()` → `event.bind()`, destroy 시 `event.unbind()` 호출
- `src/app/component.kbo.sidebar/view.ts`: `event.emit()` → `event.call()`
