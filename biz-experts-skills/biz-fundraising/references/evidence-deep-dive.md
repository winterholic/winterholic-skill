# fundraising — 경영·사업 판단 심화 (2026-12-30)

핵심 질문: 마일스톤 자금·경제권·통제권을 어떤 시나리오로 비교하는가?

기존 직무·진입점·참조 문서를 유지하며 해당 의사결정에 필요한 경우에만 읽는다.

### 필요한 자금부터 산정
마일스톤까지 월별 순유출, 일회성 개발·인증·법률 비용, 수금 시차, 최소 현금 유보와 실제 조달 기간을 합쳐 투자 필요액을 계산한다. 매출/기존 현금/투자/부채 등 가용 대안을 구분하고 실제 가능성을 확인한다. 협상 중인 투자금은 확정 현금으로 세지 않는다.
### cap table과 옵션 풀
단순 priced round 예: pre-money 80억원, 투자 20억원, 기존 800만주, 신주 200만주(주당 1000원 가정) → 기존 80%, 신규 20%. 다음 라운드에서 다시 신규 투자자가 post-money 25%를 받으면 다른 변화가 없을 때 기존 창업자 60%, 첫 투자자 15%, 다음 투자자 25%. 별도 옵션 풀 증액, SAFE 전환, 기존 권리 또는 다른 주식종류가 있으면 다시 계산한다. post-money cap이 있다고 실제 전환 지분을 언제나 투자액/cap으로 단정하지 않는다.
### 조건별 회수와 법적 경계
가상의 1x non-participating preference 20억원, as-converted 20%라면 단순 단일 우선주·무채무·수수료 없음 가정에서 50억원 exit 시 투자자 max(20,10)=20, 200억원 exit 시 max(20,40)=40. 10억원 exit 시 지급 가능한 총액을 초과하지 않는다. 실제 seniority, 참여권, 배당, 전환, 보호조항, 의결권, 희석 방지와 관할을 계약 원문에서 확인한다. 표준 계약 소개는 실제 법률 자문이나 협상 조건의 적정성 보장이 아니며 한국 등 다른 관할에 미국 문서의 조항을 그대로 적용하지 않는다.

## 근거와 검증 범위
- https://www.ycombinator.com/safe?trk=article-ssr-frontend-pulse_little-text-block — The SAFE / post-money cap and ownership. 공개 검색 발췌에서 확인한 범위: post-money SAFE는 판매된 지분 비율 추정의 투명성을 높이도록 설계되었으며 실제 계약에 따른다.
- 원문 전체·기존 역사 사례·다른 법적 조건의 재검증은 수행하지 않았다. 수치와 사례는 모두 합성이며 실제 회사/고객/조직 연구·계약·독립 A/B/C 증거가 아니다.
- [공통 경영 실습](../../../docs/refactoring-plan-v2/staging/examples/business-decision-lab.md), [실행 가능한 계산 검증](../../../docs/refactoring-plan-v2/staging/examples/business_decision_contracts.cjs).
