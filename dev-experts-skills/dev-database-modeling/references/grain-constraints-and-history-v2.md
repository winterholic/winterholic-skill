# 스키마는 데이터의 의미와 불변식을 기록한다
2026-12-31 · 전문 판단
기존 정규화·DDIA 앵커 유지(원문 전문 미재열람). PostgreSQL [transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html) 검색 발췌를 동시 쓰기 검증에 연결.
## 모델
테이블 1행이 뜻하는 것(grain), 안정 ID와 자연 키/unique 계약, FK의 삭제 정책, nullability와 부재의 의미. NULL은 선택적 값/미확정 등의 유효한 표현일 수 있지만 여러 상태를 암묵 혼합하지 않는다. 금액 decimal/최소단위·통화, 시간대와 업무 날짜·정확도. 다대다 연결에는 필요 시 관계 자체의 속성·기간·uniqueness.
## 시간
event time, ingestion time, valid time(업무상 유효), transaction/recorded time(시스템에 기록) 구분. 과거 수정과 늦은 수집이 필요한 경우 bitemporal/append history 등 선택; 현재 값만 필요하면 과도한 이력 모델 금지. 예: 가격 변경 유효기간의 겹침과 특정 시점 조회. 보존·삭제·개인정보 계약.
## 변경
정규화는 수정 이상 제거, 비정규화는 실제 읽기/쓰기 비용과 일관성 설계가 근거. 중복 필드의 권위·갱신·재생성·대조. 스키마 변경 시 기존 행과 새/구 소비자 호환, backfill의 idempotency 및 검증. fixture의 PK/FK/CHECK·rollback·버전 대조는 SQLite 기준이며 실제 DB별 제약/이행은 별도.
