# INDEX — Harness Engineering

진입점. 통째로 읽지 말고 grep 한다.

```bash
grep -ri "<사용자 표현>" INDEX.md references/*/_INDEX.md
```

상위 INDEX는 문제·결정 시점·증상으로 진입 문서를 고른다. 파일별 핵심 한 줄과 키워드는 카테고리 `_INDEX.md`에 있다. 단일 질문은 문서 1개, 설계 질문은 hub 1개 + 결정 트리 1~2개 + 프로파일 1개까지 읽는다.

## 1. 해결하려는 문제 → 진입 문서

| 문제 | 먼저 | 그다음 |
|---|---|---|
| 어떤 구성요소에 둘지(지시 파일·스킬·메모리·rules·hook·도구) | [harness-decision-framework](references/05-decision-trees/harness-decision-framework.md) | [skill-vs-hook-vs-claude-md](references/05-decision-trees/skill-vs-hook-vs-claude-md.md), [memory-vs-claude-md-vs-skill](references/05-decision-trees/memory-vs-claude-md-vs-skill.md), [mcp-vs-skill](references/05-decision-trees/mcp-vs-skill.md) |
| 강제 수준, hook 승격·강등 | [enforcement-placement-and-promotion](references/05-decision-trees/enforcement-placement-and-promotion.md) | [hook-noise](references/04-anti-patterns/hook-noise.md), [hooks](references/02-components/hooks.md) |
| 하네스가 무겁다, 규칙·스킬을 줄이고 싶다 | [harness-lightening-and-removal](references/05-decision-trees/harness-lightening-and-removal.md) | [harness-bloat-family](references/04-anti-patterns/harness-bloat-family.md), [harness-component-stress-test](references/05-decision-trees/harness-component-stress-test.md) |
| 모델을 바꿨다, 낡은 규칙 재평가 | [model-adaptive-harness](references/10-domains/model-adaptive-harness.md) | `08-model-profiles/` 해당 모델, [stale-assumption-family](references/04-anti-patterns/stale-assumption-family.md) |
| 스킬 발동(안 켜짐·과하게 켜짐), description | [skill-description-tuning](references/03-patterns/skill-description-tuning.md) | [description-bloat](references/04-anti-patterns/description-bloat.md), [skills](references/02-components/skills.md) |
| 컨텍스트 관리(reset·compaction·캐시·도구 출력) | [context-engineering](references/10-domains/context-engineering.md) | [context-reset-vs-compaction](references/03-patterns/context-reset-vs-compaction.md), [harness-cost-measurement](references/03-patterns/harness-cost-measurement.md) |
| 서브에이전트·멀티에이전트·병렬 | [agent-orchestration](references/10-domains/agent-orchestration.md) | [subagents](references/02-components/subagents.md), [subagent-context-inheritance](references/02-components/subagent-context-inheritance.md), [multi-agent-what-works](references/03-patterns/multi-agent-what-works.md) |
| 평가자·리뷰어를 붙일지 | [generator-evaluator-separation](references/03-patterns/generator-evaluator-separation.md) | [fake-multi-agent-verification](references/04-anti-patterns/fake-multi-agent-verification.md) |
| 긴 작업, 조기 종료, 완료 기준 | [autonomous-execution](references/10-domains/autonomous-execution.md) | [completion-verification-family](references/04-anti-patterns/completion-verification-family.md), [loop-engineering](references/03-patterns/loop-engineering.md) |
| 상태 보존, 재개, 핸드오프 | [state-engineering](references/10-domains/state-engineering.md) | [reliability-recovery](references/10-domains/reliability-recovery.md) |
| 재시도·장애·인증 만료·중복 실행 | [reliability-recovery](references/10-domains/reliability-recovery.md) | [orchestration-failure-family](references/04-anti-patterns/orchestration-failure-family.md) |
| 효과 측정, 평가 설계, A/B·ablation | [harness-evaluation](references/10-domains/harness-evaluation.md) | [evaluation-integrity-family](references/04-anti-patterns/evaluation-integrity-family.md), [prompt-evaluation-methodology](references/07-llm-theory/prompt-evaluation-methodology.md), [evals/README](evals/README.md) |
| 관측(트레이스·비용·실패 분류) | [observability](references/10-domains/observability.md) | [harness-cost-measurement](references/03-patterns/harness-cost-measurement.md) |
| 비용·지연 | [cost-performance](references/10-domains/cost-performance.md) | [tool-definition-cost-and-on-demand-loading](references/03-patterns/tool-definition-cost-and-on-demand-loading.md) |
| 도구 설계, CLI vs MCP vs API | [tool-engineering](references/10-domains/tool-engineering.md) | [function-calling-tool-design](references/07-llm-theory/function-calling-tool-design.md) |
| 저장소·환경을 에이전트 친화적으로 | [environment-engineering](references/10-domains/environment-engineering.md) | [living-docs-governance](references/03-patterns/living-docs-governance.md) |
| 권한·샌드박스·프롬프트 인젝션·공급망 | [trust-security](references/10-domains/trust-security.md) | [skills-api-hosted](references/02-components/skills-api-hosted.md) |
| 여러 런타임에 이식 | [harness-portability](references/10-domains/harness-portability.md) | [capability-matrix](references/09-runtime-profiles/capability-matrix.md), [cross-harness-portability-and-steering](references/05-decision-trees/cross-harness-portability-and-steering.md) |
| 하네스 수명주기(도입·폐기·마이그레이션) | [harness-lifecycle](references/10-domains/harness-lifecycle.md) | [instruction-file-decay](references/04-anti-patterns/instruction-file-decay.md) |
| 실패에서 하네스를 스스로 개선 | [self-evolving-harness](references/10-domains/self-evolving-harness.md) | [harness-academic-literature-2026](references/07-llm-theory/harness-academic-literature-2026.md) |
| 자료를 조사·검증하는 법 | [research-methodology](references/03-patterns/research-methodology.md) | [vendor-narrative-provenance](references/04-anti-patterns/vendor-narrative-provenance.md), [benchmark-score-credulity](references/04-anti-patterns/benchmark-score-credulity.md) |
| 기본 개념, 핵심 원리 | [harness-design-principles](references/01-fundamentals/harness-design-principles.md) | [harness-concept](references/01-fundamentals/harness-concept.md), [prompt-vs-context-vs-harness](references/01-fundamentals/prompt-vs-context-vs-harness.md) |

## 2. 증상 → 진단

| 증상 | 문서 |
|---|---|
| "셋업은 그대로인데 갑자기 나빠졌다" | [product-layer-silent-regression](references/04-anti-patterns/product-layer-silent-regression.md) |
| 에이전트가 멈추고 계속할지 묻는다, 사용자가 계속 재촉한다 | [completion-verification-family](references/04-anti-patterns/completion-verification-family.md), [autonomous-execution](references/10-domains/autonomous-execution.md) |
| 검증 없이 "완료" 보고 | [completion-verification-family](references/04-anti-patterns/completion-verification-family.md) |
| 같은 오류 재시도 폭주, 무한 루프 | [orchestration-failure-family](references/04-anti-patterns/orchestration-failure-family.md), [loop-and-a-dream](references/04-anti-patterns/loop-and-a-dream.md) |
| 병렬 에이전트가 파일·자원을 덮어쓴다 | [agent-orchestration](references/10-domains/agent-orchestration.md) |
| 내부 평가는 좋은데 실사용은 그대로 | [evaluation-integrity-family](references/04-anti-patterns/evaluation-integrity-family.md) |
| 규칙이 무시된다, 읽었는데 안 따른다 | [instruction-file-decay](references/04-anti-patterns/instruction-file-decay.md), [rule-over-enforcement](references/04-anti-patterns/rule-over-enforcement.md) |
| 다른 런타임에서 규칙·스킬이 조용히 안 먹는다 | [cross-harness-confusion-anti-patterns](references/04-anti-patterns/cross-harness-confusion-anti-patterns.md) |
| 조사 에이전트가 막힌 출처를 말없이 바꿨다 | [silent-source-substitution](references/04-anti-patterns/silent-source-substitution.md) |
| 메모리·지시 파일이 계속 늘어난다 | [memory-overuse](references/04-anti-patterns/memory-overuse.md), [harness-bloat-family](references/04-anti-patterns/harness-bloat-family.md) |

## 3. 모델·런타임

모델 행동 특성과 런타임 기능은 분리돼 있다. 모델이 Claude여도 실행 런타임의 프로파일을 함께 본다.

- 모델: [Fable 5.2](references/08-model-profiles/claude-fable-5-2.md) · [Opus/Sonnet 5.6](references/08-model-profiles/claude-opus-sonnet-5-6.md) · [Haiku 5.5](references/08-model-profiles/claude-haiku-5-5.md) · [OpenAI GPT](references/08-model-profiles/openai-gpt-models.md) · [Gemini](references/08-model-profiles/google-gemini-models.md) · [프로파일 규칙](references/08-model-profiles/_README.md)
- 런타임: [Claude Code](references/09-runtime-profiles/claude-code.md) · [Codex](references/09-runtime-profiles/codex.md) · [Antigravity](references/09-runtime-profiles/antigravity.md) · [기타(Cursor·Copilot·OpenCode·Gemini CLI)](references/09-runtime-profiles/other-runtimes.md) · [기능 매트릭스](references/09-runtime-profiles/capability-matrix.md)

## 4. 사용자 셋업 사례

- [user-harness-failure-patterns-2026](references/06-case-studies/user-harness-failure-patterns-2026.md) — 조기 종료·재촉·인증 만료·평가 괴리·병렬 충돌을 범용 패턴으로 추상화
- [ttakkari-harness-audit-2026-11](references/06-case-studies/ttakkari-harness-audit-2026-11.md) — 위임 측정과 구조로 고친 과정
- 2026-05 스킬 진화 기록(역사 자료): `06-case-studies/_INDEX.md`

## 5. 카테고리 색인

[01 기초](references/01-fundamentals/_INDEX.md) · [02 구성요소](references/02-components/_INDEX.md) · [03 패턴](references/03-patterns/_INDEX.md) · [04 안티패턴](references/04-anti-patterns/_INDEX.md) · [05 결정 트리](references/05-decision-trees/_INDEX.md) · [06 사례](references/06-case-studies/_INDEX.md) · [07 이론](references/07-llm-theory/_INDEX.md) · [08 모델](references/08-model-profiles/_INDEX.md) · [09 런타임](references/09-runtime-profiles/_INDEX.md) · [10 영역 hub](references/10-domains/_INDEX.md) · [99 1차 자료](references/99-sources/_INDEX.md)

유지보수 규칙: [references/_MAINTENANCE.md](references/_MAINTENANCE.md)
