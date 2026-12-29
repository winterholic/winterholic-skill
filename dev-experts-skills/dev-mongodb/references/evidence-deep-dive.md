# MongoDB: 원자적 문서 갱신과 경쟁 쓰기의 계약

MongoDB Atomicity and Transactions 공식 문서 S02(12–13,25–44행)는 단일 document write가 원자적이지만 예상 값을 filter에 포함하지 않으면 concurrent update의 의도를 보존하지 못할 수 있음을 예시한다. atomic update와 lost update 방지는 별개다.

## 구체적 모델링
주문과 line snapshot의 최대 개수, 변경 주체, 독립 검색/수정 요구를 정한다. 같은 업무 transaction에서 함께 관리하는 bounded data는 embedding 후보; 무제한 comment/history, 독립적으로 갱신되는 profile, 다대다는 reference·별도 collection·bucket 등 비교. 중복 projection을 둔다면 authoritative writer, stale 계약, 수신 version, rebuild·삭제 및 불일치 수정을 명시.
두 작성자가 revision 4를 동시에 읽고 변경하는 예: expected revision=4인 조건으로 한 쓰기만 성공하도록 설계할 수 있다. matchedCount=0의 의미는 조건 불일치/부재를 포함하므로 계약에 맞춰 다시 읽거나 충돌을 반환한다. 단순 카운터 누적과 전체 snapshot 덮어쓰기는 서로 다른 연산이다. multi-document 업무 invariant에는 실제 transaction이나 상태 모델을 검토하고 driver의 retry 범위와 결과 불명을 구분한다. 모든 join을 제거하거나 transaction 사용을 금지하는 기준은 없다.
readConcern/writeConcern/replica topology, index cardinality와 실제 execution stats, document growth 및 aggregation 메모리 비용을 확인. 분산 transaction이 외부 API 효과까지 원자화하지 않는다.

## 검증
실제 MongoDB replica set에서 동시 업데이트, 조건 불일치, duplicate 및 transaction commit 결과 불명, doc size 경계와 migration, read/write concern을 시험할 과제로 기록. MongoDB 미설치로 NOT_RUN. SQLite의 SQL 검사는 MongoDB 보장 검증이 아니다.

## 근거 범위
2026-12-30 KST. 실제 반환된 원전 부분, 미검증 항목과 실행 증거는 docs/refactoring-plan-v2/evidence/deep-data-20261230/에 기록. 전체 기존 참고문헌 및 독립 A/B/C 미검증.
