# 공개 계약과 확장 지점
사용자 작업과 최소 사용 코드를 먼저 정의. types/naming, sync/async/cancel, error taxonomy, retry/idempotency, resource ownership/thread safety, default 및 null/empty semantics, side effects, ordering을 공개 계약에 포함. 내부 구현 타입·dependency 버전·storage schema를 무심코 export하면 지원 비용이 늘어난다.
| 호환성 | 예시 | 실제 검증 |
|---|---|---|
| source | 함수 인자/타입 변경 | 이전 consumer 재컴파일 |
| binary/ABI | 기존 바이너리 링크/호출 | 지원 platform/ABI에서 실행 |
| behavioral | 기본값/오류/순서/취소 변경 | 동일 입력·기존 계약 assertion |
| wire/data | 필드/serialization/저장 형식 | 구·신 버전 왕복 및 migration |
SemVer https://semver.org/ (2027-01-01 SemVer 2.0.0 원문 §1–8 및 deprecation/FAQ 관련 본문 직접 확인): 공개 API 선언을 전제로 호환 수정/추가/비호환 변경의 버전 의미를 정의한다. 0.x의 초기 개발 조건과 stable 1.x 이후 약속 구별. semver 문자열만으로 동작/ABI 호환이 입증되지는 않는다. deprecation은 안내·대안·지원 기간·실제 제거 정책을 제공.
## 확장 계약
core는 공통 invariant와 의존성 방향, adapter는 외부 환경, plugin은 명시한 capability/lifecycle/version을 책임. 공통 interface는 실제 두 가지 소비 사례와 변화 축으로 검증. registration→validation→init→use→close 계약, 실패한 init의 cleanup, 중복 이름 및 unsupported capability의 진단. stable/experimental API를 분리하고 계약 변경에는 실제 소비자의 migration 비용을 고려. 실행할 수 없는 내부 프로젝트 사본을 넣어 독립 검증을 대체하지 않는다.

## v3: 호환성의 실제 범위
SemVer 1.0 이후는 선언된 공개 계약을 기준으로 수정/호환 기능 추가·deprecated/비호환 변경을 구별하며 이미 출시된 동일 버전의 내용을 덮어쓰지 않는다. 0.x와 pre-release는 안정 계약과 구별. API surface는 export 이름만 아니라 argument/return, error category, default, ordering, resource ownership, thread/cancel, extension capabilities, dependency/platform 지원 및 문서상 보장. 새 optional option이라도 기존 기본값 변경, overload 선택, exhaustive enum switch, serializable field의 부재/null, 공개 interface 구현자의 새 required method는 파괴적일 수 있다. additive wire field도 엄격 schema consumer에서는 호환되지 않을 수 있으므로 소비자가 알 수 없는 값/필드를 어떻게 처리하는지 검증. 모든 비공개 동작을 영구 보장하는 것도 지원 범위를 불필요하게 넓힌다. 명시적 stable/experimental 경계·변경 기록/전환 기간·대안/rollback을 둔다.
## v3: SDK의 retry와 오류 계약
단순 함수 호출을 여러 원격 호출로 숨기는 경우 최종 실패가 확정 거절인지 결과 미확정인지 구별한다. 동일 operation key 및 서버의 멱등 보장, error의 retryability/원인·status/request ID와 안전한 진단, 전체 deadline·cancellation·resource cleanup 및 attempts 기본값. API/SDK/프록시의 중첩 재시도는 증폭 가능. retryable이라 해서 이전 실행이 없었다고 뜻하지 않음. SDK는 사용자가 복구 가능한 정보(예: key로 조회할 수 있는 계약)를 제공하되 외부 provider가 보장하지 않는 효과의 정확히 한 번을 약속하지 않는다. 오류 타입/필드/default/cancel semantics의 변경을 기존 consumer 테스트에 포함. 안전한 범위에서 minimal usage와 선택적 override, 고급 확장은 실제 소비 use case가 입증할 때 노출.
## 실제 반례
[W3-C 실물](../../../docs/refactoring-plan-v3/pilots/distributed-sdk-contracts/README.md): 1.0.0 reserve/Retryable/UnknownOutcome, 1.1.0 additive export, 2.0.0에서 기존 symbol을 그대로 유지하고 default attempts를 2→1로 변경. A는 첫 응답 유실을 흉내내는 Retryable 후 성공을 기대해 2.0.0에서 실패, B는 attempts=1 및 영구 오류를 명시해 성공. version label만으로 행동 호환성을 검증할 수 없음을 보여주는 의도된 반례. 실제 transport·server key 계약, backoff/deadline/cancel/ABI는 미구현. 원전 https://semver.org/spec/v2.0.0.html §1–8, FAQ, 2027-01-01 직접 열람.
