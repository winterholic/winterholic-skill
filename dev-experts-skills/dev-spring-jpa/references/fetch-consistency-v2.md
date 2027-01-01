# JPA의 영속성 비용과 정합성
2026-12-31 · 전문 판단
Hibernate [7.4 what's new](https://docs.hibernate.org/orm/7.4/whats-new/) 및 [HQL guide](https://docs.hibernate.org/stable/orm/querylanguage/html_single/) 공식 발췌: 7.4는 subquery limit/offset 지원 DB에서 collection fetch join pagination을 개선; 이전 6.x/7.x에서 메모리 제한 적용 위험. 실제 Hibernate/DB dialect와 생성 SQL 확인. 무조건 불가능 또는 무조건 안전이라는 일반 규칙 금지.
## 수명과 조회
managed/detached/transient/removed, flush는 SQL 동기화이지 commit 아님. dirty checking/flush timing/제약 오류가 commit 이전 또는 시점에 발생 가능. LAZY는 mapping/provider 조건, EAGER도 N+1 방지 보장 아님. 조회 화면은 DTO projection, 단일 관계 fetch, batch, root ID page 후 fetch 등 결과 grain/행 수/메모리 비교. 다중 collection fetch의 Cartesian product와 pagination/count query의 정합성.
## 쓰기
FK owning side와 inverse side의 일관성, cascade/orphanRemoval의 삭제 범위. merge의 반환 managed instance와 입력 detached instance 구별. bulk update/delete는 persistence context와 불일치 가능; flush/clear 정책. optimistic version과 retry 정책, unique constraint, DB isolation/lock 필요성. entity ID 생성 전 equals/hashCode 안정성.
## 검증
실제 DB/ORM 버전의 SQL count/row count, pagination 경계/중복, flush/rollback·동시 업데이트 및 stale entity. wave8 SQL 예제는 관계 grain만 검증; Hibernate 실제 query/lock은 NOT_RUN.

## v3 identity, snapshot, flush
Jakarta Persistence 3.2 §3.3.7.1에서 detached X의 상태를 managed X'에 복사하는 merge의 의미를 확인. 반환 X'를 사용하며 입력 X가 자동 managed가 되는 것으로 가정하지 않는다. lazy 미로드 상태 및 version 검사 시점, cascade, entity new 판정은 별도. transaction-scoped context의 종료와 extended/application-managed의 수명이 다르다. AUTO flush는 query 결과에 영향을 줄 수 있는 변경이 보이도록 해야 하며 모든 JPQL 앞에서 모든 변경 SQL이 무조건 나가는 규칙은 아니다. flush는 DB에 변경을 전달하고 constraint/version 오류를 앞당겨 발견할 수 있지만 transaction commit 성공/외부 관측을 보장하지 않는다. rollback 후 Java 객체 필드가 업무 이전 값으로 자동 복구된다고 가정 금지.
Bulk update/delete는 일반 entity 단위의 관리/optimistic version 검사와 다르게 동작할 수 있으므로 context의 stale 값과 후속 dirty flush, 버전 변경·lifecycle/cascade 차이 확인. 필요한 pending 변경 flush 후 별도 context/clear/refresh를 선택; clear가 아직 반영되지 않은 변경을 잃게 할 수 있음. 모든 bulk query에 clearAutomatically 강제 금지. optimistic @Version은 lost update 방지의 한 계약으로 SQL rowcount/버전과 충돌 처리·전체 업무 retry를 함께 확인. 다중 row 불변식이나 외부 효과는 version 하나로 보장 안 됨.
## v3 조회의 grain과 비용
N+1은 query 수만이 아니라 실제 row count·전송량·메모리/CPU·DB 실행계획·페이지 의미로 비교. join fetch가 한 SQL이어도 20 orders×10 items×5 tags면 최대 1000 joined rows(모두 매칭 가정). root count와 join row count를 구분. collection fetch pagination은 provider 버전/dialect의 실제 제한 처리와 count query를 확인(7.4 개선 기존 참조, 이번 원문/실행 미검증). root ID page → association 조회는 두 statement의 snapshot 차이와 정렬 복원·삭제/변경 허용 계약이 필요. DTO projection과 batch loading, 직접 SQL은 용도에 맞게 선택. 전역 Hibernate Statistics delta는 병렬 테스트/다른 요청의 영향을 받을 수 있으므로 격리하거나 request-scoped SQL capture 사용. cache warm/cold, 실제 DB의 pagination/lock/flush/rollback과 동일 context에서의 stale state를 검증.
실제 [backend_contracts.py](../../../docs/refactoring-plan-v3/pilots/backend-contracts/backend_contracts.py) SQLAlchemy 2.0.50에서 synchronize_session=False bulk 변경 뒤 loaded object 5, refresh 후 2, rollback 후 DB 5 확인. Hibernate/JPA의 실제 행동을 이 테스트에서 확인한 것은 아님. Jakarta Persistence 3.2 https://jakarta.ee/specifications/persistence/3.2/jakarta-persistence-spec-3.2 §3.3.7.1 merge, §3.11.2 flush, §7.7 persistence context 관련 본문 2027-01-01 직접 확인. 실제 provider/DB/버전·동시성 NOT_RUN.
