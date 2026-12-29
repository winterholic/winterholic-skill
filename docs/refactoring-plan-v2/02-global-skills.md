# skills — 개별 리팩토링 설계 (21개)

기준 67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9. [공통 품질 계약](01-quality-contract.md) 적용. 본문이 앞선 조사에서 확인된 주요 글로벌/워크플로우 스킬 외에는 트리·역할 기반의 계획 가설이다. 실행 시 원문과 실제 설치본·참조·스크립트·라이선스를 감사하고, 이미 충분한 지식은 보존한다. 절차형은 전문 지식을 무조건 추가하지 말고, 실제 작업 효율과 오류 방지 효과를 기준으로 유지/축소/확장한다.

## agentic-architecture — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/skills/agentic-architecture/SKILL.md) · references 10개.
- 유형: 판단형 지식.
- 개편 가설: 제품형 LLM 설계와 개인 하네스 구분; 패턴별 비용/품질/신뢰성/관측·안전, 실제 아키텍처 및 실패 사례, 최신 논문과 실무 비교; 모델·런타임 별도 지식.
- 조사·완성물 후보: 공개 agent architecture·RAG eval·durable execution 사례, provider 공식 및 논문.
- 합격 과제: 같은 요구의 단순/워크플로우/에이전트 대안, 실제 오류/비용/품질 예산과 검증.

## biz-experts — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/skills/biz-experts/SKILL.md) · references 0개.
- 유형: 라우터.
- 개편 가설: 전문가 이름이 아니라 결과물/판단 책임/사용자 의도를 분류; 디자인 감각과 기획의 복합 과제·자료 로딩 선택, 추가 전문가 조건.
- 조사·완성물 후보: 52개 책임 매트릭스, 기존 실패 발화·부정 사례.
- 합격 과제: 복합 프로젝트에서 주도·보강 선정, false positive/negative 및 비용.

## dev-experts — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/skills/dev-experts/SKILL.md) · references 0개.
- 유형: 라우터.
- 개편 가설: 구현 언어와 설계/운영 위험 분리; 스택이 명확하면 직행; 반복 오류·비개발 경계, 실제 검증 표면.
- 조사·완성물 후보: 92개 카탈로그와 복합 개발 요청.
- 합격 과제: 직행/복합/디버깅/일반 질문의 routing 정확성과 소비량.

## diagram-design — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/skills/diagram-design/SKILL.md) · references 61개.
- 유형: 시각 창작+실행.
- 개편 가설: 관계의 의미→정보 모델→시각 문법, 선 교차/정렬/그룹핑/시선/밀도, 독자별 추상화, 아이콘과 그림·텍스트 선택; 기존 geometry gate와 검증 유지.
- 조사·완성물 후보: Tufte/Munzner·공개 고품질 기술/업무 다이어그램·형식별 원본과 저품질 대비.
- 합격 과제: 같은 아키텍처를 개요/상세/업무독자용으로 렌더링하고 정보 보존·가독·미감·레이아웃/편집성 평가.

## find-skills — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/skills/find-skills/SKILL.md) · references 0개.
- 유형: 탐색.
- 개편 가설: 목적·권한·런타임·중복 기반 검색, upstream provenance·버전·라이선스·의존성·설치 전 검토와 안전한 fallback.
- 조사·완성물 후보: 공식 레지스트리/저장소의 다양한 품질 사례.
- 합격 과제: 후보 3종 비교, 존재/출처/호환/위험 확인, 자동 설치 금지.

## handoff — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/skills/handoff/SKILL.md) · references 0개.
- 유형: 절차+산출.
- 개편 가설: 다음 세션의 최소 충분한 맥락, 불변 요구·결정·실측·미실행·재현 위치와 재개점, task/general 압축 차이, 민감정보 누출 방지.
- 조사·완성물 후보: 실제 anonymized handoff/재개 전후, 실패 사례.
- 합격 과제: 새 컨텍스트에서 작업 재개 성공·불필요 재조사·요구 손실·길이 비교.

## harness-engineering — EXCLUDED

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/skills/harness-engineering/SKILL.md) · references 144개.
- 유형: 제외.
- 개편 가설: 최근 개편 결과를 그대로 유지. 이번 개편의 연구/유지보수/평가 패턴 참고만 가능.
- 조사·완성물 후보: 기존 evidence 디렉토리.
- 합격 과제: 해당 스킬·reference·eval·evidence 파일 변경 0.

## html-report — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/skills/html-report/SKILL.md) · references 4개.
- 유형: 시각 산출+절차.
- 개편 가설: 문서 유형별 정보구조·편집/타이포/차트·증거 탐색·긴 문서 밀도·인쇄/모바일, 레퍼런스 기반 템플릿 변주; 구조/시각 렌더 검사.
- 조사·완성물 후보: 공개 기술 보고서/RFC/실험/감사 문서의 실제 화면과 안티패턴.
- 합격 과제: 동일 데이터를 경영보고/감사/기술설계용 렌더링; 수치/가독/인쇄·접근성.

## life-experts — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/skills/life-experts/SKILL.md) · references 0개.
- 유형: 라우터.
- 개편 가설: 위험·긴급·관할·시점·사용자 목표에 따라 직접 답/라우팅/전문가 안내; 과학 라우터 설치 부재.
- 조사·완성물 후보: 38개 카탈로그·복합 사례·응급 안전 검증.
- 합격 과제: 응급 놓치지 않고 일반 질문 과잉 라우팅 방지.

## mcp-builder — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/skills/mcp-builder/SKILL.md) · references 0개.
- 유형: 설계+실행.
- 개편 가설: 도구 책임/스키마·오류·결과 크기·자격/권한·버전 호환·관측·테스트·도구 설명 품질.
- 조사·완성물 후보: MCP 공식 스펙/SDK·공개 서버 사례.
- 합격 과제: 격리된 샘플 서버의 계약/권한/오류/호환 테스트.

## new-writer — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/skills/new-writer/SKILL.md) · references 5개.
- 유형: 창작+판단.
- 개편 가설: 개인 문체를 텍스트 예시로 앵커링, 한국어 장르별 리듬·구체성·화용·상대와 관계·AI 지문, 지나친 교정/획일화 반례.
- 조사·완성물 후보: 허가/익명화된 실제 글의 before/after, 국립국어원 및 장르별 문장.
- 합격 과제: 원문 의도·사실·말투 보존, 블라인드 자연스러움과 상황 적합성.

## skill-creator — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/skills/skill-creator/SKILL.md) · references 5개.
- 유형: 제작 절차.
- 개편 가설: 지식/판단/창작/실행/라우터별 제작법, 원전·대조 사례·실제 산출물·lazy load·보안/라이선스·eval 설계; 기존 검사 도구 개선.
- 조사·완성물 후보: 이번 개편 품질 계약, 성공/실패한 스킬·기존 harness 방법론.
- 합격 과제: 서로 다른 3종 스킬 제작, 구조/발동/실제 성과 평가.

## skills-estimate — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/skills/skills-estimate/SKILL.md) · references 3개.
- 유형: 검증.
- 개편 가설: 정적 문서 평가와 동적 성과의 명확한 분리, 유형별 rubric·관측 가능 기준·독립/블라인드 평가·평가 불확실성.
- 조사·완성물 후보: 기존 14항목 rubric, 품질 좋은/나쁜 실물, 평가 방법론.
- 합격 과제: 문서 점수와 결과물 품질의 불일치 식별; 라우팅 및 회귀 검증.

## stock-experts — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/skills/stock-experts/SKILL.md) · references 0개.
- 유형: 라우터.
- 개편 가설: 시장 시점·데이터 확인·판단 목적·학파/위험 선택, 개인 오버레이/폴더 매핑 부재 처리.
- 조사·완성물 후보: 22개 스킬과 공통 계약, 투자 vs 데이터 수집 발화.
- 합격 과제: 단순 조회/투자 판단/코드 구현·사후평가의 경계 정확성.

## systematic-debugging — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/skills/systematic-debugging/SKILL.md) · references 2개.
- 유형: 절차+판단.
- 개편 가설: 증상 재현·경계 축소·반증·관측·가설 선택, 단순 버그와 복합 장애의 다른 비용, 안전한 복구.
- 조사·완성물 후보: 공개 장애 회고, 작은 버그 vs 다층 장애의 증거 패킷.
- 합격 과제: 심은 결함에 원인 정확도·불필요 수정·시도 수·회귀.

## test-driven-development — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/skills/test-driven-development/SKILL.md) · references 0개.
- 유형: 절차.
- 개편 가설: 실제 행위 중심 테스트, 탐색/레거시/정량·시각/데이터 작업별 예외, 구현 종속·가짜 green 방지.
- 조사·완성물 후보: Beck·공개 테스트 및 mutation 사례.
- 합격 과제: 같은 결함 수정의 TDD/기본 방식 비교, 회귀·비용·테스트 품질.

## ui-refine-loop — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/skills/ui-refine-loop/SKILL.md) · references 5개.
- 유형: 시각 검증+실행.
- 개편 가설: 정량 geometry 게이트와 질적 미감 분리; 설계 의도/사용 맥락·비교 레퍼런스·국소 수정/전체 평가, 실제 퇴보 감지 및 멈춤.
- 조사·완성물 후보: 동일 화면 before/after, 다양한 디자인 언어와 의도적 고밀도 화면.
- 합격 과제: 시각 블라인드 평가와 실제 브라우저 측정·사용성, 단순 박스 제거/점수 개선만 합격 금지.

## verification-before-completion — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/skills/verification-before-completion/SKILL.md) · references 2개.
- 유형: 검증 절차.
- 개편 가설: 변경 유형별 증거 수준·실제 목표/수용기준과 실행 검증 구분; 부분 검증·미실행·가짜 완료 방지.
- 조사·완성물 후보: 실제 성공/가짜 green/환경 불일치 사례.
- 합격 과제: 코드·UI·문서·배포 각각 증거 누락 검출, 비용 대비 과잉 검증 억제.

## web-browse — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/skills/web-browse/SKILL.md) · references 1개.
- 유형: 실행.
- 개편 가설: 정적/JS/인증 공개 경계, 실제 본문·원문/발행시점·출처, 추출 오류·안전한 데이터 처리, 설치/런타임 호환.
- 조사·완성물 후보: Playwright 공식, 허가된 동적 페이지·실패 fixture.
- 합격 과제: 본문 정확성, 빈/지연/에러·로그인/차단 시 정직한 fallback.

## web-design-guidelines — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/skills/web-design-guidelines/SKILL.md) · references 0개.
- 유형: 검증.
- 개편 가설: 접근성/기능/시각적 의도/컨텍스트 구분; guideline을 절대 규칙으로 오용 금지, 외부 최신성과 사용자 가이드 우선.
- 조사·완성물 후보: WCAG, HIG, Material, 실제 UI 비교.
- 합격 과제: 접근성 결함은 탐지하고 의도된 다양성은 보존; 오탐·누락과 실제 렌더.

## webapp-testing — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/skills/webapp-testing/SKILL.md) · references 0개.
- 유형: 실행.
- 개편 가설: 실사용 과업·상태·브라우저/뷰포트·키보드·네트워크·실패 복구·실제 배포 검증; 안정적 fixture와 증거.
- 조사·완성물 후보: Playwright 공식, 공개 웹 앱 테스트 사례.
- 합격 과제: 성공/실패·모바일·접근성·네트워크 오류와 테스트 flake 측정.

