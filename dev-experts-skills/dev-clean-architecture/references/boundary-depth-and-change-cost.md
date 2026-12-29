# 경계의 깊이와 변경 비용
## 무엇을 보호하는가
[Cockburn의 Ports and Adapters](https://alistair.cockburn.us/hexagonal-architecture)는 같은 application use case를 GUI/배치 등 여러 adapter에서 실행하는 상황을 설명한다. 경계의 단위는 기술 이름보다 목적이다. 입력 검증과 HTTP mapping, 업무 불변식, 저장/외부 호출을 구분. port가 모든 내부 함수의 interface라는 뜻은 아니다.
| 설계 | 적합한 상황 | 비용 |
|---|---|---|
| 직접 framework/ORM 사용 | 작은 CRUD, 한 진입점, 단순 수명 | 정책이 기술에 묶일 수 있음 |
| application 함수 + adapter | 여러 진입점, 테스트해야 할 업무 정책 | mapping·조립 책임 |
| 독립 도메인 + port | 복잡한 불변식/외부 공급원 교체 | 추상화·일관성·변환 비용 |
단순 CRUD의 모델을 세 번 복제하는 것이 자동으로 품질 개선은 아니다. 도메인에 ORM annotation이 있다고 무조건 구조 실패로 판정하지 않는다. 반대로 여러 독립 consumer와 공급원 계약이 있고 변경 비용이 높으면 경계가 유용하다.
## 실물 비교
합성 가격 계산기를 직접 함수/port+두 adapter/불필요한 중간 wrapper로 비교. 세 구조의 동일 업무 결과·오류 계약, 독립 진입점 추가와 공급원 변경의 touch points, 호출 추적·테스트 설정·파일/코드 양을 관찰. 성능 차이는 별도 측정. 실제 외부 DB/driver의 계약은 adapter 통합 테스트가 필요. [공유 계약 fixture](../../../docs/refactoring-plan-v2/staging/examples/architecture_contracts.py)는 순수 Python 예제만 검증한다.
