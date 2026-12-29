# sub-skills — 개별 리팩토링 설계 (11개)

기준 67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9. [공통 품질 계약](01-quality-contract.md) 적용. 본문이 앞선 조사에서 확인된 주요 글로벌/워크플로우 스킬 외에는 트리·역할 기반의 계획 가설이다. 실행 시 원문과 실제 설치본·참조·스크립트·라이선스를 감사하고, 이미 충분한 지식은 보존한다. 절차형은 전문 지식을 무조건 추가하지 말고, 실제 작업 효율과 오류 방지 효과를 기준으로 유지/축소/확장한다.

## animate — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/sub-skills/animate/SKILL.md) · references 0개.
- 유형: 모션·창작.
- 개편 가설: UI 모션과 연출 구분, 리듬/타이밍·의도·성능·reduced motion, biz-motion-designer와 상호 역할.
- 조사·완성물 후보: Material motion, 실제 UI/영상 클립과 실패 비교.
- 합격 과제: 클릭/전환/로딩의 실제 애니메이션 비교·가독·프레임.

## canvas-design — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/sub-skills/canvas-design/SKILL.md) · references 0개.
- 유형: 시각 창작.
- 개편 가설: 구도·편집·타이포·시각 문법·이미지-텍스트·다양한 레퍼런스 및 의도 명세; 브랜드/저작권.
- 조사·완성물 후보: 공개 포스터·편집·브랜드 디자인, 주석 달린 예시.
- 합격 과제: 동일 브리프의 다중 스타일 렌더링, 축소/인쇄/판독성.

## caveman — P2

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/sub-skills/caveman/SKILL.md) · references 1개.
- 유형: 문체/절차.
- 개편 가설: 압축 강도와 의미 보존, 위험/기술적 정밀도/문맥별 예외, 사용자가 원할 때만 적용.
- 조사·완성물 후보: 원문/압축 대조 사례.
- 합격 과제: 정보 보존·자연스러움·안전, 부적절한 발동 억제.

## code-walkthrough — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/sub-skills/code-walkthrough/SKILL.md) · references 0개.
- 유형: 설명/교육.
- 개편 가설: 독자 숙련도별 mental model·실행 흐름·상태/의존관계·핵심 불변식·예시와 실제 코드 연결.
- 조사·완성물 후보: 공개 코드 해설·다이어그램 사례.
- 합격 과제: 낯선 코드의 재현/수정 가능 여부, 사실과 추론 분리.

## docx — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/sub-skills/docx/SKILL.md) · references 0개.
- 유형: 산출 실행.
- 개편 가설: 문서 구조·스타일·표/페이지·한국어 글꼴·접근성·렌더링·호환, 기존 원본과 라이선스.
- 조사·완성물 후보: OOXML/Word/LibreOffice 공식 및 고품질 문서.
- 합격 과제: 실제 docx 렌더링·편집성·페이지 깨짐 검사.

## frontend-design — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/sub-skills/frontend-design/SKILL.md) · references 0개.
- 유형: 시각 창작.
- 개편 가설: 디자인 철학·문법·레퍼런스에 기반한 실제 고품질 화면, UI 전문가가 판단하고 실행 스킬이 구현; 획일적 anti-slop 금지.
- 조사·완성물 후보: 공개 제품/에디토리얼/업무 UI와 구현·반례.
- 합격 과제: 실제 responsive 렌더, 미감·의도·기능·접근성·다양성.

## next-best-practices — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/sub-skills/next-best-practices/SKILL.md) · references 0개.
- 유형: 외부 지식.
- 개편 가설: 버전/업스트림 정합·현행 프로젝트 적용, nextjs/dev-nextjs/imported/nextjs 중복 조정; 원본 보존.
- 조사·완성물 후보: Vercel/Next 공식 및 upstream pinned.
- 합격 과제: 버전별 사례·서버/클라·cache·호환 검증.

## pdf — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/sub-skills/pdf/SKILL.md) · references 0개.
- 유형: 산출 실행.
- 개편 가설: 텍스트/이미지/표/페이지의 실제 렌더 검토, 검색/접근성·인쇄·폰트·편집과 개인정보.
- 조사·완성물 후보: PDF 표준/도구 공식, 다양한 복합 문서.
- 합격 과제: 추출/생성/변환의 페이지별 정확도 및 시각 검사.

## pptx — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/sub-skills/pptx/SKILL.md) · references 0개.
- 유형: 시각 산출.
- 개편 가설: 내러티브·페이지/타이포·데이터 차트·시각 리듬·편집성, 발표 vs 배포 자료 구분.
- 조사·완성물 후보: 공개 발표자료·OOXML 및 실제 good/bad 슬라이드.
- 합격 과제: 원본 파일과 렌더, 작은 화면/발표 가독·차트 정확.

## vercel-react-best-practices — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/sub-skills/vercel-react-best-practices/SKILL.md) · references 0개.
- 유형: 외부 지식.
- 개편 가설: React 성능 패턴의 적용 조건/반례, upstream 버전·실측, dev-react/nextjs 중복 정리.
- 조사·완성물 후보: Vercel/React 공식, 실제 profile.
- 합격 과제: 렌더/번들/latency·기능 동등성 비교.

## xlsx — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/sub-skills/xlsx/SKILL.md) · references 0개.
- 유형: 산출 실행.
- 개편 가설: 모델 구조·수식/입력/출력 분리·정합성·민감도·표/차트·편집 가능성.
- 조사·완성물 후보: Excel/OOXML 공식, 재무/데이터 모델 공개 예시.
- 합격 과제: 실제 파일 재계산·수식·누락/오류·시각적 품질.

