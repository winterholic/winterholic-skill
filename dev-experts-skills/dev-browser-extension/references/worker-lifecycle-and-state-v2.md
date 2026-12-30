# 브라우저 확장: 종료될 수 있는 실행 환경
2026-12-31 · 전문 판단
Chrome 공식 [service worker lifecycle](https://developer.chrome.com/docs/extensions/develop/concepts/service-workers/lifecycle), [migration](https://developer.chrome.com/docs/extensions/develop/migrate/to-service-workers) 검색 발췌 확인.
## 수명
MV3 worker는 이벤트 구동이며 idle 종료/재시작 가능. listener는 모듈 초기 동기 등록, 비동기 초기화는 handler가 필요한 준비를 기다리도록. 전역 변수는 권위 상태가 아님. storage의 적절한 local/session/sync 또는 IndexedDB, 용량·동시 변경·개인정보 정책 확인. 단기 상태와 durable job progress 구별. 종료를 피하는 억지 keepalive 대신 재개 가능한 작업.
## 경계
content script·page·worker·popup은 서로 다른 실행/수명 환경. 기능에 필요한 host/API 권한만 요청하고 거부·철회 시 사용자에게 정상 안내. 페이지 메시지/DOM을 신뢰하지 않고 좁은 schema/발신 경계에서 검증. 탭 이동/SPA 변경/iframe·popup 종료와 이벤트 중복. 사이트의 허용 범위와 스토어 정책 준수.
## 검증
자체 테스트 페이지와 unpacked extension에서 worker 중단/재시작·브라우저 재실행, 권한 철회·업데이트·중복 이벤트, state 복원. Chrome/Firefox 지원 차이는 실제 버전 확인. 확장 runtime/스토어 심사 미실행.
