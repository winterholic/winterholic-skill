# CIO: 전문가 의견을 더하는 것이 아니라 전제를 정렬
2026-12-31 · 기존 _shared 증거/결정/시장상태 계약 우선. 현재 카탈로그 20 전문가+라우터+scorecard=22개 공개 기준선; 개인 오버레이는 로컬 존재 및 사용자 요청에 의존하며 공개 저장소에 추가하지 않는다.
동일 기업·시점·통화·가격/공시의 참조 ID를 정렬. 동일 공시와 동일 가격을 사용한 가치/성장 전문가의 판단은 독립 관측 2개가 아님. 장기 가치와 단기 추세의 충돌은 시간축별로 분리. 가정·관측·미확인 및 반증의 명시. 임의 자신감 가중치를 통계적 Bayesian/Black-Litterman 추정으로 부르지 않는다.
합성: 가치 할인 가설, 단기 추세 약세, 유동성 미관측 → 각각의 근거/제약을 표시. 필수 위험·권한 제약 미충족이면 actionable 판정 보류. 새 증거 부재와 기존 논거 유지 구분. 사용자가 원하면 분석 관점 제공하되 주문·계좌 변경은 하지 않는다.
현재 시장 판단은 실제 최신 공식 출처, 필수 입력 부족 시 부분 결과/판정 불가. 실제 모델 라우팅·시장 성과 미검증.

## v3: 전문 의견의 증거 그래프
같은 thesis에 여러 전문가가 이름을 붙인 것과 새 사실의 확보를 구분한다. source_id, release/vintage, instrument/currency, observation/available_at, transform 및 shared upstream lineage를 evidence node에 붙이고 claim이 의존한 node를 연결한다. 같은 연차보고서의 EPS 성장률, ROIC 추정, PEG를 각기 계산하면 계산 관점은 다르지만 원천 독립성은 없음. 가격과 거래량을 사용한 추세/스윙/급등주도 동일 price event에 의존할 수 있음. 반면 공시상의 신규 설비 계약과 실제 고객 계약 이행·독립 데이터의 별도 측정은 서로 보완할 수 있으나 인과 관계/공통 오류도 검토. expert count를 곧 likelihood ratio로 취급하지 않는다.
동일한 사건/시간축으로 비교 가능할 때만 의견 합의/충돌을 집계. long-term cash flow 가치와 short-term 가격 약세는 반대 전망이라기보다 목적과 horizon의 차이일 수 있다. 위험 게이트는 hard constraint(권한·계좌 한도·실제 liquidity·필수 데이터)와 모델 위험/선호(추정 VaR·과열 가설)를 분리. missing critical evidence면 actionable decision은 미확정; 가용 관측과 가능한 분석만 제공. 서로 다른 예측 사건의 확률 평균은 통계적 합성이 아니며 Black-Litterman은 equilibrium prior, covariance, view matrix, view uncertainty 등 실제 모형을 요구. 임의 가중치는 정성 synthesis라고 표현.
공통 사례: 2025Q1 GDP를 6/1 분석에 사용할 때 5/29의 −.2%만 사용할 수 있다. 9/25의 −.6%를 인용한 macro/sector 의견은 새 독립 증거가 아니라 미래 자료 유입. 같은 5/29 발표에서 파생한 두 지표도 공통 발표/추정 체계의 영향을 받는다. decision receipt에는 as_of, 목적/horizon, 관측 및 파생, 불일치 원인, evidence gap, counterevidence, 미확정 상태와 변경 조건을 기록. 새로운 출처가 들어오면 이전 버전을 보존하고 어떤 전제가 바뀌었는지 비교한다. 실제 agent routing/evidence graph persistence·독립 전문가 합성은 미실행; 위는 검증 가능한 계약과 사례.

[실행 및 한계](../../../docs/refactoring-plan-v3/pilots/quant-risk-contracts/README.md).
