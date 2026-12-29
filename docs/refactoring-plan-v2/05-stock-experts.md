# stock-experts-skills — 개별 리팩토링 설계 (22개)

기준 67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9. 각 계획은 카탈로그·트리 및 표시된 일부 본문 확인에 근거한 가설. 기존 내용을 실행 전 감사한다. 조사 후보는 미검증. [공통 품질 계약](01-quality-contract.md) 적용. 투자 자문·실거래가 아닌 연구/모의 평가로 제한; 공통 evidence-source/decision/market-state 계약 보존. as_of, 공개 시각, 수집 시각, 상폐·기업행동·비용·미래 정보 금지. 원전 감사와 사후 채점 P0, 나머지는 P1. 데이터가 없으면 판단 유보.

## stock-behavioral

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-behavioral/SKILL.md) · references 4개 · 카탈로그/트리, 심층 감사 대기.
- 지식 및 판단 보강: 행동 편향·군중/심리와 실제 시장 미시구조 구분, 반대 관점 및 관측 한계.
- 조사·사례 후보: 행동재무 논문·공시/거래 데이터.
- 합격 과제: 사후 설명 아닌 사전 가설·반증·표본 밖 검증.

## stock-chief-strategist

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-chief-strategist/SKILL.md) · references 3개 · 주요 본문 확인.
- 지식 및 판단 보강: 시간축·학파·시장국면·불확실성 조율, 정보 중복·독립성·리스크·no_new_edge, 개인 오버레이 부재 fallback.
- 조사·사례 후보: 전문가 전체·공통 계약·실제 과거 판단.
- 합격 과제: 동일 사례에서 상충 의견·미확인 자료·시간축·새 정보 판정.

## stock-deepvalue

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-deepvalue/SKILL.md) · references 5개 · 카탈로그/트리, 심층 감사 대기.
- 지식 및 판단 보강: 청산가치·자산 질·숨은 부채·회계·가치함정·촉매·유동성.
- 조사·사례 후보: Graham, 원문 재무제표·공시·상폐 포함 데이터.
- 합격 과제: 시점 고정 valuation과 가치함정 반례.

## stock-dividend

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-dividend/SKILL.md) · references 4개 · 카탈로그/트리, 심층 감사 대기.
- 지식 및 판단 보강: 배당 지속성·현금흐름·배당성향·부채·총수익·세금·컷 위험.
- 조사·사례 후보: 공시·배당 정책·배당 축소 사례.
- 합격 과제: 고배당 함정/안정 배당의 총수익·현금흐름 비교.

## stock-execution

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-execution/SKILL.md) · references 4개 · 카탈로그/트리, 심층 감사 대기.
- 지식 및 판단 보강: 주문 유형·유동성·스프레드·슬리피지·거래비용·세션·시장 규칙.
- 조사·사례 후보: 거래소/증권사 공식, 시장 미시구조 문헌.
- 합격 과제: 모의 주문/체결의 비용·부분체결·리스크, 실거래 실행 금지.

## stock-factor-quant

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-factor-quant/SKILL.md) · references 4개 · 카탈로그/트리, 심층 감사 대기.
- 지식 및 판단 보강: 팩터 정의·노출·중립화·상관·거래비용·crowding·시점 데이터.
- 조사·사례 후보: Fama/French, AQR 공개 연구·원자료.
- 합격 과제: 워크포워드·상폐 포함·비용 반영·민감도.

## stock-garp

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-garp/SKILL.md) · references 4개 · 카탈로그/트리, 심층 감사 대기.
- 지식 및 판단 보강: 성장·가격·자본 효율·PEG 한계·성장 둔화·회계.
- 조사·사례 후보: Lynch 및 실제 재무/공시.
- 합격 과제: 고성장 저수익 vs 건전 성장의 가정 민감도.

## stock-growth

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-growth/SKILL.md) · references 4개 · 카탈로그/트리, 심층 감사 대기.
- 지식 및 판단 보강: TAM·성장 원천·unit economics·재투자·희석·밸류에이션·둔화.
- 조사·사례 후보: 공시/실적콜·성장주 사례.
- 합격 과제: 실제 시점의 성장 시나리오·실패·역산 밸류.

## stock-intraday

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-intraday/SKILL.md) · references 4개 · 카탈로그/트리, 심층 감사 대기.
- 지식 및 판단 보강: 장중 세션·미시구조·변동성·체결 가능성·비용·신호 과적합.
- 조사·사례 후보: 거래소 규칙·과거 틱/봉 데이터.
- 합격 과제: 시점 보존 모의 백테스트와 거래비용·낙폭.

## stock-macro

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-macro/SKILL.md) · references 4개 · 카탈로그/트리, 심층 감사 대기.
- 지식 및 판단 보강: 경기·금리·물가·유동성·환율·정책 경로, 발표시점/개정 데이터.
- 조사·사례 후보: FRED/ALFRED·중앙은행·통계기관.
- 합격 과제: 빈티지 데이터로 국면 판단, 예측 오차와 반대 시나리오.

## stock-ml-alt-data

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-ml-alt-data/SKILL.md) · references 4개 · 카탈로그/트리, 심층 감사 대기.
- 지식 및 판단 보강: 대체 데이터 출처·누수·라벨·비정상성·평가·비용/규제.
- 조사·사례 후보: 공개 논문·데이터 원천/약관.
- 합격 과제: purged/walk-forward 평가와 단순 baseline 비교.

## stock-momentum-runner

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-momentum-runner/SKILL.md) · references 4개 · 카탈로그/트리, 심층 감사 대기.
- 지식 및 판단 보강: 급등의 촉매·유동성·변동·거래정지·실행 비용·실패군.
- 조사·사례 후보: 거래소 공식, 공시·시점별 가격자료.
- 합격 과제: 급등과 실패 사례 동시 포함한 모의 재생 및 리스크.

## stock-pattern-theory

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-pattern-theory/SKILL.md) · references 4개 · 카탈로그/트리, 심층 감사 대기.
- 지식 및 판단 보강: 패턴 정의의 주관성·검출 규칙·반례·다중 검정·비용.
- 조사·사례 후보: 원전·학술 검증·가격 데이터.
- 합격 과제: 관찰자 간 일치·표본 밖 비교·무작위 baseline.

## stock-portfolio-risk

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-portfolio-risk/SKILL.md) · references 4개 · 카탈로그/트리, 심층 감사 대기.
- 지식 및 판단 보강: 상관·집중·변동/꼬리·유동성·스트레스·시나리오·리밸런싱.
- 조사·사례 후보: 공개 리스크 문헌, 시장 데이터.
- 합격 과제: 급변/상관 수렴/유동성 악화의 스트레스와 불확실성.

## stock-quality

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-quality/SKILL.md) · references 4개 · 카탈로그/트리, 심층 감사 대기.
- 지식 및 판단 보강: ROIC·현금 전환·회계 질·해자·지속성·산업별 적합성.
- 조사·사례 후보: Buffett 서한·공시·품질 팩터 연구.
- 합격 과제: 품질 높지만 과대평가 vs 저품질 함정의 반증.

## stock-scorecard

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-scorecard/SKILL.md) · references 1개 · 주요 본문 확인.
- 지식 및 판단 보강: 예측 시점·판단 근거·확률 캘리브레이션·성과/과정 분리·귀속·검증 무결성.
- 조사·사례 후보: 기존 ledger/공통 계약, proper scoring 연구.
- 합격 과제: 미래 정보 없이 판정·누락/수정 이력·Brier/실패 원인.

## stock-sector-rotation

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-sector-rotation/SKILL.md) · references 4개 · 카탈로그/트리, 심층 감사 대기.
- 지식 및 판단 보강: 산업 구조·경기·이익 수정·상대강도·구성 변화·회전비용.
- 조사·사례 후보: 공시·공식 산업/거시 통계·지수 자료.
- 합격 과제: 빈티지 자료로 국면별 상대성과 및 반례.

## stock-special-situations

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-special-situations/SKILL.md) · references 4개 · 카탈로그/트리, 심층 감사 대기.
- 지식 및 판단 보강: 스핀오프·합병·구조조정·기업행동·법적/실행 리스크.
- 조사·사례 후보: 공시/거래소·기업행동 사례.
- 합격 과제: 사전 조건/실패 확률·실현 비용·미확인 정보 표시.

## stock-statarb

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-statarb/SKILL.md) · references 4개 · 카탈로그/트리, 심층 감사 대기.
- 지식 및 판단 보강: 정상성·공적분·레짐 전환·공매/차입·거래비용·다중 탐색.
- 조사·사례 후보: 공개 페어트레이딩 연구·가격 데이터.
- 합격 과제: 비용/차입 포함 walk-forward·짝 선정 누수 검증.

## stock-swing

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-swing/SKILL.md) · references 5개 · 카탈로그/트리, 심층 감사 대기.
- 지식 및 판단 보강: 기간별 모멘텀·변동·갭·이벤트·체결 비용·손실 국면.
- 조사·사례 후보: 시장 가격·공시 및 공개 전략 연구.
- 합격 과제: 고정 규칙의 표본 밖·갭/비용 스트레스.

## stock-tail-risk

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-tail-risk/SKILL.md) · references 4개 · 카탈로그/트리, 심층 감사 대기.
- 지식 및 판단 보강: 꼬리분포·극단 시나리오·헤지 비용·옵션 경로·모델 한계.
- 조사·사례 후보: 공개 리스크 연구·거래소 옵션 자료.
- 합격 과제: 상승/급락/장기 횡보의 손익과 비용, 단정 금지.

## stock-trend

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/stock-experts-skills/stock-trend/SKILL.md) · references 5개 · 카탈로그/트리, 심층 감사 대기.
- 지식 및 판단 보강: 추세 정의·시간축·휩쏘·레짐·변동 조정·비용·베이스레이트.
- 조사·사례 후보: 공개 trend-following 연구·장기 가격.
- 합격 과제: 횡보/추세/급락 시점별 규칙 비교와 비용.

