# 변형 축과 추상화 비용
패턴은 이름보다 협력 객체의 책임·변경 축·불변식이 중요하다.
| 상황 | 후보 | 근접 실패 |
|---|---|---|
| 고정 분기 2개 | 명료한 조건/함수 | 추측으로 factory hierarchy |
| 실제 교체 가능한 계산 | 함수 strategy/객체 interface | 단순 기능 차이를 거대 플러그인 API로 만듦 |
| 호환되지 않는 외부 계약 | adapter | 변환 없이 이름만 감싸는 wrapper |
| 순서가 중요한 작업 | 명시 pipeline/상태 머신 | 이벤트만 흩뿌려 인과관계 불명 |
| 여러 객체의 상태 공유 | 단일 owner/observer 등 | listener lifetime 누수·순서 모호 |
| 생성 조건/검증 복잡 | factory/builder | 기본 생성자만으로 충분한 경우 |
함수형과 객체형의 선택은 closure state, 테스트·타입/발견성·serialization·lifecycle에 따라 달라진다. observer의 동기/비동기 전달·예외·해제와 decorator의 순서/오류/중복 부수효과를 명시한다.
## 실제 비교
동일 가격 계산을 작은 분기와 교체 가능한 전략으로 만들고 새 할인 규칙을 추가할 때 기존 수정 위치, 호출 깊이, 소비자 변경 및 회귀를 비교. 규칙이 늘지 않는 상황에서 추상화의 비용도 비교한다. FizzBuzz 풍자 사례는 과잉 구조의 예시이지 모든 패턴 사용의 효과 연구가 아니다. 외부 plugin API는 실제 consumer·versioning의 요구가 있을 때 설계. [Cockburn](https://alistair.cockburn.us/hexagonal-architecture)의 adapter 사용 목적을 관련 원전으로 참고.
