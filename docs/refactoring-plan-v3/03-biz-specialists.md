# 03 — BIZ 52: 전문적 판단·감각·실제 사례
기존 52개 전부의 개별 연구 질문·실물 과제는 [v2 03 기본 계획](../refactoring-plan-v2/03-biz-experts.md) 및 [v2 23 workpacks](../refactoring-plan-v2/23-biz-workpacks.md)의 스킬명 절을 입력으로 재사용한다. 아래는 이번 감사에서 드러난 깊이 부족을 해결할 v3 추가 지시. 해당 스킬의 기존 reference까지 감사한 뒤 필요한 부분만 통합한다. 아래 예시 원전은 조사 후보이며 검증 완료나 라이선스 허용을 뜻하지 않는다.

## A. 디자인·기획 6종: 최우선 수직 파일럿
| 스킬 | 심층 연구 축 | 필수 실물/대조 |
|---|---|---|
| biz-ui-designer | 시지각·Gestalt/시각 중량, 시선/정보 위계, optical alignment, 타입/한영/숫자, 편집 grid, 색/재질/깊이, 의도별 화면 언어, 데이터 밀도, 접근성 | Apple HIG·Carbon·GOV.UK·Material, 실제 Apple/Linear/Vercel/Stripe 등 접근 가능한 화면을 목적별로 직접 분석. 같은 기능의 관제·창작·상점·에디토리얼 4종과 near-miss. 카드 제거 전후의 장단점 |
| biz-ux-designer | mental model, affordance, cognitive load, 직접 조작, 상태 피드백, 오류 예방/복구, 숙련도, discovery와 제어권, 복합 과업 | 실제 가입/검색/편집/결제·다중 상태·권한·키보드 흐름; 숙련자 효율 vs 초보 발견성 대조 |
| biz-design-system | 원시/역할/컴포넌트 토큰, 팔레트 다대다·theme/density, semantic primitives, slot/variant/composite, recipe·extension, 조립 가이드, 성능·가변 타입·접근성 | DTCG/Carbon/Polaris/Material/Radix 등 실제 설계/API 분석; 같은 부품으로 다른 성격의 화면, 서로 다른 테마와 복합 상태; 부품 수가 아니라 조립 성공과 표현력 |
| biz-product-designer | 제품의 정체성·감성·재미·신뢰·동기, 경험/정보/행동 연결, 대안적 콘셉트, 서비스의 순간, 프로토타입 충실도 | 동일 목표의 메커니즘이 다른 대안, 실제 대표 경험/실물의 비평; 단일 화면과 전체 경험 구별 |
| biz-service-planner | 핵심 가치/동기·사용자 상황·핵심 루프·정책/IA/데이터·권한·상태·비동기·회복·운영, 창작형 경험과 실무 명세 연결 | 서로 다른 기획 3개를 실제 플레이/사용 가능할 만큼 구체화; 인터랙션 지도, 정책 모델, 미확정 영역, 독립 구현자 추측과 정책 충돌 검사 |
| biz-prd-writing | 문제와 해법의 분리, 가설과 증거, 대안/비목표, 기능·비기능 계약, acceptance·metric, 의사결정 이유 | 좋은 PRD와 문서만 훌륭한 나쁜 기획, 실제 요구→구현·검증 trace |

UI 추가 지시: 기존 evidence.md와 신규 visual grammar의 규칙을 병합/조건화한다. 박스·테두리·카드를 금지하지 않는다. 큰 제목/여백, 회색, 작은 카드, 동일한 배경을 무조건 정답으로 가르치지 않는다. 표·리스트의 비교축, 편집 패널의 조작 경계, 강조가 필요한 순간과 편안한 순간을 이유와 함께 정의. 업무/금융, 문서, 매거진/브랜드, 쇼핑, 창작 툴, 모바일 생활, 게임/몰입 등 유형별 레퍼런스를 실제 화면 관찰·시각 문법·근접 반례로 축적. 실물의 조형 품질을 자동 접근성 검사로 대체하지 않는다. 사용자 선호를 프로젝트별 overlay로 구분; 주색 2~6·보조 20여 개는 특정 프로젝트 요구이지 보편 법칙 아님.
서비스 기획 추가 지시: 기능 나열/IA 중심에 그치지 않고 왜 즐겁고 계속 쓰고 싶은지, 선택이 의미 있는지, 정서적 보상·기능적 가치·운영 제약이 어떻게 연결되는지 탐구. 새로운 사용자 경험이 만들어지는 여러 대안을 비교. 정책표가 완벽한 나쁜 기획을 통과시키지 않는다.

## B. 창작 기존 6종
| 스킬 | 조사·판정 축 | 실물 |
|---|---|---|
| biz-brand-designer | 브랜드 전략→기호/타입/색/모티프, 가변 아이덴티티, 시대/문화, 표현과 기능 | 실제 브랜드 가이드·Pentagram 등 제작자 사례의 관찰과 변주 |
| biz-graphic-designer | 구성/비례, typography, editorial rhythm, 포스터·패키지·정보디자인 | 서로 다른 매체와 편집 철학, 같은 카피의 키비주얼 대조 |
| biz-illustrator | 시각 언어·실루엣·색/선/표면·원근·캐릭터 일관성, 독자 스타일 | 적법한 작품 분석 및 독자 예제, 근접 스타일 오류 |
| biz-motion-designer | anticipation, timing, easing, continuity, choreography, 인터랙션 vs 연출 | 실제 클립의 시간축·곡선·전환과 reduced motion |
| biz-3d-designer | 카메라·명도·색관리·조명·재질·공간·실루엣, 사실적/스타일화·제약 | 실제 장면과 동일 카메라/모델의 조명·재질 변형 렌더, 근/원경 및 비용 |
| biz-3d-character-artist | 비례·해부/스타일화·의상/형태, rig/deformation·표정·연기·실시간 제약 | 캐릭터 turnaround/포즈/표정/동작·silhouette 비교와 실물 handoff |
후보 원전: Bringhurst, Refactoring UI, Tufte, Don Norman, Lupton, Albers, 제작자 공개 breakdown, Khronos glTF/PBR, Blender Studio. 작품과 설명의 출처/접근/권리 분리. 실제 원본을 보지 않은 출처 카드로 작품 분석 합격 금지.

## C. 제품·리서치·데이터 10종
| 스킬 | 전문 연구 및 실물 |
|---|---|
| biz-product-manager | 제품 포트폴리오·의존성과 기회비용; 실제 prioritization 실패/성공과 충돌 |
| biz-product-discovery | OST/JTBD·관찰/인터뷰·반증 가설; 실제 행동과 진술의 차이 |
| biz-product-strategy | 전략 선택·대체재·방어력/전환 비용; 실제 산업별 strategy case와 반례 |
| biz-growth-pm | 활성화·유지·network loop·성장/부작용; cohort 기반 실제/재현 실험 |
| biz-product-analytics | metric ontology, event grain, SRM, 인과·분해·retention; 데이터에서 재현 |
| biz-b2b-saas-pm | 구매자/사용자/도입·갱신·enterprise 요구와 경제성; 실제 구매 과정/계정 사례 |
| biz-ai-product-pm | task decomposition, failure severity, human review, eval/latency/비용; 실제 AI 제품 평가 |
| biz-service-designer | service blueprint·인계/복구·front/backstage; 다중 채널 실제 사례 |
| biz-ux-researcher | 샘플링·질적 코딩·triangulation·실험·연구 윤리; 상충 관찰 해석 |
| biz-data-analyst | grain·결측·인과·불확실성·데이터 품질/판단; 실제 공개 또는 독자 dataset |
조사 후보: SVPG, Product Talk, Shape Up, JTBD 원전, GOV.UK service manual, Microsoft 실험 연구, HEART, 데이터 실무 사례. 실제 사용자 데이터는 권한·동의·비식별 조건 준수. 분석과 비즈니스 판단을 분리.

## D. 마케팅·GTM 13종
| 스킬 | 심층 축 및 비교 실물 |
|---|---|
| biz-growth-marketing | 획득/유지·한계 CAC·채널 제약; 성장 루프와 광고 비용 대조 |
| biz-performance-marketing | 경매/입찰·증분성·소재 메커니즘·장기 가치; 동일 제품 creative 및 lift/한계 수익 |
| biz-content-marketing | 편집 방향·독자 가치·포맷/유통; 실제 우수 콘텐츠와 피상적 콘텐츠 |
| biz-seo-marketing | 검색 의도·인덱싱·사이트 구조·검색 품질; 실제 공식/공개 진단 |
| biz-brand-marketing | 기억 구조·mental/physical availability; 브랜드 성장/정체 사례 |
| biz-product-marketing | positioning·proof·launch; 대체재 기반 메시지 비교 |
| biz-social-media | 플랫폼 문법·attention/retention·표현·반응; 실제 클립/게시물 분석 |
| biz-crm-lifecycle | 상태·동의·빈도·캠페인 충돌·incrementality; 실제/재현 메시지 흐름 |
| biz-copywriter | 독자·어조·설득 구조·증거·문장 편집; 원전/실제 카피의 의도·near-miss |
| biz-pr-comms | 위기·사실·정정·이해관계자; 공개 사례 및 시점별 대응 |
| biz-marketing-analytics | attribution vs incrementality, MMM, 실험 불확실성; 실제 공개 데이터/대조 |
| biz-aso | 스토어별 discovery/conversion·현지화; 실제 listing 비교와 정책 |
| biz-go-to-market | entry motion·시장/채널 경제성·sales cycle; 시장별 진입 성공/실패 |
후보 원전: Sharp, Binet & Field, Dunford, Ogilvy, Schwartz, Google/Apple/플랫폼 공식 가이드. 원문 분석 없이 이름만 재사용 금지. 실제 광고 집행·고객 연락·게시·비용 발생은 별도 승인.

## E. 경영·조직·재무·운영 16종 및 라우터
| 스킬 | 심층 질문/산출 |
|---|---|
| biz-business-strategy | Porter 등 상충 전략·tradeoff·실제 경쟁 사례 |
| biz-business-development | 제휴의 경제성·협상/책임·실패와 계약 |
| biz-business-ops | 병목/실행 비용·운영 시스템의 고장 및 회복 |
| biz-ceo-founder | 불확실성·runway·조직/시장 선택·기회비용 |
| biz-community | 신뢰·규범·참여·moderation; 공동체 사례 |
| biz-cto | 조직/기술 투자·build/buy·TCO·진화·부채 |
| biz-customer-success | 도입·가치 실현·갱신·고객 상태 |
| biz-customer-support | 문제 triage·SLA·서비스 복구·지식 정본 |
| biz-finance-fpa | 재무 모델·cash flow·예산·예측 오차 |
| biz-fundraising | 자금조달·희석·조건·단계별 사례/공식 계약 |
| biz-management | 조직 설계·권한·feedback·실제 리더십 판단 |
| biz-okr-goals | 성과/산출 분리·지표 역효과·실제 목표 관리 |
| biz-people-hr | 직무/채용·공정성·현행법·증거 기반 평가 |
| biz-pricing-monetization | 가치 기반/원가/시장 가격·elasticity·packaging |
| biz-sales | 구매 상황·qualification·협상·실제 파이프라인 |
| biz-ux-writer | 상태/과업·명확성과 어조·다국어·오류 복구 |
| biz-chief-strategist | 적절한 단일 전문가/조합·충돌 책임·불필요한 라우팅 비용 |
각 분야 실제 성공/실패/근접 사례 및 의사결정 기록을 원리와 연결. Harvard ISC, DORA, SRE, IFRS, YC, OPM, GOV.UK 등 공식/원전 후보는 접근과 정확성 확인. 회계·법·HR은 관할과 전문 검토 경계 유지. 라우터는 실제 모델에서 복합/모호/비발동/신규 후보 격리를 측정한다.
