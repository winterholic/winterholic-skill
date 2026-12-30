# 재시도, 일관성의 범위와 관찰 불확실성

AWS Builder Center(S02, Retries/Jitter)는 복수 호출 계층의 retry 곱셈, 부수효과의 멱등성, retry budget 및 jitter를 논한다. 5개 계층마다 총 3회 시도라면 최하위 호출은 실패 조건에 따라 최대 243회다. 총 시도 횟수와 추가 재시도 횟수를 혼동하지 않는다. retry는 전체 deadline, 허용 오류 종류, 소유 계층, backoff, 한도, 중단 조건에 따라 제한한다.

## 요청 결과와 상태
| 관찰 | 알 수 있는 것 | 안전한 계약 |
|---|---|---|
| timeout before remote commit 여부 미상 | caller 대기 종료 | 동일 logical operation ID로 조회/재시도 가능한 계약 |
| 성공 응답 후 replica 미반영 | 쓰기 결과와 읽기 경로의 차이 | 필요한 session consistency, primary read 또는 version 확인 |
| duplicate delivery | 전달 중복 가능 | 동일 ID와 canonical payload의 일치 검증 |
| 같은 ID, 다른 payload | 충돌 또는 잘못된 재사용 | 충돌 응답·감사, 조용히 덮어쓰지 않음 |
| 오래된 worker | lease 만료≠작업 종료 | 저장소의 버전/소유권 조건 검증 |

논리적 처리 한 번의 보장은 관측 단위를 명시해야 한다. DB 기록과 메시지 ack, 외부 side effect가 독립이면 단일 idempotency table만으로 전부 원자화할 수 없다. transaction/outbox/inbox 또는 외부 공급자의 멱등 계약과 reconciliation을 조합한다. replay의 보존 기간과 key scope/만료, side-effect 결과 및 오류 의미도 명시.

공유 fixture는 동일 ID 중복 순열과 payload 충돌을 로컬 reducer에서 검사한다. durable transaction, 실제 네트워크 partition, broker/replication, 분산 합의는 미실행. 운영 장애의 재현은 허가된 테스트 환경에서 별도 진행.

## 근거 범위
2026-12-30 KST. 공식 문서 및 관련 글의 실제 확인한 부분만 반영. 출처 ID·범위: docs/refactoring-plan-v2/evidence/deep-core-20261230/source-registry.tsv. 기존 모든 참고문헌·독립 A/B/C·운영 성능은 미검증. 자체 예제와 원문 사실을 구별한다.

## 2차 실행 검증 (2026-12-30)
프로세스 중단 후 로컬 DB 복구를 실측했으나 네트워크 분할·quorum·복제·클러스터 failover는 미실행. 로컬 receipt/effect 원자성과 외부 exactly-once를 분리한다. [실제 실행 근거 및 제한](../../../docs/refactoring-plan-v2/evidence/phase2-dev-runtime-20261230/audit.md). 독립 A/B/C 및 최종 수락은 미완료.
