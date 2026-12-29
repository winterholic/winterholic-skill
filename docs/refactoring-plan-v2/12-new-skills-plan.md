# 신규 스킬 12개 추가 계획 — 총괄

작성: 2026-12-29 KST. 기준: f994c46fcc5aa7decd8f8052ef919bc8474fbdb6. 상태 PLAN_DRAFT. 사용자 선정 12개에 한정한다. 기존 [255개 인벤토리](inventory.tsv)는 기준선 그대로 보존하며, 신규 후보는 [new-skills-inventory.tsv](new-skills-inventory.tsv)로 별도 추적한다. 255개 중 1개 하네스 제외, 254개 개편 검토 + 신규 12개 검토 = 266개 작업 대상. 모든 신규 후보가 채택된다면 경로 수 267개(기존 통합/폐기 없다는 가정). 현재 스킬 실물은 여전히 255개이며 신규 스킬 구현·등록·실측은 하지 않았다.

## 1. 추가 철학과 선택 기준

기존 전문가의 이름이나 지침을 단순히 바꾸는 것으로 해결할 수 없는 책임 공백만 별도 스킬로 만든다. 각 후보는 (a) 독립적인 전문 지식과 판단 체계, (b) 구별되는 실제 결과물, (c) 다른 전문가와의 명확한 경계, (d) 기존 전문가 조합보다 가치가 증가하는 검증 가능성을 갖추어야 한다. 상세한 사례와 품질 기준·실제 완성물·대조 사례로 전문성과 감각을 전달한다. 실행 절차를 무의미하게 강제하지 않으며 특정 디자인·프레임워크·창작 도구를 정답으로 만들지 않는다. [공통 품질 계약](01-quality-contract.md)과 [BIZ 파일럿](11-biz-pilot-spec.md)의 원칙을 따른다.

## 2. 확정된 계획 범위

| ID | 후보 | 우선 | 고유 책임 | 기존 주도/보강 스킬 |
|---|---|---|---|---|
| NEW-B01 | biz-creative-director | P0 | 창작 방향·세계관·매체 간 일관성 | brand/product/UI/3D/motion |
| NEW-B02 | biz-game-designer | P0 | 플레이 경험·재미·규칙·레벨 | product/service-planner/UX |
| NEW-B03 | biz-video-director | P0 | 시간축의 서사·샷·편집·연출 | content-marketing/motion/ffmpeg |
| NEW-B04 | biz-sound-designer | P1 | 청각적 경험·사운드 자산·믹싱 | motion/video/ffmpeg |
| NEW-B05 | biz-instructional-designer | P1 | 교육 목표·커리큘럼·실습·평가 | life-learning/product/domain |
| NEW-D01 | dev-apple-native | P0 | Apple 네이티브 앱/플랫폼 | mobile-react-native/flutter/electron |
| NEW-D02 | dev-on-device-ai | P0 | 로컬 모델 런타임·변환·성능 | llm-engineering/agentic-architecture |
| NEW-D03 | dev-realtime-graphics | P0 | 실시간 렌더·GPU/셰이더·자산 | react/3D designer |
| NEW-D04 | dev-game-engineering | P1 | 게임 상태·시간·물리·상호작용 | system-design/react/graphics |
| NEW-D05 | dev-sdk-design | P1 | 외부 소비자 공개 계약·DX·호환 | rest-api-design/api-integration/system-design |
| NEW-D06 | dev-android-native | P1 | Android 네이티브 앱/플랫폼 | kotlin/mobile-react-native/flutter |
| NEW-W01 | product-release-audit | P0 | 실제 제품의 출시 준비도 판단 | senior-review/webapp-testing/ui-refine-loop/verification |

상세: [BIZ 5개](13-new-biz-skills.md), [DEV 6개](14-new-dev-skills.md), [Workflow 1개](15-new-workflow-skill.md). 우선순위는 실행 제안이지 사용자 수요 통계가 아니다. 초기 폴더는 현재 BIZ/DEV/workflows 경로를 사용한다. creative-experts 분리는 이번 범위 밖; 기존 경로를 깨지 않는다.

## 3. 라우팅과 전문가 협업 계약

라우터는 작업 목적/결과물/의사결정 책임을 기준으로 선택한다. 스킬 이름이 등장해도 자동 전체 로딩하지 않는다. 주도 한 명, 보강은 실제로 필요한 전문 판단만 요청. 전문 판단/실행/검증 역할은 분리하되 단일 에이전트로 충분한 경우 별도 에이전트 호출을 강제하지 않는다.

| 요청 | 주도 | 보강 필요 시 | 발동하지 않을 경우 |
|---|---|---|---|
| 세계관·시각·음악의 방향 통일 | creative-director | brand/3D/motion/sound | 버튼 하나의 CSS 수정 |
| 재미있는 월드/NPC/탐험 기획 | game-designer | creative/UX/level 지식 | 물리 충돌 버그 |
| NPC 상태/충돌/조작 버그 | game-engineering | graphics/native | 캐릭터 외형 비평 |
| 3D 프레임 드롭/그림자 | realtime-graphics | 3D designer, performance | 사용자 보상 구조 |
| 30초 제품 영상의 연출 | video-director | sound/motion/copywriter | mp4 재인코딩만 |
| 배경음·효과음·루프 | sound-designer | video/game-engineering | 영상 내 텍스트 수정 |
| 교육 실습/루브릭/튜터 설계 | instructional-designer | domain/learning/product | 개인 공부 일정 |
| SwiftUI/앱 상태·기기 테스트 | apple-native | on-device-ai, UX | React Native 전용 코드 |
| GGUF/로컬 추론의 메모리·품질 | on-device-ai | apple/android-native, llm-engineering | 서버 API 프롬프트 |
| 외부 개발자용 공개 API/SDK 1.0 | sdk-design | system-design/tech-writing | 단일 내부 CRUD |
| Compose/Android lifecycle | android-native | Kotlin, UX | Kotlin 문법 설명 |
| 실제 사용자 관점 출시 가능 여부 | product-release-audit | 해당 전문가/실행 검증 | 단일 diff 코드 리뷰 |

handoff packet: 목적·요구/비범위·제약·관측 증거·결정 책임·품질 기준·선택된 레퍼런스/출처·미확인·필요 산출물. creative director의 감성 의도는 downstream의 시각/오디오 제작 및 게임 경험 설계에, game designer의 규칙/피드백은 game engineering에, SDK 공개 계약은 release audit에 전달. 기술 제약이 발견되면 선택지/비용을 돌려보내며 임의로 목적을 삭제하지 않는다.

## 4. 조사·제작 기준

스킬별 상세 계획의 [발견] 출처는 이번 검색에서 페이지/검색 결과와 연구 적합성을 확인한 초기 근거다. 모든 원문 전문/최신 버전·라이선스·실물 재생·샘플 빌드를 확인한 것은 아니다. [후보]는 후속 탐색 대상을 뜻한다. 원문 검증과 출처 레지스트리, 상충 연구와 실제 결과의 수집이 RESEARCHED 조건이다. 전문 분야별 실제 작품·코드·실습·음원·검증 로그를 비교하고 사례 분석·적용 범위·반례·재해석을 문서화한다. 원본의 저작권/라이선스·개인정보를 확인하기 전 저장소에 복제하지 않는다. 유료 저서/교육/상용 제품은 링크와 허용된 분석, 자체 독자 예시로 대체한다.

권장 번들: SKILL.md(라우팅/품질/지식 탐색), INDEX.md(허브), references/(각 분야별 실제 분류), assets/ 또는 examples/(허용된 실물/독자 샘플), evals/(개발·선택 fixture와 봉인된 holdout의 관리 계약), scripts/(실제 실행 도구가 필요한 경우만), source registry 및 evidence. 파일 수는 성과가 아니다. 원칙마다 실제 사용자가 판단할 수 있는 관찰 근거·반례를 제공한다.

## 5. 평가와 채택

신규 스킬은 기존 자체 버전이 없으므로 A=스킬 미사용, B=현행 가장 적합한 기존 전문가 조합(필요 시 개편 완료본도 B2로 분리), C=신규 스킬+필요 최소 보강 전문가. 동일 모델/effort/도구/브리프/시간·토큰 예산. B에 불리하게 전문가 로딩을 제한하지 않는다. 개발/선택/봉인 holdout을 분리. 실제 결과물·실행 증거를 조건 라벨 없이 평가한다. 고비용 과제는 사전 샘플링 이유와 미실측 표면 표시.

공통 게이트: 신규 전문 책임의 실질적 개선, 기존 안전/정합/사용성 회귀 없음, 기존 전문가 조합 대비 합리적인 비용, 라우팅 false positive/negative 및 역할 충돌 확인. 디자인/영상/오디오/게임은 실제 렌더·재생·플레이, native/AI는 실제 기기와 로그, 교육은 실제 실습/채점과 가능하면 학습자 검증, release-audit은 실제 제품의 독립 증거와 판단을 확인. 실행 불가능하면 결과물 품질을 합격으로 표시하지 않는다. 목적에 맞는 독립 스킬이 아니라면 통합/보류/기존 확장 후보로 되돌린다. 사용자 승인 없이 기존 스킬을 제거하지 않는다.

## 6. 실행 웨이브 연계

- N0: 기존 전문가 본문·references·라우팅 중복 감사, 로컬 설치에 동일 스킬 존재 여부, 원전/라이선스, 신규 책임/기준선 평가 확정. W0/W1과 병행.
- N1: creative-director/game-designer/video-director 우선 제작 및 기존 BIZ P0와 공통 사례/평가 정본 합의. W1 파일럿의 교훈을 적용.
- N2: apple-native/on-device-ai/realtime-graphics 우선 개발; game-engineering/SDK/android-native 후속. W2 품질 인프라 및 W4 DEV 개편과 통합.
- N3: sound-designer/instructional-designer. W3 BIZ 및 N1과 의존성 검증.
- N4: product-release-audit. 각 도메인 전문가/검증 도구의 안정화 이후 통합 fixture 제작. 초기 요구/출시 판정 계약은 N0에서 확정 가능.
- N5: 전체 신규+기존 라우팅·경계·설치/이식·비용·독립 평가. W8/W9에 통합. 새 스킬이 통과하기 전 라우터에 자동 활성화하지 않으며, 미완료 상태는 명시.

별도 [신규 인벤토리](new-skills-inventory.tsv)의 상태는 PLANNED로 시작. 원문 감사·연구·설계·구현·정적 검증·효과 검증·독립 검토·수락의 순서 및 BLOCKED/REJECTED/MERGE_PROPOSED 상태를 사용. 기존 254개와 신규 12개의 진행 분모를 각각 보고한다. 하네스는 변경 제외. 이번 작업에서 기존 스킬 파일을 수정하지 않는다.
