# DDD: 불변식과 변경 경계
2026-12-31 · 전문 판단
기존 Evans/Vernon 앵커 유지(책 전문 미재열람). Fowler [Monolith First](https://martinfowler.com/bliki/MonolithFirst.html) 검색 발췌: 안정적인 서비스 경계 발견이 어려우며 모놀리스에서 먼저 탐색할 수 있다. bounded context와 배포 단위는 동일할 필요 없다.
## 도메인 모델
동일 용어라도 판매의 주문과 배송의 주문이 가지는 상태·책임은 다르다. shared ID/통합 이벤트와 context-specific model을 구분. value object는 값 의미/유효 범위, entity는 정체성, aggregate는 원자적으로 유지할 불변식의 경계. 예: 주문 총액/수량은 동일 aggregate, 재고 전체는 별도 권위와 예약 계약. aggregate 간 참조는 ID 및 명시적 정책을 검토.
## 동시성과 변경
서비스에서 먼저 조회해 조건을 확인하는 것만으로 동시 갱신 불변식이 보장되지 않는다. DB 제약·조건부 변경·optimistic version·적절한 격리 등으로 보호. domain event는 이미 발생한 사실, integration event는 외부 소비 계약; 내부 모델을 그대로 노출하지 않는다. CQRS/event sourcing은 독립적인 선택이며 DDD 필수 아님.
## 비용 판단
단순 CRUD의 데이터 검증과 작은 서비스 함수가 충분하면 aggregate/repository를 강제하지 않는다. 변화가 잦은 복잡 규칙은 pure domain 테스트+저장 경계 통합 검증. 예: 예약 잔량 음수 금지, 동일 요청의 중복 예약 방지, 취소 시 상태 전이. 실제 업무/DB/동시성 검증 범위 기록.
