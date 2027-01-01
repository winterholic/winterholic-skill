# DDD: 불변식과 변경 경계
2026-12-31 · 전문 판단
기존 Evans/Vernon 앵커 유지(책 전문 미재열람). Fowler [Monolith First](https://martinfowler.com/bliki/MonolithFirst.html) 검색 발췌: 안정적인 서비스 경계 발견이 어려우며 모놀리스에서 먼저 탐색할 수 있다. bounded context와 배포 단위는 동일할 필요 없다.
## 도메인 모델
동일 용어라도 판매의 주문과 배송의 주문이 가지는 상태·책임은 다르다. shared ID/통합 이벤트와 context-specific model을 구분. value object는 값 의미/유효 범위, entity는 정체성, aggregate는 원자적으로 유지할 불변식의 경계. 예: 주문 총액/수량은 동일 aggregate, 재고 전체는 별도 권위와 예약 계약. aggregate 간 참조는 ID 및 명시적 정책을 검토.
## 동시성과 변경
서비스에서 먼저 조회해 조건을 확인하는 것만으로 동시 갱신 불변식이 보장되지 않는다. DB 제약·조건부 변경·optimistic version·적절한 격리 등으로 보호. domain event는 이미 발생한 사실, integration event는 외부 소비 계약; 내부 모델을 그대로 노출하지 않는다. CQRS/event sourcing은 독립적인 선택이며 DDD 필수 아님.
## 비용 판단
단순 CRUD의 데이터 검증과 작은 서비스 함수가 충분하면 aggregate/repository를 강제하지 않는다. 변화가 잦은 복잡 규칙은 pure domain 테스트+저장 경계 통합 검증. 예: 예약 잔량 음수 금지, 동일 요청의 중복 예약 방지, 취소 시 상태 전이. 실제 업무/DB/동시성 검증 범위 기록.

## v3: 의미와 권위부터 모델링
같은 '예약'도 판매에서는 요청/수락과 가격, 재고에서는 수량의 보류·소진·해제, 정산에서는 청구/환불 근거를 의미할 수 있다. 하나의 status 열에 서로 다른 상태축을 합치지 않는다. context는 의미와 정책이 일관되는 모델의 범위, aggregate는 변경 시 지켜야 할 불변식의 권위/일관성 경계, 배포·팀·DB는 별도 선택. 같은 ID의 공유가 같은 객체나 소유권 공유를 뜻하지 않는다. Microsoft의 tactical DDD는 aggregate와 context를 microservice 후보에 연결하나 배포 자체가 업무 모델을 결정하지는 않는다. 읽기 모델의 현재 합계나 지연된 통계를 쓰기 권위로 오인하지 않는다.
예: 예약 수량은 양의 정수, 총 재고는 음수 불가, 요청 key는 정해진 scope의 동일 의도를 식별. 보류→확정/만료/해제 상태는 업무 시간과 확정 시점, 경쟁 조건(만료 worker와 확정 command), 이미 확정된 예약의 취소 가능 정책에 따라 모델링한다. 동일 key+다른 의도는 충돌. 같은 금액/수량을 가진 별도 예약이 같은 entity는 아님. 모델의 순수 함수/메서드는 단일 시나리오의 유효성, DB transaction/constraint/version/lock은 경쟁하는 변경까지 보호. 어느 한쪽만으로 충분하지 않을 수 있음. 공유 재고 5개를 두 주문이 3개씩 요청하는 경우 두 개의 주문 객체가 각각 정상이어도 재고 권위에서 하나는 거절해야 한다.
여러 aggregate의 즉시 일관성이 업무 필수라면 단일 DB transaction이나 경계 재설계를 비교. 독립 수명과 규모·권한·변경 경합의 비용을 고려. 분리 후 eventual consistency는 비즈니스적으로 허용 가능한 중간 상태와 기한·복구/보상 및 조회의 표현을 명시해야 한다. 서비스 간 사가는 중간 상태를 감추는 ACID가 아니고, 보상은 이미 일어난 사실을 지우는 대신 새 업무 행동을 기록. 예: 배송 완료 뒤 예약 해제와 환불은 실제 계약에 따라 별도의 승인/정산이 필요. 이벤트 수를 늘리거나 repository 패턴을 강제하지 않는다.
## v3: 모델과 실제 전달
domain event는 업무 의미가 있는 발생 사실, command는 요청된 의도, integration event는 외부 소비자와 합의한 전달 형식. 발생 시각/업무 기준 시각과 시스템 처리 시각, entity version 및 causal relation 구분. 과거 payload를 현재 내부 entity로 직렬화해 public contract를 암묵적으로 바꾸지 않음. 동일 transaction의 outbox는 상태+이벤트 기록을 원자적으로 보존하지만 relay/consumer의 내구성은 별도.
[W3-C 개발 과제](../../../docs/refactoring-plan-v3/pilots/distributed-sdk-contracts/README.md)는 예약 불변식, key 충돌, receipt/outbox 원자성, consumer inbox와 projection의 rollback/replay를 두 실제 SQLite 파일에서 검증. 실제 도메인 전문가·복잡한 상태 전이·동시 DB/서비스·실제 relay/network는 미검증. 단순 stock 한 row의 fixture이지 완성 DDD 앱이 아니다.
원전: https://learn.microsoft.com/en-us/azure/architecture/microservices/model/tactical-domain-driven-design (Entities, Value objects, Aggregates, Domain/application services, Domain events 관련 본문 2027-01-01 확인). Evans/Vernon 책 전문 및 Fowler 기존 출처는 이번 전수 검증 아님.
