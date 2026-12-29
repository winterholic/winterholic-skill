# 확장 worker의 수명과 권한
[Chrome service worker lifecycle](https://developer.chrome.com/docs/extensions/develop/concepts/service-workers/lifecycle/)에서 유휴 종료와 이벤트에 의한 재시작, 버전별 예외를 설명한다. 일정한 30초 지속을 전제하지 않고 이벤트 사이의 전역 상태가 사라질 수 있도록 설계. 작은 durable state, 일시 cache, 실제 페이지 state를 구분. storage 쓰기 완료와 이벤트 수신 완료는 다르다.
## 역할
팝업은 사용자 인터페이스, worker는 이벤트/업무 조정, 페이지 연동은 사용자가 승인한 기능 범위에 한정. 브라우저별 지원 API 및 manifest version·최소 권한을 확인. 모든 사이트나 불필요한 개인 데이터에 접근하지 않는다. 명시적 사용자 동작/철회·데이터 삭제와 권한 변경에 대응.
## 검증
자체 합성 페이지에서 popup close/open, worker restart, 저장·복원, 권한 거부/철회, offline과 중복 이벤트, 업데이트 migration. 실제 브라우저·스토어 정책 검증과 JS 단위 검증을 분리. 타사 페이지의 숨은 정보 수집·인증정보 접근·권한 우회는 범위 밖.
