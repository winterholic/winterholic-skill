# B2B SaaS의 계정 가치
2026-12-31 · 판단 지식
## 구매부터 갱신까지
경제 구매자, 챔피언, 실사용자, IT/보안, 운영/관리자, 계약/조달의 역할은 회사 규모별로 겹칠 수 있다. 계약 획득→설치/권한/통합→팀의 의미 있는 과업→반복 가치→갱신. seat 구매와 실제 활성 seat, 기능 사용과 업무 성과를 구분. 관리자 요구가 실제 사용 마찰을 만드는지 조사한다.
## 수익과 도입의 분리
Stripe https://stripe.com/resources/more/net-revenue-retention-vs-gross-revenue-retention (검색 발췌 확인): 기존 고객 매출 유지에서 expansion 포함/제외 구분. 동일 시작 cohort/기간/통화. 시작 100, 확장 20, 축소 10, 이탈 15이면 NRR=95%, GRR=75%, 신규 매출은 제외. 분모 0이면 N/A. 계약 ARR와 청구 MRR, 실제 수금/매출 인식은 별개. 계정 수 이탈과 매출 이탈을 혼동하지 않는다.
## 요구의 재사용 가능성
가상의 대형 고객이 커스텀 승인 흐름을 요청: 표준 권한 모델로 반복 판매 가능한지, 계약상 필수인지, 다른 고객/운영/보안에 미치는 비용, SLA 및 지원 부담, 장기 유지/종료 조건을 검토. 독립 고객 요구·실제 딜 증거 없이 특정 기능을 시장 표준으로 확정하지 않는다. SSO/SCIM/감사 로그·테넌트 격리 요구는 고객·산업·계약·현재 공식 정책에 맞게 판단. 인증 보유를 주장하기 전에 실제 증거 확인.
## 결정
수주 가치와 성공 확률/시간, 도입 비용, 유지/갱신 가설, 기회비용, 데이터/보안 계약, 재사용성을 비교. 구매자에게 보고서만 주고 실사용자의 workflow를 방해하면 장기 가치가 떨어질 수 있다. 합성 사례의 비율은 시장 벤치마크가 아니다.

## v3: 계정 단위로 경제성과 도입을 연결
계약 logo, billing account, tenant/workspace, seat/user는 서로 다른 grain. 기업의 복수 tenant, 계약 합병/분리 및 reseller, trial과 paid, 통화·계약 기간·시점별 할인·사용량 요금을 정의. NRR은 시작 cohort의 ending recurring revenue/starting recurring revenue(정의에 맞는 expansion/contraction/churn); GRR은 각 기존 계정의 시작 대비 감소만 반영하는 정의로 신규와 확장을 제외. 서로 다른 계정의 확장과 감소를 netting한 뒤 GRR을 계산하면 이탈을 숨길 수 있다. 분모 0/환율·재활성·취소 예약·annual prepay/매출 인식 규칙은 별도 기록. 예: A 60→80, B 40→15, 신규 C 100이면 NRR 95%, GRR 75%, 신규 제외. 전체 매출 195/100=195%를 NRR이라고 하지 않는다. [W5-B1 실제 실행 사례](../../../docs/refactoring-plan-v3/pilots/product-decision-contracts/README.md)에서 동일 수치 실제 Python 실행.
시트 구매 대비 활성화율, 적격 업무 발생 계정 대비 성공 계정, 관리자 구성 완료와 사용자의 실제 업무 수행, 사용 깊이/팀 확산, 업무 처리시간·오류·재접촉, renewals. 계정 규모에 따른 user-weighted vs account-weighted 지표 및 미도입 계약/퇴사 사용자 제외 조건을 고정. 구매자가 보고 싶은 데이터와 사용자의 작업/프라이버시를 동시에 설계하고 개인 감시를 단순 활성화 수단으로 정당화하지 않는다. SSO/SCIM/감사·역할 권한은 판매 체크박스가 아닌 실제 joiner/mover/leaver, 계정 연결/해제, 접근 요청, 관리자 오류 복구와 지원 계약.
특정 고객 커스텀 요구의 표준화는 use case와 반복 가능성, 계약 조건, 구축/이행·장기 유지·지원·보안 및 데이터 이전/종료 비용을 함께 본다. 매출 확정 전 deal probability는 가설이며 RICE user reach와 계약 금액을 한 단위로 억지 합산하지 않음. 장애·규제·계약 약속은 별도 우선순위. Stripe NRR/GRR 공식 관련 본문 https://stripe.com/resources/more/net-revenue-retention-vs-gross-revenue-retention 2027-01-01 열람. 실제 B2B 고객/매출·계정 cohort 미검증.
