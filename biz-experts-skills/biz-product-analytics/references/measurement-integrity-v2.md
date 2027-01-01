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

## v3: 코호트의 위험집단과 재방문
시작 사건과 적격 인원, exact-day/period, on-or-after/rolling retention, timezone과 기간 경계를 정의. exact D7은 D6보다 증가 가능(재활성); survival/rolling의 monotonicity와 혼동하지 않는다. 오늘 가입해 아직 D7에 도달하지 않은 사용자/기간은 분모 제외 또는 미성숙 표시; zero fill은 가짜 이탈. 로그 수집 장애·identity merge·중복·새 버전 이벤트 의미의 변화는 실제 행동 변화와 구분. 유저별 event는 stable unique ID와 timestamp로 dedup/sequence; event count와 unique users 구별. DAU/MAU는 같은 identity·대상과 하루가 해당 월 관측창 안에 있어야 0≤DAU≤MAU. 평균 일별 DAU vs 특정 일 DAU를 구분하고 MAU=0은 N/A.
[W5-B1 실제 실행 사례](../../../docs/refactoring-plan-v3/pilots/product-decision-contracts/README.md): [100,0,0,0,0]은 평탄하지만 가치 유지 0. 최근 세 변화가 2pp 미만이라는 fixture는 기술적 신호이며 검정이나 PMF 판단이 아니다. 적격 cohort maturity는 caller가 책임. 퍼널 단계별 분모와 순서, 최초/재시도/성공 정의, 중도 이탈과 뒤늦은 성공, 이벤트 누락 및 복수 세션을 명시. 완료 시간을 생략한 성공률은 오래 걸려 완료한 사람과 빠르게 성공한 사람의 차이를 숨김.
## v3: 실험 품질과 불확실성
assignment, exposure, eligible population, outcome capture, selected analysis 집단의 행 수와 unit을 비교. actual sample ratio mismatch는 추적/할당/필터의 문제 단서이며 그것이 없는 경우도 결측이나 양군 동일 손실, 작은 표본의 낮은 검정력 가능. synthetic 100/100→100/80에서 chi-square 2.2222, 근사 p=.136; .05를 넘지만 실제 capture loss를 알고 있으므로 해석 보류. 유의성만으로 통과 gate를 만들지 않는다. effect size 및 구간·실제 업무 가치/비용, multiple comparisons, 반복 peeking, pre-specified primary/guardrail 및 stopping, cluster dependence와 interference. 선택된 고객만의 분석은 ITT(배정 기준)와 다른 estimand. missingness의 원인·분모·민감도와 데이터 재수집 가능성을 검토. 
Microsoft Data Quality 및 SRM 공개 글 https://www.microsoft.com/en-us/research/articles/diagnosing-sample-ratio-mismatch-in-a-b-testing/ 2027-01-01 본문/검색 발췌 확인. 합성 SQL/Python 실제 실행일 뿐 실제 제품/실험/통계적 causal inference 검증 아님.
