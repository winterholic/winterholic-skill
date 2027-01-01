# 거시: 현재 보이는 과거와 당시 알 수 있었던 정보
2026-12-31 · St. Louis Fed [ALFRED](https://fred.stlouisfed.org/docs/api/fred/alfred.html), [Real-Time Periods](https://fred.stlouisfed.org/docs/api/fred/realtime_period.html) 공개 발췌 확인.
경제 지표의 대상 기간, 최초 발표/수정/가용 시간, 계절조정·연율/전년비 및 단위. 당시 분석에는 당시 빈티지를 사용. 합성 1월 GDP 성장 발표 2월 15일 +1, 3월 20일 -0.5로 수정이면 3월 1일 분석에 +1만 사용. 수치의 방향·변화·예상 대비 차이를 구분. 한국/미국 등 시장 간 달력/시간대.
성장·물가·금리·신용·환율·재정의 전달 경로와 시차, 이미 가격에 내포된 기대. 예: 금리 하락은 할인율에 유리할 수 있으나 경기 악화의 신호라면 이익 감소와 경쟁. Dalio 사분면·사이클은 해석 모형이지 고정 주기/수익 보장. 상충 지표와 비정형 충격에서 불확실성 표시.
실제 빈티지 자료와 시장 연결·국면 성과 미검증. 실시간 금리/정책은 공식 최신 확인.

## v3: 실제 발표 수정 이력
미국 BEA 2025Q1 실질 GDP 전분기 대비 연율은 5월 29일 2차 −0.2%, 6월 26일 3차 −0.5%, 9월 25일 연간 수정 −0.6%. 6월 1일에 9월 수치를 사용할 수 없다. 5월 29일 보고서의 advance −0.3%도 확인했으나 개발 fixture는 3개 발표만 보존한다. 같은 연간 수정에서 Q1 real GDI는 +0.2→+1.0%로 바뀌어 서로 다른 지표의 방향까지 분리할 필요. historical release ID, observation period, released_at/ingested_at, value, unit, seasonality, vintage_end, revision reason의 이력과 날짜뿐 아니라 시각/timezone을 저장. FRED의 real-time interval은 양끝 포함 날짜이며 기본 오늘 값과 ALFRED 당시 자료는 다르다. intraday backtest는 실제 발표 시간 및 vendor arrival 별도.
PMI 수준 50은 설문 확장/수축 경계이지 GDP 성장률 숫자가 아니다. level·3개월 변화·가속도를 구분. CPI YoY가 평탄하면 disinflation이라고 확정하지 않고 이번 calculator는 ±.2%p 사이를 미확정으로 처리(가설 threshold). 발표 surprise는 직전 시점의 예상과 실제의 차이이며 current/latest consensus를 과거에 소급 사용하지 않는다. 인플레 상승에도 실질금리/명목금리·기대인플레·기간 프리미엄이 다른 방향으로 움직일 수 있다. 금리 하락이 할인율 완화인지 경기침체 신호인지 earnings/cash flow 및 risk premium과 같이 본다. 외화자산 수익은 현지 총수익과 환율변화의 gross-return 곱, 환헤지 비용·basis·currency risk가 추가.
사분면/부채 사이클은 복수 causal hypothesis이며 경기전환의 실제 시점, policy reaction, 공급/수요 충격의 구분이 필요. map의 자산 이름은 미보정 학파 가설 목록(legacy key), 실제 기대수익/배분안 아님. 입력 결측 또는 경계는 미확정. 날짜별 3개 값의 선택 테스트 통과. 실제 ALFRED API·market replay 아님.
공식: https://www.bea.gov/news/2025/gross-domestic-product-second-estimate-corporate-profits-preliminary-estimate-1st-quarter ; https://apps.bea.gov/scb/issues/2025/07-july/0725-gdp-economy.htm (6/26 release 반영); https://bea.gov/news/2025/gross-domestic-product-2nd-quarter-2025-third-estimate-gdp-industry-corporate-profits ; https://fred.stlouisfed.org/docs/api/fred/realtime_period.html (직접 본문/공식 발췌 2027-01-01).

[실행 및 한계](../../../docs/refactoring-plan-v3/pilots/quant-risk-contracts/README.md).
