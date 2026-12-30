# JPA의 영속성 비용과 정합성
2026-12-31 · 전문 판단
Hibernate [7.4 what's new](https://docs.hibernate.org/orm/7.4/whats-new/) 및 [HQL guide](https://docs.hibernate.org/stable/orm/querylanguage/html_single/) 공식 발췌: 7.4는 subquery limit/offset 지원 DB에서 collection fetch join pagination을 개선; 이전 6.x/7.x에서 메모리 제한 적용 위험. 실제 Hibernate/DB dialect와 생성 SQL 확인. 무조건 불가능 또는 무조건 안전이라는 일반 규칙 금지.
## 수명과 조회
managed/detached/transient/removed, flush는 SQL 동기화이지 commit 아님. dirty checking/flush timing/제약 오류가 commit 이전 또는 시점에 발생 가능. LAZY는 mapping/provider 조건, EAGER도 N+1 방지 보장 아님. 조회 화면은 DTO projection, 단일 관계 fetch, batch, root ID page 후 fetch 등 결과 grain/행 수/메모리 비교. 다중 collection fetch의 Cartesian product와 pagination/count query의 정합성.
## 쓰기
FK owning side와 inverse side의 일관성, cascade/orphanRemoval의 삭제 범위. merge의 반환 managed instance와 입력 detached instance 구별. bulk update/delete는 persistence context와 불일치 가능; flush/clear 정책. optimistic version과 retry 정책, unique constraint, DB isolation/lock 필요성. entity ID 생성 전 equals/hashCode 안정성.
## 검증
실제 DB/ORM 버전의 SQL count/row count, pagination 경계/중복, flush/rollback·동시 업데이트 및 stale entity. wave8 SQL 예제는 관계 grain만 검증; Hibernate 실제 query/lock은 NOT_RUN.
