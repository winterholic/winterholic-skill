# GARP: 성장 분모의 질
2026-12-31 · Damodaran [Growth](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/valquestions/growth.htm) 공개 발췌 확인. Lynch 원전 전문 미재확인.
PEG의 PER/성장률 시점(과거/예상)과 % 단위 일치. EPS 음수/0/기저효과 및 일회성 이익에는 PEG 부적합. trailing과 forward를 섞어 단일 기준으로 순위화하지 않는다. 가상 PER 18, EPS 성장률 12%라면 PEG 1.5; 30%라면 0.6. 낮은 PEG 자체는 저평가의 증거가 아니라 성장 지속성에 대한 가설.
매출 성장과 마진/재투자/주식수 변화로 EPS를 분해. 자사주나 희석·세금의 영향을 구분. cyclicals의 정점 이익과 정상화 이익, 업종/금리/위험에 따른 배수 차이. 하방·기준·상방 가정과 반증. 실제 미래 성장률이나 투자수익 미검증.

## v3: 성장률과 배수의 비교 가능성
Damodaran PEG 원문은 성장률로 나눠도 위험, 성장, 재투자 효율/현금흐름의 영향이 제거되지 않는다고 설명. 높은 성장률을 얻기 위한 신규 자본 비용이 더 큰 회사가 동일 성장률에서 낮은 PEG를 보일 수 있다. 고위험 기업도 할인율 때문에 낮은 PEG일 수 있다. 따라서 PEG 1을 공정가치의 수학적 등식으로 해석하지 않는다. 기업별 tax/financial leverage와 경기 주기의 EBIT·NI, share count, SBC·convertibles 및 일회성 손익을 분해한다.
EPS CAGR은 시작/종료가 양수인 비교 가능한 annual periods의 비율. EPS 10→12→15면 2기간 성장률 약 22.47%; 10→−1→15는 endpoint만 계산하면 손실 구간을 숨기므로 단순 스크린은 N/A. 평활 endpoint의 2개 연도 평균은 시간상 midpoint 간격 n−2를 쓰되 평균의 정의/비교 가능성을 명시하고 실제 원자료를 보존. 재작성/주식분할·회계 기준·희석 EPS, 인수에 따른 연결 범위, historic/trailing vs forecast 기간을 고정. EPS 0 근처로 회복할 때 매우 높은 성장률은 지속 가능한 성장과 구별. 미래 컨센서스에는 당시 발표·수정 시각과 예상 기간이 필요하며 나중의 실제 실적을 과거 예상으로 사용하지 않는다.
PEGY는 성장과 배당 yield의 합을 쓰는 학파의 휴리스틱이지 total return valuation이 아니고 배당 수익률과 성장률 사이의 자본배분 관계를 무시할 수 있다. PER·growth·yield는 단위 명시(성장 12%=12). 배당으로 음의 성장 분모를 억지로 양수화하지 않는다. 실제 이익 성장은 가격·수량·margin·tax/interest·주식수 및 인수 효과로 나누고, 높은 EPS growth와 현금흐름이 함께 개선되는지 확인.
## 실물 및 반증
[W4-A 실제 재무제표와 계산 검증](../../../docs/refactoring-plan-v3/pilots/investment-contracts/README.md): MSFT FY23/24/25 희석 EPS 9.68/11.80/13.64 USD, 연간 2기간 CAGR 18.7051%; FY25 EPS +15.59%인데 단순 FCF proxy는 −3.32%. 실제 price/forward consensus가 없으므로 PEG/적정가를 실제 회사 숫자로 만들지 않는다. 테스트는 synthetic PER 18, growth 12 → 1.5와 음수/0/NaN 거부 및 실제 EPS CAGR. Lynch 원서 전문은 재확인 못함. https://pages.stern.nyu.edu/~adamodar/New_Home_Page/lectures/peg.htm Propositions/Analyzing PE/Growth, https://www.microsoft.com/investor/reports/ar25/index.html income/cash flow 직접 확인(2027-01-01). 과거 PEG의 투자 성과/PIT 백테스트 미실행.
