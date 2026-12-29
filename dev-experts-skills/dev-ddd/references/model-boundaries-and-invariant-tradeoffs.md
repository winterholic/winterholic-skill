# 도메인 모델과 불변식의 경계
같은 고객이라는 단어도 결제 주체, 계정 소유자, 배송 수신자라는 다른 책임을 가질 수 있다. 용어 사전은 필드의 의미/단위·생성/변경 권한·시간과 삭제 정책에 연결. 컨텍스트 경계는 별도 배포/DB와 같은 개념이 아니다.
## aggregate 판단
한 업무 연산에서 반드시 함께 유지해야 할 불변식, 경쟁 쓰기 범위와 수명, transaction 지원을 확인. 큰 aggregate는 write contention/loading을 증가시킬 수 있고 너무 작은 aggregate는 필요한 원자성을 잃는다. 여러 aggregate를 하나의 transaction으로 처리하는 선택은 실제 invariant/저장 모델과 비용을 고려. ID 참조와 이벤트는 목적에 맞는 후보이지 강제 규칙이 아니다.
예: 주문 금액과 주문 line의 가격 snapshot은 주문 계약. 상품의 현재 가격 변경은 과거 주문 snapshot에 영향을 주지 않아야 한다. 예약 좌석의 동시 점유 제한은 단순 객체 연관성으로 해결되지 않으며 authoritative 저장소의 원자성 검증 필요. domain event는 발생 사실, command는 요청/의도, integration event는 외부 안정 계약.
## 검증
동일 언어의 다른 의미, 상태 전이, 단위/시점·동시성, 외부 공급원 변환. event storming 등의 모델 탐색은 문서 작성으로 끝내지 않고 구현·업무 전문가의 피드백과 연결. 단순 CRUD는 transaction script가 합리적일 수 있다. 실제 경쟁 요청/DB 구현 전 aggregate 불변식 보장 미확정. 합성 주문 snapshot 예제는 순수 모델만 검사.
