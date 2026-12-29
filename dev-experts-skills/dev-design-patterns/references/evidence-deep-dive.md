# 패턴은 호출자의 의도와 변형 축을 표현한다

Fowler Flag Argument(S04, 73–83, 111–144행)는 호출자가 의도를 표현해야 할 때 별도 메서드가 명료하지만 boolean 값이 UI/데이터에서 직접 오는 경우에는 boolean API가 합리적일 수 있음을 설명한다. 공통 구현을 private 함수로 유지하는 선택도 있다. 분기를 무조건 클래스로 바꾸는 규칙이 아니다.

## 변형과 조립
예약 할인에서 일반/회원 두 경우가 고정이라면 조건식이 읽기 쉽다. 정책이 독립적으로 추가/교체되고 외부 소비자가 조합해야 하면 함수 strategy 또는 객체가 적합할 수 있다.
- 함수 strategy: 같은 입력/결과·오류 계약, 단순 계산; closure의 숨은 상태와 직렬화는 주의.
- 객체 strategy: lifecycle·상태·여러 연산이 함께 바뀔 때 유용; factory와 plugin registry는 실제 선택/구성 요구가 있을 때.
- 명시적 method: 소비자가 regular/member를 고르는 의도; 회원 여부가 도메인 상태에서만 결정된다면 소비자에게 불필요한 flag를 노출하지 않는다.
- decorator: 측정/캐시/변환 등의 독립 축에 유용. 순서가 의미를 바꾸는 경우(캐시 대상, 예외 처리, 외부 부수효과) 순서를 계약화한다.
- observer: 알림 다중화. 동기/비동기 실행, 실패 정책, listener 해제, 소유권과 ordering을 명시. 단순한 순차 작업에는 직접 호출이 낫다.

같은 변형의 개수보다 변경 가능성의 실재·위험·소유권·언어 기능을 평가한다. 하나의 구현체여도 외부 계약/격리/공개 API를 위해 interface가 필요할 수 있다. 반대로 세 번째 분기가 생겼다는 사실만으로 class hierarchy를 강제하지 않는다.
architecture_evolution.py는 old 조건식과 new 함수 strategy가 독립 기대값을 만족하고 새로운 계산을 전달할 수 있음을 보인다. 유지보수 시간이나 class 전략 우열의 실험은 아니다.

## 근거 범위
2026-12-30 KST. 실제 확인된 부분만 원전 사실로 사용한다. 출처 ID·위치·접근 수준은 docs/refactoring-plan-v2/evidence/deep-evolution-20261230/source-registry.tsv. 예제는 독자 합성. 전체 기존 reference, 실제 대상 시스템, 독립 A/B/C 미검증.
