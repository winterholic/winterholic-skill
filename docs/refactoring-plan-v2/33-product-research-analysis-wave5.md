# Wave 5 — 기존 제품·리서치·분석 전문가 10종
2026-12-31 · 기준 8610606cb2feffec0f0a4fb39626f78bce70302c
- biz-product-manager: references/portfolio-decisions-v2.md, 우선순위·제품 포트폴리오·의존성과 불확실성 판단. 기존 frontmatter 보존, 국소 단정문 2개 보완; 기준 blob cede4a0c545d434c3affa074072f01262d245ae8.
- biz-product-discovery: references/evidence-to-opportunity-v2.md, 관찰·인터뷰 증거에서 기회와 반증 실험으로 전환. 기존 frontmatter 보존, 국소 단정문 1개 보완; 기준 blob f4f5ae7199bcd819d042b6460844417203bf4f46.
- biz-product-strategy: references/market-choices-v2.md, 시장 선택·대체재·차별화·방어력·전략의 반증. 기존 frontmatter 보존, 국소 단정문 0개 보완; 기준 blob 7997cffa697cde5d3db9beb36e6b3ecf47549df9.
- biz-growth-pm: references/growth-mechanics-v2.md, 성장 루프·활성화·실험과 제품 가치의 관계. 기존 frontmatter 보존, 국소 단정문 0개 보완; 기준 blob d4a376026fa40565e8f3e8e5b976d79524eeea95.
- biz-product-analytics: references/measurement-integrity-v2.md, 지표 정의·이벤트/코호트·실험 품질과 해석. 기존 frontmatter 보존, 국소 단정문 1개 보완; 기준 blob 7bbd79f9aaec215b0584098eb5b352b58f4c9b3c.
- biz-b2b-saas-pm: references/account-value-v2.md, 구매/도입/갱신·계정 경제성·기업 요구 선택. 기존 frontmatter 보존, 국소 단정문 0개 보완; 기준 blob ecaa34ff76deb9d17715a47b19c5db8c3d088113.
- biz-ai-product-pm: references/ai-task-risk-evals-v2.md, AI 과업·오류 위험·평가·제품 권한·비용 판단. 기존 frontmatter 보존, 국소 단정문 1개 보완; 기준 blob 30e4e8d035c2c06320d196aa815cb5953f2c90fe.
- biz-service-designer: references/handoff-and-recovery-v2.md, 다중 채널·서비스 청사진·책임·회복 비용. 기존 frontmatter 보존, 국소 단정문 0개 보완; 기준 blob 418be94b95f8c672b24b804f1c5b1c66f4b161a5.
- biz-ux-researcher: references/sampling-and-triangulation-v2.md, 연구 질문·방법·표본·편향·증거 충돌과 검증. 기존 frontmatter 보존, 국소 단정문 2개 보완; 기준 blob 16ef84dad5a2dbcdbe302af535314edb9ba5bdf0.
- biz-data-analyst: references/decision-data-quality-v2.md, 데이터 품질·집계·분해·인과·의사결정. 기존 frontmatter 보존, 국소 단정문 1개 보완; 기준 blob 50b41f36b3a3abaf6bc023bfdcf50c742d00ffef.
## 출처/증거
SVPG, Intercom RICE, Product Talk OST, GOV.UK Service Manual, Microsoft Research 실험 품질/SRM, Kerry Rodden HEART, Stripe NRR/GRR, OpenAI eval best practices의 공개 검색 발췌 확인. 각 링크를 해당 지식 문서에 기록. 전문 전수 열람·저작물 복제·실제 제품 성과 확인 없음. 해석과 합성 예시 분리. 기존 SKILL 본문을 읽고 연결 및 국소 단정문 보완; 기존 references/scripts 전문 감사와 기존 테스트 실행은 미수행.
## 합성 계약 검사
커밋 전 동일 JS 함수/데이터의 인메모리 실행 정상 13/13, 손상 사례 13/13 검출. riceTie, mandatorySeparate, funnelDedup, funnelOrdered, simpsonReversal, retentionNRR, retentionGRR, orderGrain, decomposition, criticalGate, observationSeparation, serviceHandoff, growthLoop. 재현: node docs/refactoring-plan-v2/fixtures/wave5/check.mjs. 저장된 Node 파일 자체 실행은 미수행. 산술/계약 검사이며 실제 PM·리서치·분석 성능이 아니다.
## 상태
기존 전문 지식 개정 누적 22/254(기존 12+이번 10); 신규 후보 12/12 구현 상태 유지. 실제 사용자/시장/실험/독립 A/B/C·holdout·설치 및 기존 참조 전수 감사 NOT_RUN. 다음 기존 BIZ 마케팅·그로스·카피·브랜드·채널 및 전략 계열. 기존 router와 신규 활성화 상태는 수정하지 않는다.
