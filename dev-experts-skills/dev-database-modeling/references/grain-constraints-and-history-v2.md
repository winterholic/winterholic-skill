# 스키마는 데이터의 의미와 불변식을 기록한다
2026-12-31 · 전문 판단
기존 정규화·DDIA 앵커 유지(원문 전문 미재열람). PostgreSQL [transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html) 검색 발췌를 동시 쓰기 검증에 연결.
## 모델
테이블 1행이 뜻하는 것(grain), 안정 ID와 자연 키/unique 계약, FK의 삭제 정책, nullability와 부재의 의미. NULL은 선택적 값/미확정 등의 유효한 표현일 수 있지만 여러 상태를 암묵 혼합하지 않는다. 금액 decimal/최소단위·통화, 시간대와 업무 날짜·정확도. 다대다 연결에는 필요 시 관계 자체의 속성·기간·uniqueness.
## 시간
event time, ingestion time, valid time(업무상 유효), transaction/recorded time(시스템에 기록) 구분. 과거 수정과 늦은 수집이 필요한 경우 bitemporal/append history 등 선택; 현재 값만 필요하면 과도한 이력 모델 금지. 예: 가격 변경 유효기간의 겹침과 특정 시점 조회. 보존·삭제·개인정보 계약.
## 변경
정규화는 수정 이상 제거, 비정규화는 실제 읽기/쓰기 비용과 일관성 설계가 근거. 중복 필드의 권위·갱신·재생성·대조. 스키마 변경 시 기존 행과 새/구 소비자 호환, backfill의 idempotency 및 검증. fixture의 PK/FK/CHECK·rollback·버전 대조는 SQLite 기준이며 실제 DB별 제약/이행은 별도.

## v3 판단 — 행의 의미와 유효성 제약
같은 종목의 1분봉과 일봉, 서로 다른 거래소/가격 기준은 다른 grain일 수 있다. surrogate id를 도입해도 이 업무 키가 충돌하면 중복 행을 허용한다. 자연키의 불변성·길이·FK 파급을 고려해 PK를 선택한다. 복합 natural key 자체가 관계를 뜻하는 연결 테이블이라면 별도 id가 필요하지 않을 수 있다.
CHECK는 NULL을 자동 금지하지 않는다(SQL의 UNKNOWN 의미); 양수만 허용하는 필수 수량에는 NOT NULL과 CHECK를 모두 적용. nullable 값의 UNIQUE 의미는 DB별로 확인. 외부 key mapping에서 코드 변경 이력을 관리하며 고객/기관/종목의 동일성 불확실성을 억지로 merge하지 않는다. 가격 정정은 현재 projection과 과거 as-of 조회를 구분하고, 필요하면 valid time과 recorded time을 모두 관리. 겹치지 않아야 하는 기간, 동시에 한 active row 등 여러 행 불변식은 DB별 제약/transaction 및 경쟁 쓰기 검사 필요.
공용 SQLite probe: CHECK(v>0)만으로 NULL 허용, NOT NULL 결합으로 NULL/0/-1 거절. revision 역전·충돌 검사. 실제 PostgreSQL exclusion/격리/마이그레이션은 미실행.
