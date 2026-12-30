# 공개 계약과 확장 지점
사용자 작업과 최소 사용 코드를 먼저 정의. types/naming, sync/async/cancel, error taxonomy, retry/idempotency, resource ownership/thread safety, default 및 null/empty semantics, side effects, ordering을 공개 계약에 포함. 내부 구현 타입·dependency 버전·storage schema를 무심코 export하면 지원 비용이 늘어난다.
| 호환성 | 예시 | 실제 검증 |
|---|---|---|
| source | 함수 인자/타입 변경 | 이전 consumer 재컴파일 |
| binary/ABI | 기존 바이너리 링크/호출 | 지원 platform/ABI에서 실행 |
| behavioral | 기본값/오류/순서/취소 변경 | 동일 입력·기존 계약 assertion |
| wire/data | 필드/serialization/저장 형식 | 구·신 버전 왕복 및 migration |
SemVer https://semver.org/ (2026-12-31 검색 발췌 확인): 공개 API 선언을 전제로 호환 수정/추가/비호환 변경의 버전 의미를 정의한다. 0.x의 초기 개발 조건과 stable 1.x 이후 약속 구별. semver 문자열만으로 동작/ABI 호환이 입증되지는 않는다. deprecation은 안내·대안·지원 기간·실제 제거 정책을 제공.
## 확장 계약
core는 공통 invariant와 의존성 방향, adapter는 외부 환경, plugin은 명시한 capability/lifecycle/version을 책임. 공통 interface는 실제 두 가지 소비 사례와 변화 축으로 검증. registration→validation→init→use→close 계약, 실패한 init의 cleanup, 중복 이름 및 unsupported capability의 진단. stable/experimental API를 분리하고 계약 변경에는 실제 소비자의 migration 비용을 고려. 실행할 수 없는 내부 프로젝트 사본을 넣어 독립 검증을 대체하지 않는다.
