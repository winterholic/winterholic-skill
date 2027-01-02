# 로그는 장애 판단을 위한 구조화 증거다
2026-12-31 · 전문 판단
OpenTelemetry [Logs Data Model](https://opentelemetry.io/docs/specs/otel/logs/data-model/), [Trace Data Model](https://opentelemetry.io/docs/specs/otel/trace/data-model/) 공식 검색 발췌 확인. Timestamp/ObservedTimestamp, severity, resource, trace/span context의 의미를 구분.
## 이벤트 계약
event name/version, 발생·관측 시각, service/env/version, outcome/오류 분류, trace/span/request 식별과 필요한 최소 업무 ID. 메시지 본문·자격증명·민감 개인 정보의 raw 수집 금지; 구조적 allowlist 및 접근/보존 정책. request ID와 distributed trace ID는 동일 개념 아님. trace가 없는 이벤트도 가능. 시간 동기화 오차와 비동기 처리.
## 실패 관측
업무 validation, dependency timeout, retryable error, unexpected error 구분. 같은 예외를 모든 층에서 중복 기록하지 않고 의미 있는 경계에 context 추가, 원인 유지. 사용자에게는 안전한 오류 code/회복 안내, 내부 진단은 별도. INFO/WARN/ERROR는 운영 계약, 모든 error log가 장애는 아님. 오류 폭풍과 비용: sampling/rate limit/집계, 중요 audit의 별도 보존.
## 검증
성공/실패/재시도 흐름의 correlation, 정해진 민감 필드 미노출, schema, 로그 손실/백엔드 장애 시 behavior. wave10 자체 allowlist 예는 필드 제한 검증일 뿐 실제 OTel collector/분산 trace/개인정보 전수 감사 아님.

## v3 판단 — 상관관계와 비밀의 경계
[OpenTelemetry logs data model](https://opentelemetry.io/docs/specs/otel/logs/data-model/). event time과 observed time, severity, resource, trace/span ID, attributes를 구분. 업무 correlation ID는 trace ID와 목적이 다를 수 있다. queue producer/consumer, background job의 관계를 context propagation/link로 표현하고 존재하지 않는 span ID를 만들지 않는다. 외부에서 받은 ID는 신뢰하지 않으며 크기/형식 제한을 적용.
민감정보는 키 blacklist만으로 제거하기 어렵다. nested payload, error message, URL query, headers, stack, 자유 텍스트의 비밀과 PII를 고려하여 구조적 allowlist와 제한된 event schema를 기본으로 한다. 진단에 필요한 일부 데이터는 권한·보존·샘플링 정책에 따라 별도 보호. 로그 exporter 실패가 핵심 요청을 무한 대기시키지 않도록 bounded buffer/드롭 정책을 두고, 감사 원장처럼 유실 불허인 기록은 일반 diagnostic log와 다른 durable 계약을 설계한다.
공용 Python allowlist 예제는 합성 nested credential/message를 제외했다. 실제 logger/exporter, trace propagation, retention 및 전체 redaction 회귀는 NOT_RUN.
