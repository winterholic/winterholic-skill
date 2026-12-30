# Wave P-A / P-B / P-D — 디자인·기획 판단 라이브러리 1차 구현

2026-12-30 · baseline 372dc01b75009622a24e935e2f4ea00887787029 · 범위: 기존 BIZ 전문가 6종.

이 변경은 계획 수립이 아니라 SKILL.md 진입점에 연결한 전문 판단 지식 초안이다. 기존 트리 기준 분모 255/신규 후보 12는 그대로이며 다른 워크패킷의 상태를 일괄 변경하지 않는다.

| 스킬 | 신규 reference | 본문 감사 결과/변경 초점 |
|---|---|---|
| biz-ui-designer | references/visual-grammar-v2.md | 시각적 인상·밀도·카드/경계·타입·색·구성 언어를 선택하거나 AI 슬롭을 교정할 때 먼저 읽는다. 기존 수치/판정표는 출발점이며 제품 맥락·실제 렌더를 이기지 않는다. |
| biz-ux-designer | references/interaction-judgment-v2.md | 흐름·실패 복구·고빈도 작업·몰입형 경험·선택 UI 설계에서 읽는다. 선택지 개수나 반응시간 휴리스틱은 법칙이 아니다. |
| biz-design-system | references/composition-grammar-v2.md | 토큰/팔레트 설계, 조립 자유도, 컴포넌트 조합·variant·확장성·테마의 의사결정 시 읽는다. 토큰 수나 컴포넌트 수로 품질을 판정하지 않는다. |
| biz-product-designer | references/experience-concepts-v2.md | 제품 정체성, 재미·감성·신뢰·핵심 경험과 대안 탐색, 프로토타입의 적절한 해상도를 판단할 때 읽는다. 정량 outcome과 감각 품질을 별도로 증명한다. |
| biz-service-planner | references/experience-policy-model-v2.md | 새 경험을 기획하거나 여러 화면/정책이 얽힌 기능을 명세할 때 읽는다. 신규 탐색에서는 IA/정책 확정 전에 핵심 경험과 위험 가설을 비교한다. |
| biz-prd-writing | references/decision-quality-v2.md | 기획안의 수준과 PRD 문서 품질을 분리해 검토하거나 고위험 요구/수용기준/범위·증거를 설계할 때 읽는다. |

- KEEP: 기존 trigger/역할 경계·운영 화면 불변식·기존 스크립트와 reference 유지. 본문 6개는 확인. 번들 전체 원문 감사 및 설치본 대조는 미완료.
- UPDATE: 기존 본문에 일반 규칙으로 읽힐 수 있는 고정 개수·단정형 시각/접근성/검증 주장을 제한하고 조건을 추가. 신규 reference는 실제 전문 결정의 조립·반례·검증을 다룬다.
- Sources: Carbon table guideline, GOV.UK Check answers 및 Error summary 공개 예시, DTCG Format/Resolver 2025.10, W3C WCAG 2.2, Product Talk OST, Basecamp Shape Up의 직접 자료를 확인. URL과 확인일은 해당 reference에 포함. 이미지/예시 HTML 원본 재배포 없음. 합성 사례와 해석을 실제 관찰과 구분.
- NOT_RUN: 실제 렌더 및 visual critique, 설치본/호출 평가, A/B/C baseline/holdout, 외부 구현자·사용자 테스트, 기존 스크립트 실행. 따라서 전문 성능 향상/파일럿 수락을 선언하지 않는다.
- 다음 실측: 11-biz-pilot-spec D01~04/P01~04의 요구를 사용해 서로 다른 실물·상태 fixture 제작. 동일 브리프/예산에서 A(미사용), B(기존), C(개정) 비교. 별도 holdout, 블라인드 평가, 비용/품질/불확실성을 기록.

## 구조 사전검사

- biz-ui-designer: frontmatter 보존=true; 기준 blob d68c4d59b5d0f34274b8779d7cacdfff4fdb1fe0; 신규 reference 연결 및 동일 커밋 내 작성.
- biz-ux-designer: frontmatter 보존=true; 기준 blob b713ce342e724c1a672433bbaa23abff8a3cb7fd; 신규 reference 연결 및 동일 커밋 내 작성.
- biz-design-system: frontmatter 보존=true; 기준 blob 10f42812f59d4739dd3944f4e9c1134fd04b4bc9; 신규 reference 연결 및 동일 커밋 내 작성.
- biz-product-designer: frontmatter 보존=true; 기준 blob a8eb6ca69b149d7dbf5a6ab65523ee7ad9ede84f; 신규 reference 연결 및 동일 커밋 내 작성.
- biz-service-planner: frontmatter 보존=true; 기준 blob 412c180ca1e79510232c603b09f1d3d6ba3f151e; 신규 reference 연결 및 동일 커밋 내 작성.
- biz-prd-writing: frontmatter 보존=true; 기준 blob 881da82a70b40220a28a1cde2ba53425f29d66ea; 신규 reference 연결 및 동일 커밋 내 작성.
