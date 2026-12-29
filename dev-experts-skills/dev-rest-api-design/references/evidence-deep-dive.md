# REST API: 프로토콜 멱등성과 업무·소비자 계약

RFC 9110 §9.2.2 S09(1986–1994행)는 같은 요청을 반복할 때 의도된 효과가 같다는 멱등 의미를 정의하고, 응답이 같을 필요는 없으며 비멱등 요청의 자동 재시도를 제한한다. DELETE 첫 응답 성공 후 재시도에서 404가 나오는 상황은 의도된 효과 관점에서 멱등일 수 있다. 실제 구현의 계약 위반이 없는지는 별도 검증한다.

## 변경 호환
OpenAPI의 schema diff와 실제 consumer의 parsing/행동 계약은 별개. 새 enum, 엄격한 decoder의 추가 필드, 새 default, 정렬/페이지 크기, 단위, status/code의 변경은 소비자 fixture로 검증. 공개 API인지 통제된 내부 API인지와 지원 기간·migration을 결정. 필드 추가 자체를 항상 호환/비호환으로 단정하지 않는다.
POST로 요청하는 logical operation ID는 tenant/operation/payload/version의 scope와 보존 기간, 동시 요청, 중복 응답, 다른 payload 충돌, commit 결과 불명을 정의. HTTP method 선택만으로 exactly-once 효과를 보장하지 않는다.
cursor는 정렬·tie-breaker·NULL, cursor 발급과 다음 요청 사이의 데이터 변경, snapshot/실시간 목록의 기대 동작, 만료·version 및 권한 계약을 구분. error model은 실제 HTTP status와 안정된 machine-readable reason, 추적 ID·retry 가능성을 포함하되 내부 정보는 노출하지 않는다.

## 실물
data_runtime_contracts.py의 receipt reducer는 ID 재사용의 중복/충돌 모델일 뿐 HTTP server, 동시 요청, authorization, 실제 SDK/consumer integration은 NOT_RUN. API 계약은 독립 consumer와 실제 endpoint에서 검증한다.

## 근거 범위
2026-12-30 KST. 실제 반환된 원전 부분, 미검증 항목과 실행 증거는 docs/refactoring-plan-v2/evidence/deep-data-20261230/에 기록. 전체 기존 참고문헌 및 독립 A/B/C 미검증.
