# 피드백 루프와 테스트 오라클
red→green→refactor는 구현할 새로운 계약의 검증을 먼저 만드는 설계 방식. 이미 존재하는 기능의 회귀 테스트가 처음부터 green인 것은 정상일 수 있다. 중요한 것은 의도한 결함이 생기면 실제 실패하는 독립적인 오라클이다. 새 기능의 red도 import 오류 등 무관한 실패라면 근거가 아니다.
## 선택
| 문제 | 방법 |
|---|---|
| 순수 규칙/가격/파싱 | 작은 예시·경계·property, TDD 후보 |
| 기존 레거시 | 특성화와 명세 확인 |
| DB/브로커/SDK | 실제 통합 및 consumer contract |
| 디자인/영상/게임 | 탐색 prototype과 실물 평가, 기능 계약 테스트 |
| 성능 | baseline profile과 측정 반복 |
[Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html)의 층별 비용과 consumer contract를 활용하되 테스트 개수 비율을 규칙으로 강제하지 않는다. mock call sequence만 검사하면 구현 변경에 취약. assertion의 expected를 대상 함수에서 계산하지 않고 독립 업무 사례를 사용한다.
## 검증
합성 금액 계산의 정상/경계/잘못된 rounding 검출과 새 구현의 동등성. 테스트의 mutation detection은 해당 결함만 확인한다. test count/coverage를 품질 대리 지표로 사용하지 않고 중요한 경계·실제 시스템·미실행을 기록. 내부 작은 사이클과 큰 작업 단위의 일괄 반영은 양립한다.
