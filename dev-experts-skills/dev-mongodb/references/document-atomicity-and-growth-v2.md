# MongoDB: 문서 경계와 데이터 성장
2026-12-31 · 전문 판단
공식 [Atomicity](https://www.mongodb.com/docs/manual/core/write-operations-atomicity/), [Transactions](https://www.mongodb.com/docs/manual/core/transactions/), [Data modeling](https://www.mongodb.com/docs/manual/data-modeling/) 검색 발췌. 단일 문서 쓰기는 원자적, 여러 문서 updateMany 전체는 자동 원자적 아님. multi-document transaction은 실제 요구에 따라 정당하며 모델링 대체는 아님.
## 구조 선택
함께 읽고 변경하며 크기가 제한된 데이터는 embedding 후보. 독립 수명·고카디널리티·무한 성장·공유 참조는 별도 collection. BSON 크기 제한·인덱스 크기·write amplification 및 hot document. 외부 ID/참조의 무결성은 관계 DB FK와 다름; 서비스 정책/transaction 및 정기 대조. schema validation과 migration으로 type/필드 의미 유지.
## 동시성·읽기
예상 version을 filter에 넣은 조건부 update 및 matched count; 단순 카운터는 atomic increment. write concern/read concern/read preference, 실제 replica/shard와 driver의 retry/transaction 지원. 다중 shard 조회와 commit 가시성 계약 확인. aggregate pipeline의 cardinality, index sort/filter, explain, document count와 실제 읽기 비용.
## 검증
bounded document growth·동시 갱신·복수 문서 transaction·unique constraint와 retry·failover·backup restore를 실제 설치 버전에서 실행. 이번 MongoDB/replica set 미실행; 합성 문서 모델은 실제 서버 보장 아님.

## v3 판단 — 원자적 쓰기와 충돌 감지
[MongoDB atomicity](https://www.mongodb.com/docs/manual/core/write-operations-atomicity/) 공식 문서. 단일 문서 쓰기가 원자적이어도 두 사용자가 동일 문서의 값을 각각 읽고 _id만 조건으로 절대값 갱신하면 이전 쓰기를 조용히 덮을 수 있다. 기대 revision/value를 filter에 포함하고 matchedCount를 검사하면 stale writer를 구분할 수 있다. 증가량 합산이 업무 계약이면 $inc가 적합할 수 있고, 외부 요청 재시도에 따른 중복 증가는 별도의 멱등 계약으로 막는다. updateMany의 전체 원자성, writeConcern과 readConcern, failover 이후 관찰은 개별 문서 원자성에서 추론하지 않는다.
임베딩 결정: 함께 읽는지뿐 아니라 상한, 독립 변경, 문서 단위 경합을 보라. 최근 N개의 projection과 전체 comments collection을 병행하면 projection의 버전·재생성 및 삭제 경로를 관리한다. ESR은 sort 회피와 range 선택도 간 trade-off이며 실제 executionStats로 판단.
공용 SQLite 조건부 update는 stale writer의 관계형 축소 사례. 실제 MongoDB 실행, 인덱스·replica·transaction 미검증.
