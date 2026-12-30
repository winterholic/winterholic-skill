# 제품 측정의 정합성
2026-12-31 · 판단 지식
Kerry Rodden HEART https://www.kerryrodden.com/heart/ (검색 발췌 확인): 목표에 맞는 신호와 지표를 선택; 모든 HEART 차원을 하나의 점수로 합산할 필요 없음. Microsoft Research https://www.microsoft.com/en-us/research/articles/data-quality-fundamental-building-blocks-for-trustworthy-a-b-testing-analysis/ (검색 발췌): 결측 및 sample ratio mismatch가 실험 해석을 왜곡할 수 있음.
## Metric contract
이름/의사결정/단위(user/account/session/event)/분자·분모/적격 집단/기간·timezone/identity·dedup/late event/결측/제외/소스/버전/owner. event ID와 actor/occurred_at/ingested_at 및 스키마 변화를 기록. 동일 사용자 반복 이벤트는 unique funnel에 한 번, 이벤트 수 지표에는 여러 번 가능. 전체 유입 cohort인지 노출된 집단인지 명시.
## 퍼널·리텐션
동일 cohort/순서/시간창, 단계별 분모와 전체 전환을 분리. 예: 100 가입→60 시작→30 성공: 전체 30%, 시작→성공 50%. D7 exact=가입 후 해당 날짜 행동, rolling/unbounded=정해진 이후 관측창의 행동; 현재 시점까지 D7에 도달하지 않은 cohort는 미성숙으로 구분. timezone 및 late ingestion에 따라 결과가 달라짐.
## 인과 해석
A/B에서 assignment unit과 analysis unit, 기대 allocation, 실제 노출, instrumentation, SRM, 중복/간섭, 결측을 먼저 검사. p-value 유의성과 효과 크기/실무 가치·guardrail 별도. 반복 중간 확인·다중 지표 선택의 오류를 계획으로 통제. 사용자의 자발적 feature adoption과 성과 상관은 causal uplift가 아니다.
## 합성 심슨 역설
모바일 A 9/10=90%, B 80/100=80%; 데스크톱 A 20/100=20%, B 1/10=10%. 각 군 A 우세지만 전체 A 29/110=26.36%, B 81/110=73.64%. 집단 구성이 다르다. 동일 target mix로 표준화 또는 적절한 실험/모형으로 판단하며 무조건 segment 결론을 인과로 확정하지 않는다. 추적 변경·분모 오류가 있는 경우 의사결정 보류. 실제 제품 분석 미실행.
