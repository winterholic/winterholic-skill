# Kotlin: 작업의 소유권과 취소·상태 계약

Kotlin 공식 cancel API 및 structured concurrency tutorial(S01)의 검색 발췌는 취소가 협력적이며 scope의 자식 관계가 취소 전파를 결정함을 보여준다. 취소/timeout을 실제 작업 종료나 외부 효과의 롤백으로 간주하지 않는다. 직접 문서 본문은 읽을 수 없었으므로 버전별 API 세부는 미확인.

## 어떤 수명을 표현하는가
화면에서 사용자가 검색 A 후 B를 입력하면 이전 Job을 취소하고 결과 적용 시 현재 요청인지도 검증한다. 앱의 수명보다 오래 살아야 하는 업무는 화면 scope가 아니라 명시적 작업 소유자와 durable 기록이 필요할 수 있다.
- coroutineScope: 관련 자식의 성공/실패를 함께 처리. supervisorScope: 독립 실패를 허용할 때 선택하되 실패 관측/await의 책임이 남는다.
- suspend: thread 이동의 선언이 아니다. CPU 작업/실제 blocking I/O/async I/O를 구분하고 dispatcher와 downstream quota를 함께 설계한다.
- CancellationException을 업무 실패와 분리. cleanup에는 finally, 필요 시 좁고 제한된 취소 불가 영역을 검토. 무제한 cleanup은 종료를 지연시킨다.
- val과 read-only List는 깊은 불변을 보장하지 않는다. 참조 공유와 snapshot, mutable element 및 Java platform type의 실제 의미를 구분. null이 유효한 경우와 계약 위반을 구별한다.

## 실물
CoroutineContracts.kt: 실제 Kotlin/JVM에서 자식의 진입을 기다렸다가 cancelAndJoin하고 finally 수행을 확인. read-only alias와 복사본의 차이도 검증. Android lifecycle, 최신 Kotlin/코루틴 버전, dispatcher 처리량·네트워크 취소는 별도. GlobalScope 사용 여부보다 명확한 lifetime owner와 종료 계약이 핵심이다.

## 근거 범위
2026-12-30. 원전 접근 범위·실행 파일·한계: docs/refactoring-plan-v2/evidence/deep-polyglot-20261230/. 전체 기존 reference 감사·독립 평가·실제 대상 시스템의 검증은 미완료.
