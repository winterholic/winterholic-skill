# W1 첫 구현 묶음 — 디자인·제품 경험 (2026-12-29)

기준 372dc01b75009622a24e935e2f4ea00887787029; branch refactor/skill-v2-w1-design-product. 상태 IMPLEMENTED / VERIFICATION_PENDING (독립 효과 평가 미실행). W0는 기준 트리/기존 큐 255+12 확인 및 이번 대상의 파일 열거만 수행; 전체 254개 원문 감사 완료 아님. 하네스 제외. 7개 기존 스킬의 frontmatter/책임·기존 scripts/실무 참조를 보존하면서 핵심 철학과 로딩 경로를 수정했다. 신규 스킬 생성 없음.

## 감사 근거 (부분 열람)

기준 SHA의 7개 SKILL.md와 참조 17개를 가져와 제목/섹션/주요 원칙·관련 문장을 확인. 모든 reference의 모든 줄, scripts 실행·실제 로컬 설치본, 사용 기록까지 전수 감사한 것은 아니다. 기준의 출처 및 기존 검증 결과를 새로 검증했다고 주장하지 않는다.

| 대상 | 기존 확인 근거 | 변경 |
|---|---|---|
| UI | SKILL.md L12–13, 47–55, 135 등; ui-checklist L10,54–55, korean-typesetting L8,18 | 미감의 단일 원인·여백/테두리 절대화 완화, 고급 시각 문법·타이포·표면/밀도·실물 |
| UX | SKILL.md 정체성/휴리스틱; heuristics-playbook | 과업/숙련/가역성·상태·회복·예외의 근거, 동일 정보 다른 표현 |
| DS | SKILL.md 정체성/토큰; token-naming L9 | 계층 수 절대화 완화, 메인/보조 팔레트와 역할·조합/레시피·표현 다양성 |
| Product designer | SKILL.md L12–13; product-design-process | 전환/행동 중심 목적에 정서·표현/즐거움·실제 경험·메커니즘 비교 추가 |
| Service planner | SKILL.md L12–13; spec-templates | 예외/문서 중심에 핵심 경험·사용자 동기·정책/상태/권한 추적 연결 |
| PRD | SKILL.md 신조·템플릿; prd-templates | 해상도 선택·대안/품질/경험 수용기준·실물 연결 |
| Discovery | SKILL.md 신조·윤리·OST; discovery-toolkit | 의견/행동/해석 구분·상충 관측·서로 다른 메커니즘/반증 |

보존: 기존 전문가 트리거 description, 위험/승인/개인정보 규칙, 기존 실무 도구 및 문서의 정본. 아직 남은 기존 단정/모순은 후속 교차 감사 필요. 기존 reference에 있는 정확한 수치/역사적 근거를 재작성하지 않았다.

## 초기 원전 registry (부분 열람, 2026-12-29)

- S01 Carbon [Typography style strategies](https://www.carbondesignsystem.com/building-blocks/foundations/typography/style-strategies): productive/expressive 및 혼합 맥락, 문서 부분 확인.
- S02 W3C [KLReq](https://www.w3.org/TR/klreq/) §7.1.1,7.2: 글자/어절 단위 선택 및 한영 혼합, 해당 부분 열람.
- S03 [DTCG Format Module 2025.10](https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/): group/token/alias의 포맷 규칙, 일부 열람. Community Group 보고서. 3계층/팔레트 개수를 표준 요구로 보지 않음.
- S04 [GOV.UK check answers](https://design-system.service.gov.uk/patterns/check-answers/): 확인→수정→복귀 및 입력 보존, 해당 부분 열람.
- S05 [Design Council Framework for Innovation](https://www.designcouncil.org.uk/resources/framework-for-innovation): 문제와 해결의 발산/수렴, 해당 부분 열람.
- S06 [Product Talk Discovering Solutions](https://www.producttalk.org/discovering-solutions/): 기회 발견과 해법의 가정 검증, 해당 부분 열람.
- S07 [Shape Up Principles of Shaping](https://basecamp.com/shapeup/1.1-chapter-02), [Write the Pitch](https://basecamp.com/shapeup/1.5-chapter-06): 이번 검색 결과에서 해상도/숨은 복잡성/제안 구조 확인, 전문 열람 미완료.
- S08 [WCAG 2.2](https://www.w3.org/TR/WCAG22/): 이번 검색에서 target/reflow 관련 내용 확인, 완전한 규정 재검증 또는 적합성 감사 아님.
- S09 Carbon [Color](https://www.carbondesignsystem.com/building-blocks/foundations/color/overview): 역할/테마 관련 검색 결과 확인, 전문 미열람.

공식 원전은 각자의 방법/규격을 설명하는 근거이며 이 변경의 실효성 증거가 아니다. 원전의 전체 라이선스 미검토; 원본 이미지/텍스트/에셋을 복제하지 않고 링크·독자 해석/합성 실물을 작성. 다음 연구에서는 전문서·학술·다양한 실제 완성물·가까운 실패 사례를 더 확보하고 별도 claim/question ledger를 완성한다.

## 실제 실물과 검사

- `biz-ui-designer/examples/surface-and-density-lab.html`: 독자 작성 합성 데이터 20건, 표/카드, 2테마, 검색/필터/정렬/선택 지속. Git blob SHA c4756f96d91a8d5bfe4ba4f769534393c6a3b016 — 로컬 검사한 파일과 동일.
- `biz-service-planner/examples/participation-service-design.md`: 독자 작성 합성 설계 사례. 3개 메커니즘, 4 요구·정책, 5 화면, 5 수용기준+정성 평가. 실제 서비스/사용자 연구/구현/성과 아님.

실제 실행: 로컬 Python Playwright + Chromium 144.0.7559.96. file:// 탐색은 런타임 정책에 차단되어 자체 작성한 HTML 파일의 텍스트를 page.set_content로 로드하여 검사. 파일 sha는 git hash-object로 확인. 외부 서비스 접속 없이 진행.
검사 로직: page.locator('#rows tr').count()==20; 표/카드 data-id 순서 비교; 첫 체크 후 카드 전환 checked 및 1건 선택 확인; review 필터 4건; amount 내림차순; NO_MATCH 검색 빈 상태; Forest 전환 후 선택 유지; 390/768/1440 폭에서 두 모드 documentElement.scrollWidth<=innerWidth 및 screenshot; pageerror 수; mode switch의 Tab/Enter; 1440x1000 두 테마에서 완전 노출 레코드 수 측정.
fresh output:
```
PASS: 20 records, view parity, selection persistence, filtering, sorting, empty state, theme
PASS: 390px both modes, no page horizontal overflow
PASS: 768px both modes, no page horizontal overflow
PASS: 1440px both modes, no page horizontal overflow
PASS: 0 page errors
Chromium 144.0.7559.96
indigo table fully visible records: 14
indigo card fully visible records: 12
forest table fully visible records: 14
forest card fully visible records: 12
PASS: keyboard Tab/Enter for mode switch
c4756f96d91a8d5bfe4ba4f769534393c6a3b016
```
실제 1440px 표, 390px 카드 스크린샷도 열어 관찰: 표는 금액 정렬/행 구분, 카드는 개별 기록 강조. 화면 전체가 아닌 표 영역의 가로 스크롤을 의도적으로 허용. 카드가 나쁘거나 표가 항상 우수하다는 뜻 아님. 화면 수치는 특정 환경의 예제 결과다. 스크린샷은 이번 로컬 실행에만 존재하며 repo에는 저장하지 않음.

## 미실행과 다음 수락 단계

- 기존 스킬의 전체 baseline A/B 및 개편 C 독립 블라인드 실측, holdout, 실제 사용자/독립 전문가 평가 미실행. fixture 기능 검증을 스킬 효과 검증으로 간주 금지.
- P-A의 감성 랜딩/세 번째 표현/에이전트 없는 독립 조립, 교육/3D/영상 등 전체 파일럿 미실행.
- 전체 WCAG/보조기술/터치/실기기 검사, 실제 조립 비용·사용성/미적 선호, 합성 서비스 실제 구현/독립 기획 감사 미실행.
- 기존 scripts 전체 테스트, 로컬 설치 mapping, 모든 기존 ref 원문/링크 및 주장 전수 감사 미실행. 새 원전의 전문 조사/연구 ledger·실물 라이선스까지 완료 아님.
- 다음 묶음: 디자인/기획 P0의 나머지(brand/graphic/illustration/motion/3D/character/product manager/strategy/copywriter) 및 창작 전문가 초기 연구; 동시에 W1 7개는 독립 효과 평가 및 근접 반례/실물 추가 후 수락. 이 변경만으로 완료율 상승 처리 금지.

기준선·증거 보존, 하네스 및 타 스킬 파일 무변경. 기존 254개 중 7개 구현 상태, 나머지 247개는 본 작업에서 미착수; 신규 12개 미착수. 수락 0.
