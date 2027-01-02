# 리팩터링은 행동을 보존하는 구조 변경이다
2026-12-31 · 전문 판단
Fowler [Refactoring](https://www.martinfowler.com/books/refactoring.html), [Refactoring Boundary](https://martinfowler.com/bliki/RefactoringBoundary.html) 검색 발췌 확인. observable behavior의 범위는 API 결과뿐 아니라 의존 소비자에게 의미 있는 side effect/순서·오류 등을 포함한다.
## 보존 계약
기능/버그 수정과 구조 변경의 목적을 구분. 외부 인터페이스·입력/출력·에러·권한·영속 상태·부수효과·필요한 성능 한계를 고정. 작은 pure extract/rename은 타입/정적 근거와 회귀로 판단; high-risk path는 characterization/실제 통합 필요. 테스트 부재는 안전성 부족의 신호이지 개선 영구 금지의 이유가 아니다.
## 선택
중복이라고 무조건 추출하지 않고 실제 변화 축과 독립 책임을 확인. 불필요한 추상화는 inline/단순화. 이름/폴더 이동만으로 책임 분리 성과를 주장하지 않는다. 규모가 큰 변경은 작은 검증 가능한 단위로 이어가고, 사용자 가치/운영 위험에 맞춰 commit 구성. behavior change를 몰래 포함하지 않는다.
## 검증
동일 입력과 failure path의 전후 비교, side effect 및 오류, public API/import 및 성능 guardrail. 예: 요금 함수 추출에서 할인 경계와 음수 처리 유지. wave10 예제는 한 축의 synthetic equivalence만 증명. 실제 프로젝트 리팩터링 효과 미실행.

## v3 판단 — 보존할 행동의 범위를 정한다
반환값만 동일해도 exception type, ordering, rounding, transaction commit 시점, retry 횟수, async cancellation, latency 계약이 달라질 수 있다. 변경 전 observable contract를 위험에 맞게 선택하고 동일 입력/fixture의 전후 결과를 비교한다. 순수 함수 추출은 비교가 쉽지만 persistence boundary 재배치는 실제 transaction/동시성 검사 필요.
기존 코드의 잘못된 결과를 수정하는 것은 refactoring(행동 보존)과 구분하고 의도한 차이를 별도 명세한다. 모든 줄을 기계적으로 보존하는 것이 목적이 아니라 외부 계약의 허용 가능한 변화 범위를 정의하는 것. public API 이름 변경은 alias/deprecation, 저장 형식 변경은 구/신 버전 호환과 rollback 고려.
중복 제거 시 우연히 같은 값/동작과 동일한 변경 이유를 분리. 새로운 추상화가 옵션 조합·간접 호출만 늘리는 경우 독립 구현이 유리. 공용 oracle probe는 변경 전후 계약 비교의 작은 예시이지 실제 프로젝트의 리팩터링 효과 실증은 아님.
