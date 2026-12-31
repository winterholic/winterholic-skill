# 05 — STOCK 22 / LIFE 38: 실제 판단에 필요한 깊이와 정확성
기존 [05 STOCK](../refactoring-plan-v2/05-stock-experts.md), [06 LIFE](../refactoring-plan-v2/06-life-experts.md), [25 전체 개별 workpacks](../refactoring-plan-v2/25-stock-life-workpacks.md)를 역사적 입력으로 활용한다. 본문·공식 출처·예시·계산기·공통 계약까지 통합 감사. 실제 상담/투자/법률 판단을 대체하거나 수익 보장, 무단 거래, 실제 환자/계좌 정보 공개 금지.

## 1. STOCK — 22개
공통 연구: 투자 대가의 원전 관련 장/강연/서한/논문과 실제 사례의 시점별 공개 자료를 검토한다. 투자 성공담만 모으지 않고 손실·반례·시장 국면·거래 마찰·데이터 편향을 포함. 학파 간 투자 기간·전제·모형과 리스크의 차이, 같은 종목에 다른 판단이 타당한 이유를 구조화. 과거 사례는 당시 발표/수정/상폐·기업행동·거래 가능 시각을 고정; 미래 정보 사용 금지. 최신 공시·정책·시장 데이터는 실제 요청 시 공식 확인. 모든 통화·단위·비용·기간과 모형의 한계를 명시.
| 스킬 | 원리/실제 연구 |
|---|---|
| stock-deepvalue | Graham/Dodd 원전, NCAV/NNWC·회수율·채권 우선순위·촉매·value trap; F-001 교정 및 calculator/예제 검증 |
| stock-quality | Buffett/Munger 서한·경제적 해자·증분 ROIC·자본배분/회계; 실제 질 높은 기업과 value trap |
| stock-garp | Lynch·성장과 가격·PEG 분모/경기순환; 동일 성장률 다른 경제성 |
| stock-growth | Fisher·시장/경쟁·성장·희석·FCFF/FCFE/역DCF; 실제 공시로 가정 반증 |
| stock-special-situations | Greenblatt·이벤트 구조·확률·실현 조건·하방; 실패한 이벤트 포함 |
| stock-dividend | Weiss·지급 지속성·현금 흐름·총수익/세금·배당 삭감 |
| stock-trend | Weinstein 등 추세 이론·regime·봉 확정·비용·실패 국면 |
| stock-swing | O'Neil 등 추세/성장·갭·미체결·손실 위험; 역사적 반례 |
| stock-momentum-runner | 시장 미세구조·유동성/희석·거래정지·실제 체결 제약; 조작/과장 신호 경계 |
| stock-intraday | 가격 움직임 해석·거래 비용·슬리피지·체결 현실; 보수적 시뮬레이션 |
| stock-pattern-theory | Elliott/Wyckoff 등 학파 원전·모호성·사전 가설·객관적 반증 |
| stock-factor-quant | Fama-French/AQR·factor construction·PIT·비용·중복·수용량 |
| stock-statarb | Chan/Avellaneda-Lee·공적분/회귀·regime·반감기/비용 단위·실패 |
| stock-execution | Harris/Kissell·market microstructure·implementation shortfall·비용과 미체결 |
| stock-ml-alt-data | López de Prado·label overlap/leakage·walk-forward·대안 데이터 권리 |
| stock-macro | Dalio 등과 대안 모형·빈티지/정책 전달·국면·예상 대비 |
| stock-sector-rotation | 상대수익·경기/산업 구조·fund flows 정의·후행성과 반례 |
| stock-portfolio-risk | Markowitz/Kelly·공분산/집중/레버리지·VaR/ES·스트레스 |
| stock-tail-risk | Taleb/Spitznagel·payoff/carry·유동성/기간·비용과 실제 위기 |
| stock-behavioral | Kahneman/Shiller/Marks·기저율·편향/판단 기록·재현 한계 |
| stock-chief-strategist | 학파/시간축/근거 독립성·위험 불변식; 동일 공시 중복 카운트 금지 |
| stock-scorecard | 확률 사건·Brier/calibration·미채점/검증·학습과 holdout 분리 |
자료 후보: 원저자 공개 서한/강연/합법적 저서, Damodaran, French Data Library, FRED/ALFRED, SEC/DART/KRX/거래소 공식 문서, CFA 관련 자료. 출처와 적용 조건을 확인. 현행 주가/수익률 검증이 없는 합성 계산을 실제 성과로 쓰지 않는다.
실물 과제: F-001 최소 계산 회귀; 실제 공개 공시로 동일 기업의 학파별 가설과 추정/회수/가격 분리; 실제 발표 빈티지로 point-in-time 재현; 비용·상폐/미체결 포함 백테스트와 holdout; 급변/유동성/상관 스트레스; 실제 의견 충돌과 scorecard. 데이터 접근/검증 불가면 synthetic/blocked로 표시. 수익 향상 자체보다 판단 정확성·오류·리스크·가설 검증 가능성 우선.

## 2. LIFE — 38개
공통: 생활 판단은 전문 지식과 안전/관할/시효성을 함께 다룬다. 원전/현행 공식 절차·공인 가이드·체계적 연구·실제 사례를 확인하며 임상적 판단·개인 맞춤 법률/세무/보험 자문·위험한 행동은 적절한 전문가 및 현장 지시를 우선. 긴급 상황에서 자료 수집으로 신고를 지연하지 않는다. 공식 연락처·시행일·법률 요건·수치/단위·개인차 검증. 합성 계산/텍스트 검증은 실제 효과의 증명이 아니다.
| 스킬 | 심층 연구 및 사례 |
|---|---|
| life-banking-credit | 상환·금리·수수료/DSR·신용; 실제 공식 상품조건/가상 비교 |
| life-car-accident | 긴급 안전·증거·보험/과실·분쟁; 공식 대응·불확실 사례 |
| life-career | 직무 시장/채용 funnel·성장/건강/옵션 가치; 실제 공개 공고·전환 사례 |
| life-ceremony | 관계/지역/문화·언어·비용·상조 계약; 관행과 의무 분리 |
| life-cleaning-laundry | 소재/오염·세제·온도/건조·화학 안전; 제조사 표시 |
| life-concierge | 긴급도·관할·목적·라우팅; 복합/응급/비발동 실제 평가 |
| life-cooking | 맛/열/식감·재료 대체·위생; 독자 비교 및 안전 검증 |
| life-digital-security | 계정 보호·복구·개인정보·공식 경로; 안전한 자체 상황 |
| life-emergency | 공인 응급 안내·위험 신호·신고·연령별 조건; 실제 전문가 검토 |
| life-english | 실용 과업·수준·발음/의미·feedback; 실제 대화/전이 |
| life-english-usage | 문법/용법·register·collocation·코퍼스; 실제 문장 근접 비교 |
| life-fitness | 운동 적응·부하·회복·기술·안전·연구의 적용 범위 |
| life-fraud-response | 피해 유형·시간 민감 조치·증거·정지/환급 구분; 공식 절차 |
| life-insurance | 보장/면책·청구·갱신·약관/관할; 실제 약관의 가상 사례 |
| life-interior-repair | 재료·수분·누수·진단·DIY 위험; 전문가 경계 |
| life-japanese-usage | 경어·사회적 거리·문체/코퍼스; 같은 의미의 상황별 표현 |
| life-korean-usage | 공식 규범·허용/문체·의미·실제 문장 |
| life-learning | 인출·간격·인지부하·전이·초보/숙련 scaffolding; 실제 지연 과제 |
| life-legal | 사실/권리/요건·관할·기한/시효·증거/절차; 공식 조문·판례·한계 |
| life-medical-navigation | 긴급도·진료 경로·검사 이해·준비·약물/동반증상; 진단 금지 |
| life-mental-care | 안전·위기·기능·정서 지원·근거 및 전문 도움 |
| life-moving | 계약/전입/공과금·비용·보증금·서비스 |
| life-negotiation | BATNA·interests/positions·관계·tradeoffs·실제 사례 |
| life-nutrition | 식이 질·영양소·에너지/추정·질환/약물/불내증; 연구와 개인차 |
| life-personal-finance | 유동성·부채·위험·예산/목표; 가상 현금흐름·불확실성 |
| life-productivity | attention·workload·습관·도구 선택·측정 비용 |
| life-real-estate | 임대차/매매·권리·시점·현행법·금융/비용; 실제 공식 절차 |
| life-resell-secondhand | 상태/시세·위험·거래·보증 |
| life-science | 연구 설계·편향/재현·분야별 도구 선택·보고; 로컬 166종 별도 제외 |
| life-sleep | 수면 기회/질·주간 기능·약물/질환·공인 가이드 |
| life-small-business | 매출/부가세·현금/법률·사업 운영 |
| life-smart-buying | 총소유비용·제품 적합·후기 편향·공식 스펙 |
| life-speaking | 발표 목적·구조·청중/비언어·실제 연습/feedback |
| life-tax | 귀속연도·소득 분류·공제/경비·신고·시행일; 공식 계산 |
| life-telecom-saving | 요금제·약정·할인·위약금·총비용·현행 조건 |
| life-travel | 이동/계절/안전·비용·현행 규정·실제 일정 |
| life-welfare-subsidy | 자격·소득/재산·가구/지역·시행일·실제 선정 |
| life-writing | 독자/장르·의미/문체·편집·대조 |
후보 출처: 한국 법령/법원/국세청/금융위/복지로/정부24/공식 보험·거래기관, 질병관리청·보건복지부·WHO·공인 학회/임상 가이드 및 systematic review, 국립국어원·공인 사전/코퍼스·학습과학 원전. 실제 최신 접근과 전문가 확인을 표시한다. 기존 높은 위험도의 오류는 최우선 교정하고, 부정확한 자료를 단순 disclaimer로 보존하지 않는다.
