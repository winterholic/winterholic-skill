# Wave 18 — 글로벌·워크플로우 초도 개정
2026-12-31 · 기준 5a50b1a9965c06aa3d3473a459d736f4e5f0ccd5
- cb0dd58: agentic-architecture, biz-experts, dev-experts, diagram-design, find-skills, handoff, html-report, life-experts, mcp-builder, new-writer.
- 4a281fc: skill-creator, skills-estimate, stock-experts, systematic-debugging, test-driven-development, ui-refine-loop, verification-before-completion, web-browse, web-design-guidelines, webapp-testing.
- 36eec4e: lite-research, senior-detail-reviewer, senior-loop-developer, senior-review, spar.
- 이번: 재현 fixture와 상태 기록.
## 개정
25개 SKILL frontmatter 유지 및 필요한 판단 reference 연결. 디스패처 활성 후보/실제 경로·긴급도·as_of, 제품형 에이전트와 MCP 권한/도구 계약, 다이어그램 의미 보존·보고서 독자/증거 구조, 스킬 출처/설치, 인계 상태, 글쓰기 의미, 스킬 제작과 정적/동적 평가, 원인 조사, 기존 코드 삭제 강제 TDD 교정, UI 의도/geometry 분리, 변경과 실행 증거 구분, 브라우징 권한/실제 readiness, 접근성/사용자 행동, 출처 중복, 리뷰 finding과 처리 상태, 토론 반증. 하네스와 workflow.js/실제 설치기·원본 외부 팩은 변경하지 않음. 기존 라이선스 및 frontmatter 보존. 글로벌 폴더의 로컬 보강은 upstream 업데이트가 아님.
## 근거
Agent Skills 공개 overview, MCP 2026-07-28 tools/specification, Playwright best practices/locators, WCAG 2.2 Understanding Reflow/Focus Visible/Focus Not Obscured의 공개 웹 발췌 확인. 기존 연구 원전/각 번들 전체 재감사·최신 원본 버전 조사 미실행. 
## 검증
[fixtures/wave18](fixtures/wave18/README.md): Python 6/6 실제 통과. 로컬 Chromium 3개 browser test, 3개 합성 상태/계약 테스트. 세 viewport 정상 및 결함 검출, 실패 후 재시도, 키보드/print media. 실제 보고서 템플릿·다이어그램 미감·출력 인쇄/PDF·전체 접근성·외부 웹/실제 MCP·설치 필터/모델/워크플로우 및 독립 A/B/C/holdout 미실행. 
## 상태
BIZ 52/52, DEV 92/92, LIFE 38/38, STOCK 22/22, 글로벌 20/20(하네스 제외), 기존 workflow 5/5. 전체 229/254 초도 개정. 신규 12/12 구현(수락 미완료). 남은 기존 25개: 서브 11, 외부 원본/adapter 14. 외부 원본은 출처/라이선스/갱신·adapter 검토 중심, 원본 수정 금지. 초도 개정은 최종 품질 인증과 다름.
