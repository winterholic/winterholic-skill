# 테스트의 가치: 실패를 구별하는 oracle
2026-12-31 · 전문 판단
Testing Library [Guiding Principles](https://testing-library.com/docs/guiding-principles/) 검색 발췌 확인. 사용자가 사용하는 방식에 가까운 검증을 권장하지만 브라우저/네이티브/외부 계약의 모든 의미를 가짜 환경이 재현하는 것은 아니다.
## 테스트 설계
기대 결과의 근원은 요구/불변식/독립 계산/공개 계약. 구현과 같은 알고리즘으로 기대값을 만들면 같은 결함을 놓친다. 경계값·equivalence partition·state transition·property/metamorphic relation. 예: 정렬 결과의 순서뿐 아니라 입력과 동일한 multiset, 중복과 빈 입력. 고정 seed는 재현성, 생성 입력은 범위 확보; 실패 seed 기록.
## 검증 표면
pure unit은 규칙, integration은 실제 DB/프레임워크/serialization, contract는 소비자와 제공자, E2E는 대표 과업·실제 상태와 복구. 피라미드 비율을 강제하지 않는다. mock/stub/fake는 위험과 비용에 따라 사용하고 대체한 의미를 명시. 테스트의 assert가 빠지거나 잘못된 분기로 가도 통과하는지 mutation/부정 대조. coverage는 실행 범위이며 correctness 아님.
## 안정성
실제 조건을 기다리는 bounded wait, 독립 fixture·정리, clock/random/network 제어. flaky는 실패의 원인을 구분하고 격리/재현·수정 기한을 둔다; 조용히 삭제하거나 무한 retry 금지. 브라우저는 role/name과 사용자 행동 중심, DOM count만으로 성공 주장 금지.
## 검증
wave10 자체 예제의 정상/의도된 오류 대조. 실제 제품 계약/전체 회귀·mutation tool·모델 비교는 별도.

## v3 판단 — 통과하는 테스트보다 반례를 거부하는 oracle
핵심 업무 규칙의 입력/출력, 예외, 저장 상태, 외부 요청을 관찰한다. 예를 들어 stock=5에서 reserve(5)가 성공해야 하는 경우, <와 <=를 바꾼 mutant가 실패하는지 확인한다. 정상 범위 예제만 여러 번 테스트하면 경계 오류를 놓친다. mutation은 oracle의 판별력을 보는 도구이며 모든 mutant가 의미 있는 결함은 아니다. 같은 구현 공식을 복사한 expected 계산은 동일 오류를 공유할 수 있으므로 독립 oracle·작은 exhaustive case·property/invariant를 검토한다.
mock은 실제 adapter를 대체하는 속도와 fidelity의 교환이다. DB unique/transaction, 브라우저 layout, serializer, clock/timezone은 실제 기술 경계에서 확인. 상호작용 횟수 자체가 계약(결제 1회, 알림 금지)인 경우 interaction assertion도 정당하다. 단위 테스트가 통과해도 설치/실제 권한/실물 UI를 보장하지 않는다.
공용 probe는 실제 Python 실행에서 boundary mutant를 거부하고 Chromium layout 반례를 확인한다. 전체 애플리케이션 coverage·mutation suite·DB 통합을 수행한 것은 아니다.
