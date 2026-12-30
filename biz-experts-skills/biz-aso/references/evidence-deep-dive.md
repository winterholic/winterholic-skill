# aso — 시장·고객 판단 심화 (2026-12-30)

핵심 질문: 스토어 유입과 설치 이후 품질을 어떻게 연결할까?

기존 직무·발동 조건·참조를 유지하고 필요한 판단에 선택적으로 읽는다.

### 구매 상황과 진열의 정보 설계
목적형 검색에는 첫 화면에서 해결 과업과 결과를 보여주고, 브라우즈형 발견에는 기억되는 형태·분위기와 실제 경험을 함께 전달한다. 예를 들어 개인화 카드 앱의 A안은 완성물의 시각적 매력, B안은 3단계 제작 과정, C안은 친구에게 전달되는 순간을 첫 장으로 배치. 각 안은 뒤 장에서 첫 약속의 증거를 보여준다. 기능 목록을 작게 압축하거나 가짜 UI를 넣지 않는다. 지역·문자폭·접근성·기기별 실제 스토어 미리보기에서 판독한다.
### 실험의 분모와 상충 결과
가상 A: 방문 1000, 설치 200, 활성 100. B: 방문 1000, 설치 240, 활성 96. B는 설치 전환이 4%p 높지만 방문당 활성은 10%→9.6%로 낮다. install→activation 비율도 구분한다. 설치 후 cohort 관측이 연결되지 않는 환경에서는 aggregate 추세를 개별 treatment 효과로 귀속하지 않는다.
PPO의 제공 treatment·적격 대상·승인·테스트 도중 버전 변경을 실제 Apple 화면으로 확인하고 Google Play는 별도 확인. 소재 묶음 테스트는 묶음의 효과만, 변수 분리 테스트는 해석 가능성이 높으나 제작 비용이 든다. 종료 기준, 유입 mix, 신뢰구간/플랫폼 불확실성을 기록한다. 실제 설치·활성 데이터를 확보하기 전 성과는 가설.

## 근거와 검증 범위
- https://developer.apple.com/help/app-store-connect/create-product-page-optimization-tests/overview-of-product-page-optimization/ — Overview of product page optimization. 공개 검색 발췌의 확인 범위: 아이콘·스크린샷·프리뷰 treatment를 비교할 수 있으며 앱 버전 변경이 결과에 영향을 줄 수 있다.
- 출처 전체 및 과거 사례는 재검증하지 않았다. 위 수치·상황·스토리보드는 가상의 설계 예제이며 실제 캠페인/고객/실물/독립 A/B/C 증거가 아니다.
- [공통 시장·고객 실습](../../../docs/refactoring-plan-v2/staging/examples/market-customer-lab.md), [실행 가능한 계산 검증](../../../docs/refactoring-plan-v2/staging/examples/market_customer_contracts.cjs).
