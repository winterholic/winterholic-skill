# 브라우저 확장: 종료될 수 있는 실행 환경
2026-12-31 · 전문 판단
Chrome 공식 [service worker lifecycle](https://developer.chrome.com/docs/extensions/develop/concepts/service-workers/lifecycle), [migration](https://developer.chrome.com/docs/extensions/develop/migrate/to-service-workers) 검색 발췌 확인.
## 수명
MV3 worker는 이벤트 구동이며 idle 종료/재시작 가능. listener는 모듈 초기 동기 등록, 비동기 초기화는 handler가 필요한 준비를 기다리도록. 전역 변수는 권위 상태가 아님. storage의 적절한 local/session/sync 또는 IndexedDB, 용량·동시 변경·개인정보 정책 확인. 단기 상태와 durable job progress 구별. 종료를 피하는 억지 keepalive 대신 재개 가능한 작업.
## 경계
content script·page·worker·popup은 서로 다른 실행/수명 환경. 기능에 필요한 host/API 권한만 요청하고 거부·철회 시 사용자에게 정상 안내. 페이지 메시지/DOM을 신뢰하지 않고 좁은 schema/발신 경계에서 검증. 탭 이동/SPA 변경/iframe·popup 종료와 이벤트 중복. 사이트의 허용 범위와 스토어 정책 준수.
## 검증
자체 테스트 페이지와 unpacked extension에서 worker 중단/재시작·브라우저 재실행, 권한 철회·업데이트·중복 이벤트, state 복원. Chrome/Firefox 지원 차이는 실제 버전 확인. 확장 runtime/스토어 심사 미실행.

## v3 판단 — MV3 worker 종료와 메시지 소유권
[Chrome message passing](https://developer.chrome.com/docs/extensions/develop/concepts/messaging), [browser namespace transition](https://developer.chrome.com/docs/extensions/develop/concepts/browser-namespace). Chrome 148부터 Promise 반환 listener 응답 지원; devtools_page가 있는 확장의 이전 버전 제한 등은 target 버전 공식 문서 확인. 기존 callback 방식은 listener 최상위에서 literal true를 반환하고 sendResponse를 실제 완료/오류 때 한 번 호출한다. 여러 listener가 메시지를 받을 때 응답할 타입만 처리하고, 무조건 async로 등록하면 처리하지 않는 타입에도 Promise 응답 경쟁이 발생할 수 있다.
worker idle 종료와 브라우저 재시작은 별개. listener는 top-level에 동기 등록하며 이벤트가 storage 초기화보다 먼저 올 수 있는 상황을 처리. storage.session은 worker 재시작 동안 유지될 수 있으나 브라우저 세션/extension reload 등 수명 제한이 있고 비밀 vault가 아니다. storage read-modify-write는 동시 이벤트에서 lost update가 가능하므로 작업 identity, 단일 쓰기 경계, 중복 처리와 복구 계약을 설계한다.
content script에서 전달한 page data/MAIN world 메시지는 신뢰하지 않는다. 민감한 작업은 sender/탭/프레임/권한을 확인하고 최소 host_permissions와 사용자 동작을 연결한다. 실제 MV3 설치/강제 worker restart/다중 브라우저 테스트 NOT_RUN.

## W7 정합성 교정
[Chrome storage](https://developer.chrome.com/docs/extensions/reference/api/storage)와 [worker lifecycle](https://developer.chrome.com/docs/extensions/develop/concepts/service-workers/lifecycle): session은 확장 실행 세션의 메모리 기반 영역이며 브라우저 종료나 extension reload/update 등의 장기 보존을 보장하지 않는다. 이벤트 등록을 초기 평가에서 동기적으로 수행하고 준비 상태 Promise 이후 처리. local 저장소 read-modify-write는 동시 event 사이 원자적 transaction이 아니므로 권위 데이터는 IndexedDB 등 적절한 원자성/재처리 계약 검토. 실제 MV3 실행 미수행.
