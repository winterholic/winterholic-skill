# 오류 로깅: 사건의 발생 시점과 관측 시점

OpenTelemetry Logs Data Model S10(212–218행)은 ObservedTimestamp가 수집 시스템이 사건을 관측한 시점이며 원천 Timestamp와 다를 수 있음을 설명한다. 수집 지연과 사건 발생 시각을 혼동하지 않는다.

## 진단 계약
event name/version, 발생 시각(알려진 경우), 관측 시각, component/artifact, operation outcome, correlation, safe reason을 목적에 맞게 구조화. 예: 수집 완료 로그는 원천 조회/전송/저장 commit 중 어느 단계를 뜻하는지 명시. 동일 retry의 중간 실패와 최종 실패를 별도 의미로 기록. trace와 log의 correlation은 작업 추적을 돕지만 누락이나 오류의 근본 원인을 증명하지 않는다.
허용 필드 기반의 수집과 안전한 context만 기록. 민감정보나 비밀이 포함될 수 있는 원문·stack·외부 수집기 권한 및 보유 기간도 관리한다. debug/INFO/ERROR의 운영 임계는 오류 중요도·비용·실제 조사 가능성에 맞게 설정. 샘플링/수집 장애/버퍼 드롭은 관측의 공백을 만든다. 평균적 트래픽의 비용과 희귀 중요 사건의 보존을 구분.
## 실물
operational_contracts.py에서 합성 필드 허용 목록 projection 한 건만 검사. 실제 logging library/filter, nested object/error stack, log sink 및 telemetry pipeline, privacy audit는 NOT_RUN. 운영 로그 또는 실제 개인정보는 읽지 않았다.

## 근거 범위
2026-12-30 KST. docs/refactoring-plan-v2/evidence/deep-operations-20261230/ 참조. 기존 전체 참고자료 감사와 독립 A/B/C 미완료.
