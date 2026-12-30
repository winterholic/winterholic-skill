# Grain과 제약의 범위: DB가 정말 보장하는 것

PostgreSQL 19 Constraints(S03 §5.5.1)는 CHECK가 NULL을 허용할 수 있고 다른 행/테이블을 참조하는 CHECK가 지속 정합성을 보장하지 못함을 설명한다. 필요한 경우 NOT NULL을 별도로 사용한다. UNIQUE/EXCLUDE/FK를 표현 가능한 관계에 사용하고 임의의 cross-row 조건은 적절한 트랜잭션 설계를 검토한다.

## 실제 데이터 설계
관측 데이터의 grain을 (source, entity, observation_time, revision) 등 실제 의미로 정한다. 관측 시각·수집 시각·공개 가능 시각과 수정 버전을 혼동하지 않는다. 최신값 view와 immutable 관측 history를 분리할 수 있다. 결측값과 0을 구별한다.
- 자연키가 불변이고 짧으며 실제 참조 단위라면 PK 후보. 변할 가능성이 있거나 복합키가 넓다면 대리키와 적절한 자연키 UNIQUE 조합을 검토. 실제 의미의 유일성이 없다면 잘못된 UNIQUE를 만들지 않는다.
- 여러 통화·정밀도·반올림은 숫자 타입만으로 완성되지 않는다. 단위와 currency, 유효 범위와 정책을 명시.
- 중복 수집은 동일 관측 revision의 재전송인지 새로운 수정본인지 판정. source ID를 보존하고 충돌을 감사한다.
- migration은 새/구 버전이 읽고 쓸 수 있는 중간 계약을 확인한다. concurrent writer와 backfill 경합, 재실행 가능성, 롤백 때 새 데이터를 잃는지 검증.

core_contracts.py는 SQLite의 실제 UNIQUE/NOT NULL/CHECK/FK 동작과 revision 보존을 실행한다. PostgreSQL 고유의 constraint, 격리, 잠금 및 실행 계획을 입증하지 않는다. 실제 PG 환경에서는 동일 버전으로 별도 시험한다.

## 근거 범위
2026-12-30 KST. 공식 문서 및 관련 글의 실제 확인한 부분만 반영. 출처 ID·범위: docs/refactoring-plan-v2/evidence/deep-core-20261230/source-registry.tsv. 기존 모든 참고문헌·독립 A/B/C·운영 성능은 미검증. 자체 예제와 원문 사실을 구별한다.

## 2차 실행 검증 (2026-12-30)
서로 다른 SQLite 연결의 조건부 재고 차감에서 한 요청만 적용됐다. 단일 트랜잭션과 제약의 효과이며 다중 DB/격리 수준으로 일반화하지 않는다. NULL과 중복 grain의 실제 반례를 보존한다. [실제 실행 근거 및 제한](../../../docs/refactoring-plan-v2/evidence/phase2-dev-runtime-20261230/audit.md). 독립 A/B/C 및 최종 수락은 미완료.
