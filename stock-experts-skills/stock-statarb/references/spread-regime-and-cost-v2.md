# 통계차익: 통계적 관계와 실제 손익
2026-12-31 · CFA [Backtesting & Simulation](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/backtesting-and-simulation) 공개 발췌 확인; Chan/Avellaneda-Lee 원전 전문 미재확인.
공적분과 상관 구분; 정상성 검정은 모형·기간·표본에 의존. 관계가 미래에도 유지되거나 평균으로 반드시 돌아온다는 증거 아님. 페어 선택과 헤지 계수 fit은 훈련 구간, 검증 구간에 고정 또는 사전 정의된 갱신. 구조적 이벤트·공매도 가능/차입료·배당·환율·양 leg 미체결 위험 포함.
AR(1) phi=1+b에서 단조 감쇠 반감기 ln(.5)/ln(phi)는 0<phi<1일 때 적용; b<0만으로 충분하지 않다. 음수 phi는 진동형, 별도 모델. z-score는 무차원, 거래비용은 금액 또는 수익률이므로 z를 비용과 직접 비교하지 말고 예상 포지션 P&L과 공통 단위로 환산.
합성 phi=.5이면 반감기 1 period. 스프레드 기대 이동의 금액 환산과 실제 비용 및 발산 스트레스. 시장중립 명칭은 방향·팩터·유동성 위험 소멸을 뜻하지 않는다. 실제 통계 검정/페어 성과 미실행.

## v3: 통계 관계에서 실제 포지션까지
상관은 정해진 관측 변수의 선형 연관, 공적분은 I(1) 수준 변수의 선형 결합이 정상적인 관계를 갖는 모형. 수익률 상관과 수준 가격 상관은 별개. statsmodels coint의 augmented Engle-Granger는 no cointegration이 귀무가설, I(1) 및 trend/lag specification 가정, 일반 residual ADF의 critical value를 그대로 쓰지 않는다. 작은 p-value는 특정 표본의 귀무 기각 증거이며 future convergence를 보장하지 않음. 여러 페어를 탐색하면 false discovery, 구조 변화/공통 shock와 parameter uncertainty. log price hedge beta는 주수 비율이 아니라 elasticities이므로 actual quantity/notional로 변환해야 한다. level price 회귀의 intercept 및 잔차/center를 일관되게 사용. split, dividend, FX, asynchronous close, 거래정지/상폐 및 timestamps를 맞춘다.
AR(1) s_t=a+φs_(t−1)+ε. 0<φ<1에서 equilibrium a/(1−φ)와 반감기 −ln2/lnφ; φ<0 진동, |φ|>=1 비정상 또는 경계. φ가 1 근처면 반감기 민감도가 매우 크며 신뢰구간 필요. Hurst 간이 log-lag slope는 표본/추정기 의존이며 공적분 검정 대체 아님. pair_stats는 상수 분산/불충분에 None, lengths mismatch 오류, monotonic decay 범위 외 None. 시간 단위는 입력 sampling period이지 자동 일수 아님. zscore의 평균/표준편차는 train 또는 미리 정한 trailing window, 현재 observation 포함 여부 명시. 실현 spread 손익은 방향, 각 leg 수량·승수·FX, 양쪽 체결 비용/대차/배당·재조정, exit 여부. 표준편차 단위 z와 bp/원 비용을 직접 비교 금지.
두 leg의 일부 체결·borrow recall·corporate action·시장 종료 시간 불일치의 경로를 stress. 시장중립의 dollar/beta/factor neutrality는 다른 제약이며 모두 충족해도 liquidity·basis·tail 위험 남음. 관계 붕괴 시 추정 beta 변경과 손실 관리의 인과를 분리. 실험에서 .5의 monotonic half-life 1 period와 −1 진동, 상수 및 mismatch를 검증. 실제 공적분 검정/시장 replay 없음. https://www.statsmodels.org/devel/generated/statsmodels.tsa.stattools.coint.html 공식 검색 발췌 2027-01-01; Chan 원전 및 실제 페어 검증 미완료.

[실행 및 한계](../../../docs/refactoring-plan-v3/pilots/quant-risk-contracts/README.md).

## W7 정본 충돌 교정
W7 실행 보강: `scripts/cointegration_diagnostic.py`의 diagnose는 사전 정의된 training sample에서 상수 포함 augmented Engle–Granger 검정을 수행하고 추정 intercept/beta를 반환한다. apply는 검증 구간에 이를 고정 적용. I(1), 타임스탬프/결측, 추정 구간 및 다중 탐색은 호출자가 확인해야 하며 결과의 i1_verified는 false. 거의 완전 공선성은 p=0을 신뢰하지 않고 거부한다. Hurst log-lag **표준편차** 기울기에 2를 곱하지 않는다. [statsmodels coint 공식 문서](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.coint.html) 확인. 합성 공적분·독립 random walk·퇴화 입력 대조 테스트 통과; 실제 거래 검증 아님.
