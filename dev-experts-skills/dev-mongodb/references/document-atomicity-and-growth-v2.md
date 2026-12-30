# MongoDB: 문서 경계와 데이터 성장
2026-12-31 · 전문 판단
공식 [Atomicity](https://www.mongodb.com/docs/manual/core/write-operations-atomicity/), [Transactions](https://www.mongodb.com/docs/manual/core/transactions/), [Data modeling](https://www.mongodb.com/docs/manual/data-modeling/) 검색 발췌. 단일 문서 쓰기는 원자적, 여러 문서 updateMany 전체는 자동 원자적 아님. multi-document transaction은 실제 요구에 따라 정당하며 모델링 대체는 아님.
## 구조 선택
함께 읽고 변경하며 크기가 제한된 데이터는 embedding 후보. 독립 수명·고카디널리티·무한 성장·공유 참조는 별도 collection. BSON 크기 제한·인덱스 크기·write amplification 및 hot document. 외부 ID/참조의 무결성은 관계 DB FK와 다름; 서비스 정책/transaction 및 정기 대조. schema validation과 migration으로 type/필드 의미 유지.
## 동시성·읽기
예상 version을 filter에 넣은 조건부 update 및 matched count; 단순 카운터는 atomic increment. write concern/read concern/read preference, 실제 replica/shard와 driver의 retry/transaction 지원. 다중 shard 조회와 commit 가시성 계약 확인. aggregate pipeline의 cardinality, index sort/filter, explain, document count와 실제 읽기 비용.
## 검증
bounded document growth·동시 갱신·복수 문서 transaction·unique constraint와 retry·failover·backup restore를 실제 설치 버전에서 실행. 이번 MongoDB/replica set 미실행; 합성 문서 모델은 실제 서버 보장 아님.
