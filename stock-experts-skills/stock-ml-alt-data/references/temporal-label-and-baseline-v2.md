# 금융 ML: 시점에 맞는 정보와 독립 검증
2026-12-31 · CFA [Backtesting & Simulation](https://www.cfainstitute.org/insights/professional-learning/refresher-readings/2026/backtesting-and-simulation) 공개 발췌 확인. López de Prado 원전 전문 미재확인.
feature 관측/공개/수집/실제 가용 시각, revision 및 label 시작/종료. 공개 후에도 가공/주문 지연 반영. 대안 데이터의 사용·재배포 권리와 대표성, 표본 선택·커버리지 변화. 개인정보/미공개 중요정보 사용 금지.
시간 분리와 겹치는 label 제거, 전처리/feature selection/튜닝은 훈련 구간 안에서, 최종 holdout 재사용 금지. CPCV/embargo는 모든 누수나 overfit을 제거하지 않는다. triple barrier는 동일 OHLC 봉에 두 장벽이 걸리면 순서 미확인. 거래 비용/미체결/시장 변화 반영, simple baseline 및 trial 기록, accuracy/F1과 경제적 성과 분리.
합성 train label [1,5], test [4,8] 겹침 → 제외; [1,3]은 시간 중첩 없음(다른 누수는 별도). 실제 모델·수익률·대안데이터 수집 미실행.

## v3: feature와 label의 시계
event 발생, 공개, 공급자 수집, 가공 완료, 모델 입력, 주문 가능 시각을 별도 필드. 예: filing accepted 이후 NLP 처리 3분이면 문서 발생 시각에 거래한 것처럼 평가하지 않는다. 뉴스 수정/삭제, ticker 변경, 표본 coverage·권리, 동일 뉴스의 재배포/중복을 관리. 공개 데이터라도 개인정보/비공개 중요정보를 무단 활용하지 않는다. financial labels는 start/stop/available_at과 censoring 기록. price-only triple_barrier는 샘플 사이 경로를 알 수 없고 실제 fill도 아님. 관측이 max_hold보다 짧고 barrier 미충족이면 unresolved(None), 정상 0 label은 실제 horizon 관측 후. 0은 여기서 timeout class이며 수익률 0이 아님.
시계열 split은 시간 정렬, feature pipeline/normalization·imputation·selection 및 모델 튜닝을 train 내부 fit. 겹치는 label interval 제거, test 시작 이후 label이 확정되는 train 제거, gap은 row 수 기준이라 irregular data 및 실제 horizon과 일치 여부 확인. TimeSeriesSplit은 forward order와 gap 제공하지만 금융 label interval purging을 자동 처리하지 않는다. 예: train[1,5]와 test[4,8] 겹치므로 제거, train[1,3]은 해당 중첩 없음. post-test future train을 사용하는 CPCV는 평가 목적과 실제 당시 배포 가능 모형의 구분, overlapping paths는 독립 성과 개수가 아님.
DSR은 selected Sharpe를 trial dispersion/independent-trial count 및 nonnormal moments의 가정 아래 보정한다. trial variance를 관측 Sharpe 자체에서 임의 생성하지 않는다. T와 Sharpe period 일치, kurt는 non-excess, skew/serial dependence, effective number of trials와 trial selection archive. single trial이면 zero reference PSR, N>1의 실제 variance 필요; correlated trials의 독립 근사는 오차. p=.95는 투자 실력 확정 확률 아님. DSR/PBO와 untouched holdout, simple baseline, slippage/coverage·class imbalance·calibration 및 실제 비용 후 경제적 손익 별도. 모델의 F1 향상과 포트폴리오 개선을 같은 결과로 취급하지 않는다.
공식 https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html 직접 본문, Bailey/López de Prado https://davidhbailey.com/dhbpapers/deflated-sharpe.pdf 공개 검색 발췌(전문·식 전체 재감사 아님), 2027-01-01. label/DSR/overlap 단위 회귀 통과, 실제 model fit·CPCV/PBO/HAC·시장 수익률 미실행.

[실행 및 한계](../../../docs/refactoring-plan-v3/pilots/quant-risk-contracts/README.md).

## W7 정본 충돌 교정
W7 DSR: Bailey/López de Prado 2014 [논문 초록](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2460551)의 선택편향·비정규 수익률 교정 목적 확인. DSR은 확률형 진단이지 연율 Sharpe 자체 또는 실전 성공 확률이 아니다. 입력 sr_hat과 trial 간 분산은 동일 비연율 관측기간 단위, T는 그 관측 수, skew와 non-excess kurtosis는 같은 수익률 단위. 서로 상관된 전략들을 독립 시도 수로 단순 합산하거나 시도 분산을 임의 대입하지 않는다. 자기상관·비정상성·시도 누락은 별도 한계. 0.95 초과를 출시/거래 승인으로 해석 금지. 이번 DSR 구현 자체 재실행하지 않음.
