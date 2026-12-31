# 12 — 연관 전문성 단위의 실행 배치
2026-12-31 · v3 정본의 실행 명세 보강. 기존 7개 실행 웨이브를 43개의 실제 연구·구현 배치로 분해한다. 각 경로는 하나의 주 배치에만 연결한다. 병행/후속 검증은 가능하나 수락 수는 중복 집계 금지.
## 작업 단위
| 배치 | 대상 수 | 대상(해당 그룹 내 경로) | 핵심 완료 산출 |
|---|---:|---|---|
| W0-A | 1 | stock-experts-skills: stock-deepvalue | 잔존 계산 오류 교정 및 이후 W4 학파 연구까지 수락 보류 |
| W1-A | 3 | biz-experts-skills: biz-ui-designer, biz-ux-designer, biz-design-system | 시각/조립/상호작용 지식과 동일 기능 실제 화면 비교 |
| W1-B | 4 | biz-experts-skills: biz-product-designer, biz-service-planner, biz-prd-writing, biz-creative-director | 가치/감성/정책/표현과 독립 구현 |
| W2-A | 3 | biz-experts-skills: biz-brand-designer, biz-graphic-designer, biz-illustrator | 브랜드·편집·일러스트 실제 표현 및 응용 |
| W2-B | 5 | biz-experts-skills: biz-motion-designer, biz-3d-designer, biz-3d-character-artist, biz-video-director, biz-sound-designer | 실제 시간축·렌더·음향 품질 |
| W2-C | 2 | biz-experts-skills: biz-game-designer, biz-instructional-designer | 플레이·학습 경험의 실제 수행과 전이 |
| W3-A | 4 | dev-experts-skills: dev-java, dev-python, dev-javascript, dev-typescript | 실제 언어/런타임·프로파일·타입 계약 |
| W3-B | 5 | dev-experts-skills: dev-fastapi, dev-spring, dev-spring-jpa, dev-sql, dev-postgres | 실제 프레임워크·DB·동시성/트랜잭션 |
| W3-C | 4 | dev-experts-skills: dev-system-design, dev-ddd, dev-distributed-systems, dev-sdk-design | 설계 대안·실제 복수 노드/소비자 |
| W3-D | 4 | dev-experts-skills: dev-react, dev-nextjs, dev-realtime-graphics, dev-game-engineering | 실제 클라이언트·렌더·엔진 |
| W3-E | 3 | dev-experts-skills: dev-apple-native, dev-android-native, dev-on-device-ai | 실기기·릴리스·로컬 모델 비교 |
| W4-A | 5 | stock-experts-skills: stock-quality, stock-garp, stock-growth, stock-special-situations, stock-dividend | 학파 원전·실제 공시/가치 회귀; W0 deepvalue의 후속 연구 포함 |
| W4-B | 6 | stock-experts-skills: stock-trend, stock-swing, stock-intraday, stock-pattern-theory, stock-momentum-runner, stock-execution | 시점 고정 가격/실제 비용·미체결 |
| W4-C | 10 | stock-experts-skills: stock-factor-quant, stock-statarb, stock-ml-alt-data, stock-macro, stock-sector-rotation, stock-portfolio-risk, stock-tail-risk, stock-behavioral, stock-chief-strategist, stock-scorecard | 실제 데이터·모형 한계/위험·학파 종합 |
| W4-D | 4 | life-experts-skills: life-emergency, life-legal, life-medical-navigation, life-tax | 최신 공식 근거·고위험 오류·전문 검토 |
| W5-B1 | 10 | biz-experts-skills: biz-ai-product-pm, biz-b2b-saas-pm, biz-growth-pm, biz-product-analytics, biz-product-discovery, biz-product-manager, biz-product-strategy, biz-service-designer, biz-ux-researcher, biz-data-analyst | 제품/데이터/연구의 실제 판단과 인과 |
| W5-B2 | 13 | biz-experts-skills: biz-aso, biz-brand-marketing, biz-content-marketing, biz-copywriter, biz-crm-lifecycle, biz-go-to-market, biz-growth-marketing, biz-marketing-analytics, biz-performance-marketing, biz-pr-comms, biz-product-marketing, biz-seo-marketing, biz-social-media | 캠페인·메시지·채널·경제성 |
| W5-B3 | 8 | biz-experts-skills: biz-business-development, biz-business-ops, biz-business-strategy, biz-ceo-founder, biz-community, biz-cto, biz-customer-success, biz-customer-support | 사업과 운영·실패 사례 |
| W5-B4 | 9 | biz-experts-skills: biz-finance-fpa, biz-fundraising, biz-management, biz-okr-goals, biz-people-hr, biz-pricing-monetization, biz-sales, biz-ux-writer, biz-chief-strategist | 재무·조직·가격·세일즈 및 BIZ 라우팅 |
| W5-D1 | 9 | dev-experts-skills: dev-c-cpp, dev-csharp-dotnet, dev-go, dev-rust, dev-kotlin, dev-concurrency, dev-algorithms, dev-cs-fundamentals, dev-math-stats | 메커니즘·컴파일/프로파일 |
| W5-D2 | 8 | dev-experts-skills: dev-django, dev-nestjs, dev-clean-architecture, dev-msa, dev-design-patterns, dev-rest-api-design, dev-api-integration, dev-event-driven | 프레임워크·설계·통합 |
| W5-D3 | 6 | dev-experts-skills: dev-data-engineering, dev-database-modeling, dev-mongodb, dev-redis, dev-search, dev-messaging-queue | 실제 데이터 시스템·실패/백필 |
| W5-D4 | 8 | dev-experts-skills: dev-css-tailwind, dev-vue, dev-mobile-flutter, dev-mobile-react-native, dev-electron-desktop, dev-browser-extension, dev-data-viz, dev-geo-maps | 실제 UI/클라이언트·시각화 |
| W5-D5 | 8 | dev-experts-skills: dev-testing, dev-tdd, dev-performance, dev-load-testing, dev-code-review, dev-refactoring, dev-legacy-code, dev-error-logging | 실제 품질/회귀·비용 |
| W5-D6 | 9 | dev-experts-skills: dev-docker, dev-linux-ops, dev-cicd, dev-nginx, dev-kubernetes, dev-cloud-aws, dev-iac, dev-virtualization, dev-storage-nas | 실제 격리 인프라·운영 |
| W5-D7 | 6 | dev-experts-skills: dev-monitoring, dev-networking, dev-backup-dr, dev-dns-domain-email, dev-incident-response, dev-cron-scheduling | 관측·복구·스케줄 |
| W5-D8 | 5 | dev-experts-skills: dev-data-analysis, dev-ml-basics, dev-computer-vision, dev-media-ffmpeg, dev-llm-engineering | 실제 데이터/모델·영상 |
| W5-D9 | 6 | dev-experts-skills: dev-git-advanced, dev-regex, dev-tech-writing, dev-opensource-license, dev-hardware, dev-windows-powershell | 도구·공식 계약·실제 실행 |
| W5-D10 | 7 | dev-experts-skills: dev-payments, dev-notification, dev-web-security, dev-auth, dev-cryptography, dev-privacy-compliance, dev-dependency-security | 방어·정합성·허가된 자체 시험 |
| W5-D11 | 6 | dev-experts-skills: dev-web-scraping, dev-bot-building, dev-seo-analytics, dev-realtime, dev-iot-raspberry, dev-chief-architect | 전문 통합·라우팅 |
| W5-L1 | 10 | life-experts-skills: life-banking-credit, life-car-accident, life-digital-security, life-fraud-response, life-insurance, life-moving, life-personal-finance, life-real-estate, life-small-business, life-welfare-subsidy | 공식 최신 금융/권리/절차; W0 고위험 확인 우선 |
| W5-L2 | 5 | life-experts-skills: life-fitness, life-mental-care, life-nutrition, life-sleep, life-science | 건강·과학 근거와 안전 |
| W5-L3 | 10 | life-experts-skills: life-career, life-learning, life-negotiation, life-productivity, life-speaking, life-writing, life-english, life-english-usage, life-japanese-usage, life-korean-usage | 학습/언어/커리어 및 전이 |
| W5-L4 | 9 | life-experts-skills: life-ceremony, life-cleaning-laundry, life-cooking, life-interior-repair, life-resell-secondhand, life-smart-buying, life-telecom-saving, life-travel, life-concierge | 생활 의사결정·안전 및 라우팅 |
| W6-G1 | 6 | skills: agentic-architecture, handoff, skill-creator, skills-estimate, find-skills, mcp-builder | 하네스 사용성과 실제 작업 효율 |
| W6-G2 | 7 | skills: diagram-design, html-report, new-writer, ui-refine-loop, web-design-guidelines, webapp-testing, web-browse | 실제 산출물·브라우저 |
| W6-G3 | 7 | skills: systematic-debugging, test-driven-development, verification-before-completion, biz-experts, dev-experts, life-experts, stock-experts | 절차 효과/발동·후보 격리 |
| W6-W | 6 | workflows-skills: lite-research, senior-detail-reviewer, senior-loop-developer, senior-review, spar, product-release-audit | 실제 workflow·RC·독립 리뷰 |
| W6-S | 2 | sub-skills: caveman, code-walkthrough | 의미/설명 보존과 효율 |
| W6-P1 | 4 | imported-sub-skills: brainstorming, pr-review, self-review, session-distill | 원본 provenance·독립 review/압축 |
| W6-P2 | 3 | imported-sub-skills: gemini-agents-api, gemini-api, gemini-interactions-api | 플랫폼 API 권리·버전/호환 |
| W6-P3 | 7 | imported-sub-skills: next-cache-components, next-cache-components/upstream, nextjs, nextjs/upstream, turbopack, shadcn, supabase-postgres-best-practices | 공식 기술 원본/adapter |
| W6-P4 | 9 | sub-skills: animate, canvas-design, docx, frontend-design, next-best-practices, pdf, pptx, vercel-react-best-practices, xlsx | 온디맨드 원본 권리·적법한 대체/호환 |
## 의존성·실행 방식
W0는 전역 초기 감사와 치명적 오류 triage이며 단일 경로 배치는 확인된 Deep Value 오류 처리용이다. W0-A의 오류를 고쳤다고 deepvalue 전체 수락 금지; W4-A에서 반드시 해당 학파 연구와 전체 게이트를 완료하고 같은 원장 행에 후속 증거 추가. 다른 고위험 오류도 발견 즉시 해결. W1-A/B는 정보/감각과 사용자 가치의 수직 완결을 먼저 시도하고, 상충 규칙을 정리하고 실제 산출물을 독립 비교한 뒤 W2 이후에 재사용한다. W3는 런타임·DB·API/SDK·UI·기기의 서로 다른 환경에서 독립 실행할 수 있다. W4는 STOCK 공통 as_of/계산 계약부터 먼저 고정하고 학파 지식을 확장. LIFE 고위험은 W5-L1/L2도 필요 시 선행한다.
W5는 단일 152개 묶음이 아닌 BIZ 4, DEV 11, LIFE 4 배치로 구분. 동일한 주제의 공용 연구/실행 fixture를 공유해도 각 스킬의 전문 지식과 증거를 별도 연결한다. W6의 라우터/설치 통합은 대상 전문 스킬의 실제 수락 상태를 읽어야 한다. 보존 경로별 검토는 13 문서를 사용. W7은 별도 경로 분모가 아니라 전역 독립 감사 및 통합 수락이다.
배치의 목적은 사용자 승인 단위를 줄이고 연구 맥락을 유지하는 것. 배치 안에서도 여러 스킬에 짧은 reference만 동시에 생성하는 방식은 금지. 하나의 전문 판단 문제를 원리→원전→실물→반례→통합→검증까지 닫은 뒤 인접 분야에 확장. 병렬화는 경로/공용 정본의 책임을 분리하고 안전한 작업만 수행. 실제 리서치/환경/모델 평가 접근이 막힌 경우 해당 게이트 미수락, 이유와 다음 행동을 남기고 독립 배치를 진행. W1~W7 전체 완료를 약속하거나 임의 수치·일정을 부여하지 않는다.
## 시작·종료 영수증
시작: 배치 ID, 정확한 대상, 현재 HEAD, 읽을 v3 문서와 v2 개별 workpack, 이번 작업의 실제 결정 문제와 baseline, 권리·환경, 예상 검증 범위. 종료: 변경/보존 경로, 실제 읽은 원전·실물·실행 결과 및 미실행, 스킬별 게이트 증거와 다음 상태, 독립 검토, 공용 문서/설치 영향, 다음 배치. 사용자에게 매번 재승인 요구하지 않되 작업 권한/비용/비가역 변경의 경계는 준수한다.
