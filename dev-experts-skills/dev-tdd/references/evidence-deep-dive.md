# TDD: 독립 기대값과 결함 검출 능력
기존 feedback-loop 참고문서와 일반적인 테스트 설계 지식을 확장했다. Kent Beck 원전이나 연구 수치의 재열람은 이번 pass에서 하지 않았으며 외부 방법론의 실증적 효과를 주장하지 않는다.
## 설계
새 행동을 구현하기 전 의도된 실패를 관측하고, 작은 변경 후 기대값을 통과시키고, 독립적인 refactor 동안 계약이 유지되는지 확인하는 방식이 TDD의 핵심 후보. 이미 존재하는 기능의 characterization은 처음부터 green일 수 있다. 실패의 원인이 fixture/import 오류라면 실제 계약의 RED가 아니다.
예: 100원인 서로 다른 주문 두 건의 합계 oracle은 200. set으로 중복 제거하는 구현이 100을 내면 결함을 잡아야 한다. expected를 같은 구현식으로 계산하면 oracle이 독립적이지 않을 수 있다. 여러 입력을 넣고 같은 계약을 검산; property·metamorphic 관계를 실제 업무 조건과 연결. 순수 함수·DB transaction·사용자 화면·성능은 각기 적합한 층에서 테스트. UI/탐색 작업의 모든 결정 전에 테스트를 강제하지 않는다.
## 실물
한 합성 mutant(sum(set(...)))가 정상 합계와 다름을 assertion으로 확인. 실제 RED→GREEN 실행 이력, mutation suite, 전체 테스트 효과·팀 생산성·A/B/C는 NOT_RUN. 테스트 수나 coverage를 품질 자체로 취급하지 않는다.

근거와 범위: `docs/refactoring-plan-v2/evidence/deep-science-20261230/`. 기존 전체 reference 검증과 독립 평가 미완료.
