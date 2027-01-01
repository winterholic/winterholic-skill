# 행동재무: 관측과 심리적 해석의 분리
2026-12-31 · Kahneman/Tversky/Shiller/Marks 기존 앵커 유지(이번 전문 재열람 없음). CFA [Backtesting & Simulation](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/backtesting-and-simulation) 공개 발췌의 편향 유의점을 평가에 적용.
매수/매도와 시장가격은 정보·유동성·제약·헤지·지수 편입 등 복수 원인. 과열/공포 라벨을 심리적 사실로 단정하지 않는다. 손실회피의 추정 계수는 특정 실험/모형의 결과이지 모든 사람의 상수 아님. 역발상은 그 자체로 엣지 아님.
사전 논거·반증·대안·기저율 및 행동 보류 조건, 반복 분석의 공통 데이터 중복. 가상 사례 100번의 유사 신호 중 60 성공이라 해도 현재 조건의 독립 확률 .6으로 확정하지 않는다. 결과를 본 뒤 논거 변경 금지. 모델/파라미터 탐색 로그와 실패 포함.
의견 수 또는 설명의 자신감을 독립 증거로 보지 않는다. 실제 심리/시장 예측력 미검증.

## v3: 심리 가설의 검증 가능성
Prospect theory의 reference point, gain/loss의 가치 함수와 probability weighting은 관찰된 선택의 설명 모형. 투자자의 손실 회피 계수, 과신, 처분효과는 동일인이 다른 환경·시간·stake에서 달라질 수 있다. 가격 상승과 신용잔고 증가만으로 참여자의 탐욕이나 의도를 식별하지 않는다. 예: 가격 상승 중 turnover 증가의 대안은 정보 반영, 지수 조정, 헤지 수요, 유동성 증가 등. 가격 자료에 더해 매수/매도 주체와 실제 제약·시점을 확인. CAPE는 특정 실질 이익 평활화/가격 배수이며 미래 장기 기대수익의 가설과 단기 전환 시점 예측을 구분한다. 비교 시장의 회계·금리·sector composition과 이익 적자 기간을 확인.
합성 점수의 각 percentile은 당시까지 관측된 동일 시장·정의의 기준 기간과 tie/missing 정책에 종속. 신용잔고의 절대 규모는 시총/거래대금·물가 변화에 따라 늘 수 있고 누적/flow와 잔액을 혼용하지 않는다. 역순 volatility percentile이 높은 안일함이라는 단일 해석도 가설. correlated inputs의 가중치는 독립 증거의 개수가 아님. 하나의 거래대금 percentile=90만 존재할 때 default weight coverage=.2, 부분 합성점수 90이라도 전체 상태는 미확정. 과거 분포를 만들 때 이후 데이터를 포함하지 않는다. 임계 80/20은 학파의 임의 기준이며 매매·반전 확률 아님. score coverage와 결측 원인, 동일 feature set의 비교 가능성을 기록.
투자 판단의 편향 점검은 사전 주장과 반증 조건, base rate의 표본/정의·발생 시점, 누락된 대안 설명, 독립된 검토와 결과 이후 수정 이력을 분리한다. 추세 지속과 역발상은 비용·시간·조건에 따라 다르게 검증; contrarian이 무조건 독립적인 판단인 것은 아님. 의사결정자 심리를 진단하지 않고 관측된 판단 과정과 가설만 평가한다. 60/100 사례의 성공 비율은 동일한 조건의 모집단과 표본 의존성, 선택 편향, 현재 국면 변화와 구별. Bernoulli 독립 가정에서도 비율의 표준오차는 sqrt(.6*.4/100)≈.049이며 독립이 아니면 더 복잡. 실제 투자성과·심리 실험 재현은 미실행. 합성 coverage와 invalid percentile test만 실행.

[실행 및 한계](../../../docs/refactoring-plan-v3/pilots/quant-risk-contracts/README.md).
