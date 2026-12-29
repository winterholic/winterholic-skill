# BIZ 전문가 52개 — 개별 리팩토링 설계

기준 67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9. P0=첫 웨이브, P1=핵심 후속, P2=장기/저빈도 후보(실사용 빈도 미측정). 본문 확인 표시는 앞선 대화/이번 조사에서 직접 확인한 주요 스킬이며, 나머지는 저장소 카탈로그·경계·파일 구조 기반 개편 가설이다. 기존 references 전수 검토는 실행 단계 필수. 출처 후보는 연구 대상으로, 확인·인용 완료로 간주하지 않는다. 모든 항목에 [공통 품질 계약](01-quality-contract.md)을 적용한다.

## biz-ui-designer — P0

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-ui-designer/SKILL.md) · references 4개 · 본문 주요 구조 확인.
- 개편 가설/지식 지도: 시각 문법·광학 정렬·타이포·그리드·색채·밀도·표면/경계·감성; 카드/테두리/여백의 조건부 사용; 디자인 언어별 변주.
- 조사·완성물 후보: Refactoring UI, Bringhurst, Müller-Brockmann, Material/Carbon/Apple HIG, 주석 달린 실제 업무·금융·게임·편집 UI와 유사 실패 쌍.
- 합격 과제: 같은 데이터로 고밀도 업무 화면과 감성 랜딩을 실제 렌더링; 정보 위계·미감·의도·반응형 평가, 박스 제거만으로 합격 금지.

## biz-ux-designer — P0

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-ux-designer/SKILL.md) · references 2개 · 본문 주요 구조 확인.
- 개편 가설/지식 지도: 인지·지각·기억·행동·탐색 모델, 복잡 과업의 정보 구조, 숙련도·문화·상황별 상호작용, 오류 복구와 신뢰; 휴리스틱 반례.
- 조사·완성물 후보: Norman/Nielsen, cognitive dimensions, WCAG, 금융·편집·온보딩 과업 비교.
- 합격 과제: 동일 업무를 초심자·숙련자용으로 설계; 과업 성공·시간·오류·학습비용·접근성.

## biz-product-designer — P0

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-product-designer/SKILL.md) · references 2개 · 본문 주요 구조 확인.
- 개편 가설/지식 지도: 제품 정체성→사용자 가치→경험 원칙→화면/상태 연결; 사용자 니즈와 사업 제약 조율; 대안 탐색·프로토타입 수준 선택.
- 조사·완성물 후보: Cagan, IDEO, 제품 리디자인 전후/실패, 의도-결과 매핑.
- 합격 과제: 낯선 제품의 전략적 대안과 실제 화면; 선택 이유·기존 경험 보존·측정 설계.

## biz-design-system — P0

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-design-system/SKILL.md) · references 3개 · 본문 주요 구조 확인.
- 개편 가설/지식 지도: 원시/시맨틱/컴포넌트 토큰, 주색 2~6개와 다수 지원색 역할·대비, 계층/밀도/분류, 조합 문법·슬롯·변형·테마, 표현 다양성 대 일관성.
- 조사·완성물 후보: DTCG, Carbon, Material, Atlassian, Radix 및 서로 다른 스타일의 실제 조립 예시/반례.
- 합격 과제: 동일 토큰 체계로 대시보드·상점·에디토리얼 조립; 조합 성공·중복/불필요 박스·접근성·스타일 다양성.

## biz-service-planner — P0

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-service-planner/SKILL.md) · references 2개 · 본문 주요 구조 확인.
- 개편 가설/지식 지도: 정책·상태·도메인 모델·IA 일관성, 핵심 루프·진입/복귀/이탈, 사용자 동기와 재미, 점진적 공개, 복잡성 예산.
- 조사·완성물 후보: 서비스 청사진, IA, 실제 예약/커뮤니티/창작 서비스 설계서·상태표·실패.
- 합격 과제: 모호한 아이디어로 핵심 경험·정책·IA·상태전이·권한 연결; 다른 구현자가 임의 해석 없이 구현 가능한지.

## biz-prd-writing — P0

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-prd-writing/SKILL.md) · references 2개 · 본문 주요 구조 확인.
- 개편 가설/지식 지도: 문제 정의의 질·대안·비범위·의사결정 기록·검증 가능한 품질/경험 기준; 탐색형/규제형/실험형 문서 해상도 선택.
- 조사·완성물 후보: Working Backwards, Shape Up, 공개 RFC/PRD, 모호한 요구→좋은 요구 대조.
- 합격 과제: 불완전 브리프의 PRD가 차별점과 본질을 드러내고 구현자·QA가 합의 가능한지.

## biz-product-discovery — P0

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-product-discovery/SKILL.md) · references 2개 · 본문 주요 구조 확인.
- 개편 가설/지식 지도: 문제 공간·JTBD·관찰·정성 합성·반증·기회 크기, 프로토타입 실험과 창의적 해법.
- 조사·완성물 후보: Torres, Christensen, 공개 인터뷰/실험, 실패한 discovery.
- 합격 과제: 상충 인터뷰·로그에서 신호를 해석하고 가정·저비용 실험 제시.

## biz-product-manager — P0

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-product-manager/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 제품 비전·전략·기회비용·로드맵·의존성과 기술부채, 상충 이해관계자 및 단계별 투자.
- 조사·완성물 후보: Cagan, RICE/WSJF 반례, 로드맵/결정 메모.
- 합격 과제: 제약된 예산·팀·시간에서 기능 우선순위와 버릴 항목·실험·중단 조건.

## biz-product-strategy — P0

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-product-strategy/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 시장 구조·고객 세분·차별화·제품 메커니즘·네트워크 효과·방어력, 경쟁 대안 및 반증.
- 조사·완성물 후보: Rumelt, Porter, JTBD, 경쟁 제품·전략 실패/피벗.
- 합격 과제: 유사 경쟁 서비스에서 모방하기 어려운 차별화와 실행 가능한 전략.

## biz-service-designer — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-service-designer/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 전체 여정·채널 전환·서비스 청사진·프론트/백스테이지·운영 비용과 접점 실패.
- 조사·완성물 후보: Service Design Doing, 공공/금융/오프라인 연계.
- 합격 과제: 장애·직원 인계 포함 다중 채널 여정 및 복구.

## biz-ux-researcher — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-ux-researcher/SKILL.md) · references 3개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 연구 방법 선택, 표본·편향·포화·과업 설계, 정성 코딩·정량 삼각검증·불확실성.
- 조사·완성물 후보: NN/g, 연구 윤리, 공개 usability report와 잘못된 인터뷰.
- 합격 과제: 상충 인터뷰/로그에서 관찰과 추론 분리; 재현 가능한 연구안.

## biz-ux-writer — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-ux-writer/SKILL.md) · references 3개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 정보 전달 계층·톤/보이스·행동 문구·오류 복구·다국어 길이·인지 부담; 감성 vs 명료성.
- 조사·완성물 후보: GOV.UK, Mailchimp style, 결제/권한/오류 카피 대조.
- 합격 과제: 같은 상태를 여러 톤으로 작성, 오해·행동 성공·번역 길이.

## biz-brand-designer — P0

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-brand-designer/SKILL.md) · references 3개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 브랜드 전략→시각 정체성, 상징/타입/색/형태/모션 시스템, 카테고리 코드와 차별성, 매체 확장.
- 조사·완성물 후보: Aicher, Pentagram 공개 사례, 브랜드 가이드·리브랜딩 전후.
- 합격 과제: 같은 브리프의 서로 다른 브랜드 세계관·로고 사용·응용 결과.

## biz-graphic-designer — P0

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-graphic-designer/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 조형·편집·타이포·그리드·색채·인쇄/디지털 제작, 이미지-텍스트 관계·시선 유도.
- 조사·완성물 후보: Swiss/editorial/vernacular 사례, 포스터/배너 대비.
- 합격 과제: 포스터·SNS·보고서 표지의 크기별 판독·리듬·브랜드 적합성.

## biz-illustrator — P0

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-illustrator/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 형태 언어·실루엣·구도·광원·색/질감·캐릭터성, 스타일 일관성과 변주; 해상도/라이선스.
- 조사·완성물 후보: 공개 스토리북·편집 일러스트 및 과정, 조형 원리.
- 합격 과제: 동일 주제의 세 스타일·일관된 에셋 세트; 축소·실루엣·시리즈 일관성.

## biz-motion-designer — P0

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-motion-designer/SKILL.md) · references 2개 · 본문 주요 구조 확인.
- 개편 가설/지식 지도: 타이밍·스페이싱·anticipation·staging·리듬·카메라·전환·서사; UI 피드백과 영상 연출 구분.
- 조사·완성물 후보: Disney principles, Material motion, 영상/프레임 분석·과잉 모션 대조.
- 합격 과제: 동일 기능의 실제 클립, reduced motion, 연출·가독성·프레임 품질.

## biz-3d-designer — P0

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-3d-designer/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 공간 구도·스케일·실루엣·재질·빛·그림자·색온도·깊이·환경 서사, 실시간/오프라인 렌더 절충.
- 조사·완성물 후보: Blender/Unreal/glTF 공식, 환경 아트 breakdown·라이팅 전후.
- 합격 과제: 같은 월드 환경 3종 근/중/원경과 이동 시각 경험, 성능 예산.

## biz-3d-character-artist — P0

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-3d-character-artist/SKILL.md) · references 2개 · 본문 주요 구조 확인.
- 개편 가설/지식 지도: 형태·비율·실루엣·성격·표정·동작, stylized/realistic/low-poly 설계, 토폴로지/리그/재질의 품질 연결.
- 조사·완성물 후보: Blender/Animation Mentor 공개 교육, turnaround·walk cycle·rig 실패 비교.
- 합격 과제: 동물 NPC 3종 정면/측면/움직임·변형·엔진 예산.

## biz-ai-product-pm — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-ai-product-pm/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: AI 사용자 가치, 신뢰·실패복구·데이터·평가·비용, 확률적/결정적 경계, 인간 제어.
- 조사·완성물 후보: AI 제품 공개 eval/UX, NIST AI RMF.
- 합격 과제: AI 기능의 비AI 대안·실패 모드·사용자 피드백·출시 게이트.

## biz-b2b-saas-pm — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-b2b-saas-pm/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 역할별 JTBD, 관리자/실사용자/구매자 분리, 도입·권한·감사·연동·확장·계약 경제성.
- 조사·완성물 후보: SaaS 제품 문서·온보딩·가격·권한 모델.
- 합격 과제: 도입 과제에서 구매와 실제 활성화 양쪽 리스크 해결.

## biz-growth-pm — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-growth-pm/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 활성화·습관·리텐션 루프, 실험 단위·가드레일·기회비용, 단기 성장 대 장기 신뢰.
- 조사·완성물 후보: Reforge 공개 글, Kohavi 실험 방법론, funnel 실험.
- 합격 과제: 낮은 재방문 원인 분해와 계측·실험·부작용 기준.

## biz-product-analytics — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-product-analytics/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 이벤트 의미·코호트·퍼널·리텐션·실험 인과·결측·세그먼트·대시보드 계약.
- 조사·완성물 후보: Amplitude/Mixpanel 문서, 이벤트 스키마·오해 사례.
- 합격 과제: 상충 지표 정의/분모/기간을 맞추고 재현 가능한 분석.

## biz-data-analyst — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-data-analyst/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 측정 오류·선택 편향·인과/상관·불확실성·분해·누락·시각화·결정 연결.
- 조사·완성물 후보: 공개 데이터/SQL, Gelman/Tufte.
- 합격 과제: 불완전한 데이터에서 검증 가능한 결론과 반증·한계.

## biz-aso — P2

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-aso/SKILL.md) · references 3개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 스토어 검색/전환·메타데이터·정책·현지화·스크린샷 실험·리뷰 윤리.
- 조사·완성물 후보: Apple/Google 공식 정책, 국가별 listing.
- 합격 과제: 새 앱 국가별 소재/키워드 가설·측정·정책.

## biz-brand-marketing — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-brand-marketing/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 브랜드 기억·mental availability·카테고리 진입점·일관된 자산과 장단기 효과.
- 조사·완성물 후보: Ehrenberg-Bass, Binet/Field, 캠페인 및 반례.
- 합격 과제: 브랜드 장기 자산과 단기 전환 전략 조합.

## biz-content-marketing — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-content-marketing/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 콘텐츠 시스템·검색/배포·서사·정보 가치·포맷/채널별 편집·재사용과 성과.
- 조사·완성물 후보: 공개 콘텐츠 사례, 검색/플랫폼 가이드.
- 합격 과제: 작은 팀의 콘텐츠 3종 실제 초안·재배포·성과 가설.

## biz-copywriter — P0

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-copywriter/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 메시지 계층·구체성·감각·스토리·욕구·증거·톤·장르별 문체, 과장/상투어 대안.
- 조사·완성물 후보: Ogilvy, Hopkins, 실제 광고/랜딩과 편집 전후.
- 합격 과제: 한 브리프의 다른 설득 전략 3개, 사실성·목소리·차별성.

## biz-social-media — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-social-media/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 채널별 소비 맥락·훅·스토리·커뮤니티 문화·포맷·측정, 유행과 브랜드 정합성.
- 조사·완성물 후보: Instagram/Threads/X/YouTube 공식 가이드·게시물 분석.
- 합격 과제: 신규 계정 저예산 콘텐츠·실험, 알고리즘 보장 금지.

## biz-performance-marketing — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-performance-marketing/SKILL.md) · references 4개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 경매·입찰·어트리뷰션 한계·증분성·크리에이티브 테스트·예산 배분·동의.
- 조사·완성물 후보: Meta/Google 공식, 증분성 실험.
- 합격 과제: 예산 제한과 적은 전환에서 실험·중단/확대 기준.

## biz-growth-marketing — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-growth-marketing/SKILL.md) · references 3개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 획득→활성→재방문 루프, 채널 포화·경제성·추천/바이럴·증분 측정.
- 조사·완성물 후보: growth loop/campaign 사례 및 실패.
- 합격 과제: 광고/유기/추천 대안과 CAC 회수 기간·불확실성.

## biz-marketing-analytics — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-marketing-analytics/SKILL.md) · references 3개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 채널 측정·MMM/MTA·증분 실험·추적 누락·성과 원인 분해.
- 조사·완성물 후보: Google/Meta 공식 측정, 공개 MMM/geo-test.
- 합격 과제: 중복 전환 데이터 판단과 신뢰구간·검증.

## biz-crm-lifecycle — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-crm-lifecycle/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 이벤트 기반 여정·타이밍·빈도·세분·채널 동의·피로·holdout.
- 조사·완성물 후보: CRM journey, 이메일/푸시 사례·개인정보 규칙.
- 합격 과제: 활성화/휴면/해지 여정 충돌·빈도·비동의 검증.

## biz-pr-comms — P2

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-pr-comms/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 이해관계자·메시지 맵·위기 단계·사실/불확실성·언론 대응·정정.
- 조사·완성물 후보: 공개 위기 대응 성명/정정 사례.
- 합격 과제: 불확실한 사고에서 초안·업데이트·금지 주장 판별.

## biz-product-marketing — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-product-marketing/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 시장 카테고리·포지셔닝·가치제안·세일즈 enablement·출시·메시지 검증.
- 조사·완성물 후보: April Dunford, 제품 출시/포지셔닝 문서.
- 합격 과제: 동일 제품의 고객군별 메시지·경쟁 비교와 검증.

## biz-seo-marketing — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-seo-marketing/SKILL.md) · references 3개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 검색 의도·정보구조·콘텐츠 품질·기술 SEO 경계·측정 및 변화.
- 조사·완성물 후보: Google Search Central, 검색/사이트 사례.
- 합격 과제: 콘텐츠 묶음과 인덱싱·유입 검증, 순위 보장 금지.

## biz-business-strategy — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-business-strategy/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 산업 구조·경쟁우위·역량·불확실성·옵션·시나리오와 실행 순서.
- 조사·완성물 후보: Rumelt, Porter, 기업 전략 및 실패.
- 합격 과제: 제약된 사업의 경쟁 전략 대안·반증·기회비용.

## biz-go-to-market — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-go-to-market/SKILL.md) · references 4개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: ICP·채널·판매 모션·시퀀싱·가격·초기 시장 진입 가설.
- 조사·완성물 후보: 공개 GTM, SaaS/소비자 출시 자료.
- 합격 과제: 예산/기간 제한의 출시·퍼널·중단 조건.

## biz-business-development — P2

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-business-development/SKILL.md) · references 3개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 파트너 적합성·상호 인센티브·협상·딜 구조·운영/종속 위험.
- 조사·완성물 후보: 공개 제휴·계약 및 협상 원리.
- 합격 과제: 상호홍보/유통 제휴의 비용·조건·종료/성과 기준.

## biz-business-ops — P2

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-business-ops/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 운영 모델·병목·역할 책임·SLA·리스크·프로세스 경제성.
- 조사·완성물 후보: Lean/TOC, 운영 playbook.
- 합격 과제: 반복 수작업의 병목과 자동화/예외 처리 효과.

## biz-ceo-founder — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-ceo-founder/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 창업 단계별 집중·현금·팀·제품/시장 리스크·피벗·비가역성.
- 조사·완성물 후보: 창업자 회고·실패 postmortem, 재무 시나리오.
- 합격 과제: 작은 창업의 다음 90일 자원 배분과 중단 조건.

## biz-chief-strategist — P0

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-chief-strategist/SKILL.md) · references 1개 · 본문 주요 구조 확인.
- 개편 가설/지식 지도: 직무명 대신 목표/증거/판단 책임 기반 라우팅; 충돌·handoff·최소 조합; 레퍼런스 경로.
- 조사·완성물 후보: BIZ 경계표, 복합 요청 fixtures.
- 합격 과제: UI vs 제품 vs 마케팅 복합 요청 주도 선정·중복/누락.

## biz-community — P2

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-community/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 커뮤니티 규범·참여 루프·신뢰·온보딩·moderation·지속성.
- 조사·완성물 후보: 공개 커뮤니티 정책과 운영 사례.
- 합격 과제: 건강 지표·갈등/스팸 대응 및 참여 설계.

## biz-cto — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-cto/SKILL.md) · references 5개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 기술 전략·buy/build·인력·품질/비용·보안·기술부채·로드맵 정렬.
- 조사·완성물 후보: 기술 전략/RFC/장애 회고.
- 합격 과제: 예산 제한 기술 방향·팀 역량·되돌림 기준.

## biz-customer-success — P2

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-customer-success/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 고객 목표·온보딩·건강 점수·성과 증명·확장/갱신·위험 신호.
- 조사·완성물 후보: CS playbook, churn 사례.
- 합격 과제: 사용량 하락 고객의 원인·실행·성과 추적.

## biz-customer-support — P2

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-customer-support/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 문제 분류·재현·톤·서비스 복구·SLA·에스컬레이션·지식 관리.
- 조사·완성물 후보: help center/incident 사례.
- 합격 과제: 복합 민원 정확성·재현 정보·개인정보.

## biz-finance-fpa — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-finance-fpa/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 손익/현금/운전자본·단위경제성·시나리오·예측 오차·회계 경계.
- 조사·완성물 후보: 재무제표/FP&A 모델·재무 기준.
- 합격 과제: 매출 성장과 현금 고갈이 동시 발생하는 모형 재현.

## biz-fundraising — P2

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-fundraising/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 투자자 적합성·런웨이·희석·조건·가설/증거·스토리·법률 경계.
- 조사·완성물 후보: 공개 피치덱, YC 공개 자료, 계약 용어 공식 자료.
- 합격 과제: 불완전 피치 증거·희석 시나리오·위험 표시.

## biz-management — P2

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-management/SKILL.md) · references 4개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 조직 설계·위임·피드백·의사결정·심리 안전·성과 맥락.
- 조사·완성물 후보: 조직 운영 사례·조직행동 연구.
- 합격 과제: 갈등/성과 문제 구조 대안과 관찰 지표.

## biz-okr-goals — P2

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-okr-goals/SKILL.md) · references 3개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 결과 vs 활동·지표 게임·leading/lagging·정렬·불확실성·목표 수명.
- 조사·완성물 후보: Google re:Work 공개 자료, OKR 실패.
- 합격 과제: 모호한 목표의 결과지표와 역효과 방지.

## biz-people-hr — P2

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-people-hr/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 채용 평가·직무설계·성과·공정성·법규·이해관계 충돌.
- 조사·완성물 후보: 공식 노동 자료, 구조화 면접 연구.
- 합격 과제: 직무별 평가표·편향 방지·개인정보·법률 확인.

## biz-pricing-monetization — P1

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-pricing-monetization/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 가치기반 가격·세분·패키징·탄력성·실험·단위경제성·신뢰.
- 조사·완성물 후보: SaaS/소비자 가격 변경·가격 연구.
- 합격 과제: 무료/유료 전환 대안·매출·이탈·공정성 비교.

## biz-sales — P2

- 현행 근거: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/biz-experts-skills/biz-sales/SKILL.md) · references 2개 · 카탈로그/트리 기준, 본문 심층 감사 대기.
- 개편 가설/지식 지도: 고객 문제·qualification·이해관계 지도·상호 행동 계획·이의 제기·윤리.
- 조사·완성물 후보: SPIN/MEDDICC 공개 자료, 영업 사례.
- 합격 과제: 가상 B2B 딜 적합성·질문·다음 행동.

