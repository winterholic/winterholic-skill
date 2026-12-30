# Wave 6 — 마케팅 12종 + GTM
2026-12-31 · 기준 c95a64c4f4e91a309eb58f7bef73243613c0872b
- biz-growth-marketing: references/channel-economics-v2.md — 채널의 한계비용·성장 병목·획득과 유지의 연결. frontmatter 유지, 기존 단정형 표현 2곳 조정; 기준 blob 5f0fa20f829342c33f0612890b0c84415248dd9d.
- biz-performance-marketing: references/marginal-budget-v2.md — 광고 경매·소재·증분 ROAS·한계 예산 판단. frontmatter 유지, 기존 단정형 표현 1곳 조정; 기준 blob 4dd107ebcec90d1ed9271be11cf3e7a6a3ac27db.
- biz-content-marketing: references/editorial-value-v2.md — 독자 의도·콘텐츠의 정보 가치·포맷과 유통. frontmatter 유지, 기존 단정형 표현 0곳 조정; 기준 blob 75cd0db9a0bd060a20e4e09e1300aabf064ccdad.
- biz-seo-marketing: references/search-diagnosis-v2.md — 검색 의도·콘텐츠/인덱싱 진단·검색 AI의 한계. frontmatter 유지, 기존 단정형 표현 0곳 조정; 기준 blob 0b6c474e090d58e9dc2d6209e5d6da53e6954e45.
- biz-brand-marketing: references/memory-and-availability-v2.md — 기억 구조·구별 자산·도달과 구매 가능성. frontmatter 유지, 기존 단정형 표현 2곳 조정; 기준 blob fa3f6c2342f45b4e046d4c12175dee296fa0920a.
- biz-product-marketing: references/positioning-proof-v2.md — 대체재·가치 제안·메시지 증거·출시 선택. frontmatter 유지, 기존 단정형 표현 0곳 조정; 기준 blob 4762b56c77da6013a47859a003bd2f6490991b78.
- biz-social-media: references/format-attention-v2.md — 채널 문법·훅·서사·콘텐츠 성과의 판별. frontmatter 유지, 기존 단정형 표현 1곳 조정; 기준 blob 1c091fd2b572e303525bb0341821129d180dddcf.
- biz-crm-lifecycle: references/stateful-messaging-v2.md — 이벤트·상태·동의·빈도와 캠페인 충돌. frontmatter 유지, 기존 단정형 표현 0곳 조정; 기준 blob a66f01e2167a1b90c72b408e2c9869ae9d112f07.
- biz-copywriter: references/persuasion-evidence-v2.md — 독자·문장·설득 전략·증거와 편집. frontmatter 유지, 기존 단정형 표현 1곳 조정; 기준 blob 6824afb63e0809affa3983b21a8e15bc02d939ce.
- biz-pr-comms: references/crisis-fact-contract-v2.md — 위기 사실·불확실성·정정과 이해관계자 커뮤니케이션. frontmatter 유지, 기존 단정형 표현 1곳 조정; 기준 blob 9ec925b0a9ddd6b66d1e8e4b79eb1125dabd53b2.
- biz-marketing-analytics: references/causal-budget-evidence-v2.md — 기여·증분성·MMM·측정 불확실성. frontmatter 유지, 기존 단정형 표현 0곳 조정; 기준 blob 587cfb2434cbe80fc777355d05b354038b039cd5.
- biz-aso: references/store-discovery-conversion-v2.md — 스토어별 발견·전환·현지화·실험. frontmatter 유지, 기존 단정형 표현 1곳 조정; 기준 blob 4346c419cd589c99d95e452ff8b4179102d887cb.
- biz-go-to-market: references/motion-and-entry-v2.md — 시장 진입 모션·구매 과정·채널 경제성·순서. frontmatter 유지, 기존 단정형 표현 1곳 조정; 기준 blob 3b42347a9d170ab3bfc2f3b7612d8f18716da70a.
## 근거
Google Ads Conversion Lift/Experiment Center, Google Meridian, Search Essentials/People-first/AI search/Search Console, Apple PPO, Google Play listing experiments, Gmail sender guidelines, YouTube retention, GOV.UK/ONS user needs/content, CDC risk communication의 공개 검색 발췌 확인. 자료별 URL과 해석·합성 구분을 새 reference에 기록. Sharp/Binet & Field/Dunford/Ogilvy/Schwartz 등의 기존 원전 앵커는 보존하고 이번 책 전문 재검증을 주장하지 않는다. 플랫폼/법적 최신 정책의 전수 감사, 실제 캠페인/시장 자료·독립 성과는 미실행.
## 합성 검사
동일 JS 함수/fixture 인메모리 실행 14/14 정상, 14/14 손상 검출. marginalCAC, incrementalProfit, marginalProfit, liftDenominator, searchCTR, crmSuppression, copyClaims, prConfirmed, asoRelative, gtmPayback, attributionDedup, brandDistinctive, socialQualified, contentEvidence. 재현 명령: node docs/refactoring-plan-v2/fixtures/wave6/check.mjs. 저장된 Node 파일 실행 자체는 미수행. 실제 광고·연락처·발송/게시·스토어/검색 계정 변경 없음.
## 상태
기존 전문 개정 35/254(이전 22+이번 13); BIZ 전문가 35/51. 신규 후보 12/12 구현 유지, 수락·설치·자동 라우팅 검증 미실행. 기존 SKILL 본문·정체성/경계/참조 목록 확인 및 frontmatter 보존; 기존 참조·스크립트 전문/회귀 전수 감사, 실제 카피/콘텐츠 렌더·독립 평가·A/B/C/holdout NOT_RUN. 다음 BIZ의 사업·경영·운영·재무·고객·세일즈·UX writing 및 라우터 잔여 범위.
