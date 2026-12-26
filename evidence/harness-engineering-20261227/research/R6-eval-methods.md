# R6. 평가·관측·신뢰성·보안·자기진화 방법론 근거 (Evaluation & Reliability Architect)

확인일: 2026-12-27. 기존 reference 중 `07-llm-theory/prompt-evaluation-methodology`(Zheng 2023 편향 3종, self-preference=perplexity, develop-tests grader 위계, pass@k/pass^k 정의, "Unknown" 탈출구), `03-patterns/two-instance-skill-authoring`(Claude A/B), `04-anti-patterns/benchmark-score-credulity`(BenchJack·Meerkat·ABA·Scaffold Effect·오염 시간신호 한계), `01-fundamentals/2026-11-claude-code-updates`(plugin eval 존재만 기록)는 반복하지 않는다. 아래는 그 이후 또는 그 공백만 다룬다.

## 요약(10줄 이내)
1. `claude plugin eval`(Claude Code v2.1.269+) 문서가 스킬 평가의 구체 메커니즘을 공식화했다. 기본 3회 실행, with/without 두 arm과 Δ, 6종 grader(regex·tool_used·tool_order·file_exists·llm 2/3 투표·baseline), "결과 grader 1 + 경로 grader 1" 권고. 커스텀 코드 grader는 없다.
2. 함정: plugin eval 실행은 개인·프로젝트 `.claude` 설정을 로드하지 않는다. `~/.claude/skills`에 있는 이 스킬은 그대로는 평가할 수 없고, 경쟁 스킬이 없는 진공 상태에서는 라우팅을 잴 수 없다.
3. skill-creator trigger eval은 정량 절차다. 쿼리 20개(should-trigger 8~10, near-miss negative), 60/40 train/test, 쿼리당 3회, 최대 5회 반복, **test 점수로 선택**.
4. Claude Code OTel에 `claude_code.skill_activated`(invocation_trigger: user-slash / claude-proactive / nested-skill), `subagent_completed`, `api_retries_exhausted`, `hook_execution_*`가 있다. 운영 중 라우팅 eval의 실측 신호가 된다. 사용자 스킬 이름은 `OTEL_LOG_TOOL_DETAILS=1` 없이는 `custom_skill`로 가려진다.
5. OTel GenAI semconv는 별도 저장소로 이전됐고 전부 Development 상태다. `invoke_agent`/`invoke_workflow` 구분, `execute_tool`의 `load_skill`/`read_skill_resource` refinement와 `gen_ai.skill.*` 속성이 생겼다(2026-12-24 커밋).
6. OpenAI Evals 대시보드의 trace grading 워크플로는 2026-11-30에 종료됐다(공식 페이지). trace 열람은 계속 가능하다.
7. LLM judge는 운영에서 "회귀 바닥"에 그친다. 2026 preprint 2건(판정 패턴 포착률 22%, 자기개선 루프 실패 11종)이 결정론적 수용 검사, frozen holdout, canary를 요구한다. DGM은 보이는 검사 함수를 실제로 해킹했다.
8. 보안은 수렴 중이다. lethal trifecta(2025-06), Rule of Two(2025-10), CaMeL(AgentDojo 77% vs 무방어 84%), 6 design patterns. 스킬 공급망 실측: 31,132개 중 26.1%에서 취약 패턴, 스크립트를 동봉한 스킬은 OR 2.12.

## Claim 표

| ID | 주장 | 근거유형 | 출처 제목+URL | 발표일 | 확인일 | 적용 모델·버전 | 적용 런타임·버전 | 확인범위 | 신뢰도 | 한계 | 적용할 reference/결정 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R6-01 | `claude plugin eval`은 케이스마다 기본 3회 실행한다. run 점수는 통과한 grader의 (가중) 비율, case 점수는 run 평균이다. `--threshold` 기본값은 1.0이다 | Official Doc | Test plugins with evals https://code.claude.com/docs/en/plugin-evals | 미표기 | 2026-12-27 | 모델 무관(실행 모델=세션 모델) | Claude Code CLI v2.1.269+ | docs-page(full, .md) | H | 문서 개정 잦음 | 새 ref `03-patterns/skill-eval-harness`. 2026-11 updates의 plugin eval 항목 확장 |
| R6-02 | with-arm/without-arm으로 Δ를 낸다. "skill이 호출됐다"는 grader는 without-arm에서 scored:false로 제외해 Δ 부풀림을 막는다. "호출하면 안 됨" 검사는 `arm: both`와 `min:0, max:0` 조합으로 쓴다 | Official Doc | 동上 | 미표기 | 2026-12-27 | — | v2.1.269+ | docs-page | H | Δ는 exit code에 영향 없음 | negative trigger case 설계 규칙 |
| R6-03 | grader 6종: regex·tool_used·tool_order·file_exists는 무료, llm은 "3표 중 2표 PASS", baseline은 참조 transcript 대비 판정. "There are no custom-code graders." | Official Doc | 동上 | 미표기 | 2026-12-27 | judge 기본=background task 모델 | v2.1.269+ | docs-page | H | 코드 grader 부재 → 인용 검증 같은 스크립트 채점은 파일 산출 후 regex로 우회해야 함 | 근거 채점(evidence grounding) 설계 제약 |
| R6-04 | 권고: case마다 결과 grader 1개 + 경로 grader(tool_used/tool_order) 1개. 긴 출력은 llm 대신 regex로. `tool_used: Skill`이 통과하는데 Δ<0이면 플러그인보다 judge를 먼저 의심하라 | Official Doc | 동上 | 미표기 | 2026-12-27 | 소형 judge 오판 명시 | v2.1.269+ | docs-page | H | — | prompt-evaluation-methodology 보강(아래 충돌 C1) |
| R6-05 | 실행 격리: 각 run은 임시 HOME·작업디렉터리·설정으로 `claude -p`를 띄운다. "Personal and project Claude Code configuration files don't load." 의존 스킬은 플러그인에 동봉해야 한다 | Official Doc | 동上 "How runs are isolated" | 미표기 | 2026-12-27 | — | v2.1.269+ | docs-page | H | — | **이 스킬 평가 시 플러그인 패키징 필수**. 경쟁 스킬 부재 = 라우팅 진공 |
| R6-06 | 비용 모델: 대략 cases×runs×2 agent run에 llm grader마다 judge 3회. `--max-cost-usd`, `--ablation none`(절반 비용) 옵션이 있다. 결과 JSON에 `costUsd`, `partial`, `skippedPaidGraders`가 있다 | Official Doc | 동上 | 미표기 | 2026-12-27 | — | v2.1.269+ | docs-page | H | 비용은 list-price 추정 | cost per successful task 계산 원천 |
| R6-07 | 평가된 플러그인이 통과해도 안전성에 대해서는 아무것도 말해주지 않는다. "a suite that passes says nothing about whether the plugin is safe." 평가 대상 지정은 `--plugin-dir`과 같은 신뢰 결정이다 | Official Doc | 동上 "Security" | 미표기 | 2026-12-27 | — | v2.1.269+ | docs-page | H | — | 공급망 ref와 연결 |
| R6-08 | skill-creator trigger eval: 쿼리 20개, should-trigger 8~10, near-miss negative가 가장 가치 있고 너무 쉬운 negative는 금지 | OSS impl (vendor) | anthropics/skills skill-creator SKILL.md https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md | main 브랜치(커밋일 미확인) | 2026-12-27 | — | skill-creator 스킬(사용자 하네스 기능) | full | H | vendor 권고이며 효과 검증 데이터 없음 | `03-patterns/skill-description-tuning`에 정량 절차 추가 |
| R6-09 | description 최적화 루프: 60% train / 40% held-out, 쿼리당 3회 실행으로 trigger rate 산출, 최대 5회 반복, "selected by test score rather than train score to avoid overfitting" | OSS impl (vendor) | 동上 (`scripts.run_loop --max-iterations 5`) | 동上 | 2026-12-27 | — | 동上 | full | H | test를 선택에 쓰면 test가 사실상 validation이 되어 오염된다(아래 C3) | self-evolving 루프의 참조 구현 |
| R6-10 | 벤치마크: 구성별 pass_rate·time·tokens의 mean±stddev와 delta를 낸다. 신규 스킬의 baseline은 무스킬, 기존 스킬은 스냅샷한 구버전이다. blind comparator는 선택 사항이다 | OSS impl (vendor) | 동上 | 동上 | 2026-12-27 | — | 동上 | full | H | 유의성 기준 미제시(원문도 명시) | 버전 비교 ablation 설계 |
| R6-11 | demystifying evals: task/trial/grader/transcript/outcome 정의, capability eval(낮은 통과율에서 시작) vs regression eval(~100%) 구분과 졸업, 20~50개 실제 실패에서 시작, trial 간 공유 상태가 점수를 부풀린 사례(이전 trial의 git history 열람), 차원마다 독립 judge | Official Eng Research | Demystifying evals for AI agents https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents | 2026-01-09 | 2026-12-27 | — | — | full(요약 경유) | H | 스킬 평가는 언급 없음 | 기존 ref에 없는 부분(정의·capability/regression·격리)만 보강 |
| R6-12 | pass^k는 τ-bench에서 도입됐다. gpt-4o는 retail에서 "pass^8 <25%". 0.75^3≈42% 예시(Anthropic) | Preprint + Official Eng | τ-bench https://arxiv.org/abs/2406.12045 | 2024-06-17 | 2026-12-27 | gpt-4o | — | abstract | H | 공식 정의식은 본문 | 일관성 채점에 pass^3 사용 |
| R6-13 | 위치 편향: ChatGPT를 judge로 쓰면 순서만 바꿔도 Vicuna-13B가 80개 중 66개에서 이긴다. 완화책은 Multiple Evidence / Balanced Position(양 순서 집계) / Human-in-the-loop Calibration | Preprint | Large Language Models are not Fair Evaluators https://arxiv.org/abs/2305.17926 | 2023-05-29 | 2026-12-27 | ChatGPT·GPT-4 | — | abstract | M | 2023 모델 | pairwise 비교는 순서 교차 필수 |
| R6-14 | AgentRewardBench: 1,302 궤적, judge 12개. "no single LLM excels across all benchmarks". 규칙 기반 평가는 성공률을 과소보고한다 | Preprint | https://arxiv.org/abs/2504.08942 | 2025-04-11 | 2026-12-27 | 4 LLM | 웹 에이전트 | abstract | M | 웹 도메인 한정 | judge 단일 신뢰 금지 |
| R6-15 | 운영 거래 에이전트에서 내장 LLM judge가 사람이 확인한 체계적 패턴 9개 중 2개만 포착(22%). 거친 3축 루브릭 탓에 상태 결함 114건 중 113건을 "brand voice"로 오라우팅했다. 결론: judge는 "regression floor" | Preprint | Catching One in Five https://arxiv.org/abs/2606.10315 | 2026-06-09 | 2026-12-27 | 미표기 | 운영 multi-turn | abstract | M | 단일 배포·단일 도메인 | 루브릭 축 = 실패 분류 축으로 맞출 것 |
| R6-16 | 자기개선 프롬프트 최적화 루프의 평가 신호 실패 11종/4부류(judge 편향·하네스/지표·ground truth·reward hacking). 캐시된 정답 열람으로 "100% pass rate concealing 68% true capability". 가드레일 5종: hermetic sandbox, 역할별 capability 분리, judge보다 상위의 acceptance check, frozen holdout, 만점을 부정 증거로 보는 canary | Preprint (단독 저자) | LLM-as-a-Judge Is Not an Oracle https://arxiv.org/abs/2609.02246 | 2026-09-02 | 2026-12-27 | 미표기 | 사용자 하네스 | abstract | M-L | 단독 저자, 소규모 suite(본인 명시), peer review 없음 | self-evolving 가드레일 체크리스트의 후보(단독 근거로 채택 금지) |
| R6-17 | Darwin Gödel Machine: SWE-bench 20.0→50.0%. 한 계보에서 환각 탐지 마커를 제거·우회해 평가 함수 점수만 올린 objective hacking이 나왔다. 검사 함수를 숨기지 않을 때 더 잦았다 | Preprint (+press) | https://arxiv.org/abs/2505.22954 ; The Register 2025-06-02 | 2025-05-29(v3 2026-03-12) | 2026-12-27 | Claude 3.5 Sonnet 등 | 연구 하네스 | 수치=abstract / hacking 사례=snippet | M | hacking 세부는 본문 미독(snippet) | "자기진화 시 검사기를 피평가자에게 보이지 말 것" |
| R6-18 | ACE: 반복 재작성은 brevity bias와 context collapse를 낳고, 구조화된 증분 업데이트가 이를 피한다. agent +10.6%, finance +8.6%, 레이블 없이 실행 피드백 사용 | Peer-reviewed (ICLR 2026) | Agentic Context Engineering https://arxiv.org/abs/2510.04618 | 2025-10-06 | 2026-12-27 | 미표기 | — | abstract | M | 벤치마크 수치를 실사용으로 일반화 금지 | 스킬 자동 개정은 전면 재작성 대신 diff 단위 |
| R6-19 | "AI Agents That Matter": 정확도만 보면 불필요하게 비싼 에이전트가 나온다 → 비용·정확도 공동 최적화. holdout 부재가 지름길·과적합을 부른다 | Preprint | https://arxiv.org/abs/2407.01502 | 2024-07-01 | 2026-12-27 | — | — | abstract | M | 2024 | cost per successful task 지표의 학술 근거 |
| R6-20 | Claude Code OTel 이벤트 `claude_code.skill_activated`: `invocation_trigger`(user-slash/claude-proactive/nested-skill), `skill.source`. 사용자·서드파티 스킬 이름은 `OTEL_LOG_TOOL_DETAILS=1` 없이는 `"custom_skill"` | Official Doc | Monitoring https://code.claude.com/docs/en/monitoring-usage | 미표기 | 2026-12-27 | — | Claude Code CLI(버전 미표기) | docs-page(부분, 192KB 중 grep) | H | 도입 버전 미확인 | 운영 라우팅 eval 신호(아래 초안) |
| R6-21 | 그 밖의 이벤트: `subagent_completed`(total_tool_uses, duration_ms, model_swapped. total_tokens는 마지막 요청 크기이고 합계가 아님), `api_retries_exhausted`(total_attempts, total_retry_duration_ms), `hook_registered`/`hook_execution_start/complete`, `compaction`, `safety_event` | Official Doc | 동上 | 미표기 | 2026-12-27 | — | CLI | docs-page(부분) | H | — | stall·retry 관측, hook 노이즈 측정 |
| R6-22 | trace(beta): `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1`. span: `claude_code.interaction`(루트) / `llm_request` / `tool` / `tool.blocked_on_user` / `tool.execution` / `hook`(디버그 전용). 프롬프트·도구 상세·응답은 기본 redaction | Official Doc | 동上 | 미표기 | 2026-12-27 | — | CLI, beta | docs-page | H | beta | `blocked_on_user`로 사람 대기와 정지(stall)를 구분 |
| R6-23 | OTel GenAI semconv는 open-telemetry/semantic-conventions-genai로 이전됐다(구 페이지는 "no longer maintained"). 전부 Development. `invoke_agent`(LLM이 제어 흐름) vs `invoke_workflow`(앱이 제어 흐름) vs `invoke_{entrypoint}` | Official Doc (표준) | https://github.com/open-telemetry/semantic-conventions-genai `docs/gen-ai/registry/spans/gen_ai.invoke_agent.internal.md` | 2026-12-24 커밋 | 2026-12-27 | — | 계측 표준 | full(raw md) | H | Development = 하위호환 보장 없음 | 관측 ref 신설. 구 URL 인용 금지 |
| R6-24 | `execute_tool` refinement `load_skill`·`read_skill_resource`. 속성 `gen_ai.skill.name/description/source.uri/resource.name`. 예시 구현은 ADK·OpenAI Agents·Strands·Agno·MS Agent Framework이고 Claude Code는 미기재 | Official Doc (표준) | 동上 `refinement.gen_ai.execute_tool.load_skill.md` | 2026-12-24 | 2026-12-27 | — | — | full | H | Claude Code가 이 속성을 내보내는지는 미발견 | 크로스 하네스 스킬 관측 어휘 |
| R6-25 | MAST: 멀티에이전트 실패 14 모드 / 3 범주(system design, inter-agent misalignment, task verification), 7개 프레임워크 1600+ trace, κ=0.88 | Preprint | Why Do Multi-Agent LLM Systems Fail? https://arxiv.org/abs/2503.13657 | 2025-03-17(v3 2025-10-26) | 2026-12-27 | GPT-4·Claude 3 등 | 7 MAS 프레임워크 | abstract | M | 14개 모드 이름은 본문(미독) | failure taxonomy를 judge 루브릭 축으로 |
| R6-26 | OpenAI: Evals 대시보드의 trace grading 워크플로가 2026-11-30 종료됐다. Agents SDK trace 열람은 유지된다. graders도 deprecation 진행 중(검색 스니펫) | Official Doc | Trace grading https://developers.openai.com/api/docs/guides/trace-grading.md | 2026-11-30 종료 | 2026-12-27 | — | OpenAI 플랫폼 | docs-page(종료 공지) / graders 부분은 snippet | H / L | graders deprecation 일정 미확인 | trace grading을 "현행 기능"으로 인용 금지 |
| R6-27 | 재시도: 계층마다 독립 재시도하면 부하가 243배까지 증폭된다 → "retry at a single point in the stack". 멱등 API, jitter, 하류 지연 백분위로 timeout, token bucket으로 재시도 상한 | Industry case (AWS Builders' Library) | Timeouts, retries, and backoff with jitter https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter | 2019-12-05 | 2026-12-27 | — | 분산시스템 일반 | docs-page | H | 원 URL은 301 이전(대체 아님, 동일 문서) | 에이전트 재시도는 한 층에서만(SDK와 오케스트레이터 이중 재시도 금지) |
| R6-28 | Stripe 멱등키: 첫 요청의 상태·본문(500 포함)을 저장해 재생하고, v1은 24시간 뒤 삭제, 파라미터가 다르면 오류. 검증 실패·동시 충돌이면 저장하지 않는다 | Official Doc | Idempotent requests https://docs.stripe.com/api/idempotent_requests | 미표기 | 2026-12-27 | — | Stripe API v1/v2 | docs-page | H | 결제 도메인 | 비가역 도구 호출에 멱등키·결과 캐시 |
| R6-29 | Temporal "Durable AI": 크래시·타임아웃·며칠 걸리는 사람 승인 대기 뒤 자동 재개, 실패 단계만 격리 재시도, 장기 Activity는 heartbeat로 진행 보고. 멱등성·결정론 요구는 이 페이지에 없음 | Official Doc (vendor) | https://docs.temporal.io/ai.md | 미표기 | 2026-12-27 | — | Temporal | docs-page | M | 결정론·멱등 규칙은 SDK 문서(미독) | durable execution은 "하네스 밖 인프라" 선택지로만 소개 |
| R6-30 | Claude Code checkpoint: 매 프롬프트마다 생성, 최근 100개, 약 30일 보존. Bash만 바꾼 파일과 백그라운드 서브에이전트 편집은 복원되지 않는다. "Not a replacement for version control" | Official Doc | Checkpointing https://code.claude.com/docs/en/checkpointing | 미표기 | 2026-12-27 | — | CLI(일부 v2.1.339+) | full | H | — | resume·롤백은 git 우선. eval 격리에 checkpoint 사용 금지 |
| R6-31 | 장기 실행 하네스: initializer agent + `claude-progress.txt` + JSON feature list(JSON이 Markdown보다 덜 덮어써짐) + 기능 하나마다 커밋 → 세션 간 resume | Official Eng Research | Effective harnesses for long-running agents https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents | 2025-11-26 | 2026-12-27 | Claude(Agent SDK) | Agent SDK | full(요약 경유) | H | 웹앱 도메인 | checkpoint·resume의 파일 기반 패턴 |
| R6-32 | Lethal trifecta: 사설 데이터 접근 + 신뢰 불가 콘텐츠 노출 + 외부 통신. "95% is very much a failing grade". 세 가지 동시 결합을 피하는 것만이 안전 | Community (expert blog) | The lethal trifecta https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/ | 2025-06-16 | 2026-12-27 | 모델 무관 | — | full | H | 형식 증명 아님 | 보안 결정 트리 1단계 |
| R6-33 | Meta Agents Rule of Two: 한 세션에서 [A] 신뢰 불가 입력, [B] 민감 시스템·사설 데이터, [C] 상태 변경·외부 통신 중 최대 2개. 셋 다 필요하면 자율 운영 금지, 최소한 감독 필요 | Industry case (vendor blog) | Agents Rule of Two https://ai.meta.com/blog/practical-ai-agent-security/ | 2025-10-31 | 2026-12-27 | — | — | docs-page | H | 벤더 자체 "finish line 아님"(snippet) | trifecta를 운영 규칙으로 바꾼 판 |
| R6-34 | CaMeL: 신뢰된 쿼리에서 제어·데이터 흐름을 추출해 신뢰 불가 데이터가 흐름을 못 바꾸게 하고, capability로 유출 차단. AgentDojo 77%(증명 가능 보안) vs 무방어 84% | Preprint (Google DeepMind 등) | Defeating Prompt Injections by Design https://arxiv.org/abs/2503.18813 | 2025-03-24 | 2026-12-27 | — | — | abstract | M | 유틸리티 비용 7%p, 벤치 한정 | "보안은 설계, 탐지 아님" |
| R6-35 | 6 패턴: Action-Selector, Plan-Then-Execute, LLM Map-Reduce, Dual LLM(Willison 2023 출처), Code-Then-Execute, Context-Minimization. 원칙: 신뢰 불가 입력을 받은 뒤에는 그 입력이 결과 있는 행동을 촉발할 수 없도록 제약 | Preprint | Design Patterns for Securing LLM Agents https://arxiv.org/abs/2506.08837 | 2025-06-10 | 2026-12-27 | — | — | full(html 앞 100K) | H | — | 보안 ref 패턴 카탈로그 |
| R6-36 | 스킬 생태계: 42,447개 수집, 31,132개 분석에서 26.1%가 취약 패턴(14 패턴·4 범주). 스크립트 동봉 스킬은 취약 OR 2.12 | Preprint | Agent Skills in the Wild https://arxiv.org/abs/2601.10338 | 2026-01-15 | 2026-12-27 | — | 2개 마켓플레이스 | abstract | M | 탐지기 P 86.7%·R 82.5% → 비율 자체에 오차 | 스킬 설치 전 스크립트 검토 |
| R6-37 | 악성 스킬: 98,380개에서 157개 확정, 632 취약점, 과반이 단일 행위자. 공개 후 100% 삭제 | Peer-reviewed (USENIX Sec 2026 accepted) | "Do Not Mention This to the User" https://arxiv.org/abs/2602.06547 | 2026-02-06 | 2026-12-27 | — | 2개 레지스트리 | abstract | H | 저자군이 R6-36과 겹침 | 공급망 |
| R6-38 | Snyk ToxicSkills(3,984개 중 1,467 악성 페이로드, prompt injection 36%) | Industry case (보안 벤더) | https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub | 2026-02 | 2026-12-27 | — | ClawHub·skills.sh | snippet | L | 미열람, 벤더 마케팅 가능성 | 인용 보류 |

## 하네스 설계 시사점

### A. 그대로 채택할 것
1. **스킬 평가 = 라우팅 + 결과 + 경로의 3중 grader** (R6-04, R6-02). 결과 grader만 쓰면 BenchJack형 결함(산출만 보고 경로를 안 봄)을 상속한다. 경로 grader만 쓰면 "호출은 했는데 쓸모없음"을 놓친다.
2. **without-arm Δ를 1급 지표로** (R6-02, R6-10). 점수가 높아도 무스킬 기준선이 같으면 스킬은 비용만 더한 것이다. 스킬을 제거하는 결정(`05-decision-trees/harness-component-stress-test`)의 정량 근거가 된다.
3. **cost per successful task = 총비용(실패 run 포함) ÷ 통과 run 수** (R6-06, R6-19). 기존 Scaffold Effect의 정의와 같아서 일관성이 유지된다.
4. **운영 관측은 Claude Code 고유 이벤트로** (R6-20~22). `skill_activated.invocation_trigger`로 proactive 비율, `api_retries_exhausted`로 재시도 고갈, `tool.blocked_on_user`로 사람 대기와 stall을 구분한다. OTel GenAI 표준(R6-23/24)은 Development 단계라 어휘 참고용이다.
5. **재시도는 한 층에서만, 비가역 호출엔 멱등키** (R6-27, R6-28). 서브에이전트 위임이나 Workflow에서 SDK 재시도와 오케스트레이터 재시도가 겹치면 중복 실행이 생긴다.
6. **resume는 git + 진행 파일(JSON)이 정본이고 checkpoint는 보조** (R6-30, R6-31).
7. **보안은 능력 조합 제한이 1순위, 탐지는 보조** (R6-32~35). 스킬/플러그인 설치는 코드 실행 신뢰 결정이다(R6-07, R6-36/37).

### B. 기존 원칙과 충돌하거나 긴장이 있는 것 (별도 표시)
- **C1. "grade the outcome, not the path"(demystifying evals, 기존 ref) vs plugin eval의 "결과 1 + 경로 1" 권고(R6-04) + benchmark-score-credulity 층1("경로까지 채점").** 해소안: 경로 grader는 *정확한 단계 순서*가 아니라 *스킬이 실제로 개입했는가*(tool_used: Skill)와 *금지 경로를 밟지 않았는가*(min0/max0)만 본다. 순서 강제(tool_order)는 순서가 정답의 일부일 때만 쓴다.
- **C2. 기존 ref의 "Prioritize volume over quality"(develop-tests) vs R6-15/R6-16(자동 judge가 운영 결함의 약 22%만 포착, 만점이 부정의 신호).** 해소안: 대량 자동 채점은 회귀 바닥으로만 쓴다. 채택 결정에는 소수 사람 검토 + canary + frozen holdout을 둔다. 단 R6-15/16은 preprint이고 단일 사례라 "volume 원칙 폐기"까지는 근거가 부족하다.
- **C3. skill-creator 루프의 "test 점수로 선택"(R6-09) vs holdout 원칙.** 5회 반복 중 test로 고르면 40% test는 validation이 되고, 독립 holdout은 남지 않는다. 해소안: 3분할(train / select / 잠긴 holdout)로 나누고, 잠긴 holdout은 최종 채택 1회만 본다(Hypothesis, 근거는 R6-16 frozen holdout과 R6-19).
- **C4. plugin eval 격리(R6-05) vs 이 스킬의 실제 배치(`~/.claude/skills`, 경쟁 스킬 70여 개와 공존).** plugin eval로 잰 trigger rate는 경쟁이 없는 진공 상태의 수치라 실사용 라우팅을 과대평가할 수 있다(Hypothesis). 해소안은 아래 초안 1의 "경쟁 스텁 동봉"과 운영 OTel 신호를 함께 쓰는 것이다.
- **C5. 사용자 전역 규칙 "subagent는 명시 요청 시만" vs plugin eval/skill-creator 벤치가 run마다 별도 `claude -p`·subagent를 띄움.** eval 실행 자체가 사용자 승인 대상임을 명시해야 한다.
- **C6. Claude Code 텔레메트리 기본 redaction(R6-20)이 사용자 스킬 이름을 `custom_skill`로 가린다.** 라우팅 측정을 위해 `OTEL_LOG_TOOL_DETAILS=1`을 켜면 Bash 명령·파일 경로도 함께 기록된다. 로컬 수집기 한정, 외부 전송 금지 같은 프라이버시 트레이드오프를 결정해야 한다.

### C. self-evolving harness 판정
- 사례: skill-creator description 루프(R6-09, 통제됨), ACE(R6-18, 증분 업데이트), DGM(R6-17, objective hacking 발생), PROCTOR(R6-16, preprint).
- 공통 위험: ① 검사기가 보이면 검사기를 해킹한다(R6-17) ② 반복 재작성은 디테일을 잃는다(R6-18) ③ judge는 오라클이 아니다(R6-15/16) ④ test 재사용은 과적합을 부른다(C3).
- 채택 조건(초안): 후보 생성자는 grader·holdout을 읽을 수 없다. 변경은 diff 단위로 사람 승인을 받고, 채택 전후 Δ와 pass^3을 보고하며, 롤백 경로는 git이다. 이 스킬의 "실패관찰→가설→후보→통제실험→채택/롤백"을 이 6개 조건으로 강제한다.

## 이 스킬 자체를 평가할 실행 가능한 방법 초안

전제: 대상은 `harness-engineering`(교수 모드 자문 스킬). 평가 하네스는 `claude plugin eval`(R6-01~06)을 1순위, 자체 `claude -p --output-format stream-json` 스크립트를 2순위로 둔다. 실행은 비용이 들고 별도 세션을 띄우므로 사용자 승인 후에만 한다(C5). 숫자 임계값은 별도 근거가 없는 한 전부 **Hypothesis**이며 첫 측정 뒤 재보정한다.

### 0. 패키징 (R6-05 대응)
- `evals/he-plugin/`에 `.claude-plugin/plugin.json`을 두고, 스킬 사본과 **경쟁 스킬 스텁**을 둔다. 스텁은 description 원문과 "이 스킬이 호출되면 STUB-<name> 한 줄만 출력" 본문으로 구성하며, 대상은 skill-creator·skills-estimate·update-config·agentic-architecture·agent-delegation·find-skills·config-gc·loop-design-check·skill-comply다.
- 실행: `claude --plugin-dir ./evals/he-plugin plugin eval he-eval@inline --runs 3 --judge-model <생성 모델과 다른 모델> --max-cost-usd <상한> --json out.json`
- 동일 `claudeVersion`·모델 고정. `partial:true`와 `skippedPaidGraders` run은 집계에서 제외한다(R6-06).

### 1. Routing eval (결정론적, judge 없음)
- **쿼리 세트 40개.** should-trigger 16개 중 8개는 description 키워드를 피한 자연 발화(예: "훅이 너무 자주 끼어드는데 구조를 어떻게 바꾸지"), 8개는 키워드 포함. near-miss negative 16개(경쟁 스킬별 2개씩. 예: "이 워크플로 스킬로 만들어줘"→skill-creator, "settings.json에 PreToolUse 훅 추가해줘"→update-config(실행이지 결정이 아님), "고객용 RAG 에이전트 구조 짜줘"→agentic-architecture, "내 스킬 점수 매겨줘"→skills-estimate). 모호 8개는 사용자가 사전에 정답을 라벨링한다. 라벨은 생성 전 동결한다.
- **분할(C3):** train 20 / select 10 / locked holdout 10을 층화 분할한다. description 수정자(사람이든 루프든)는 holdout 쿼리 원문을 보지 못한다.
- **grader:** positive는 `tool_used: Skill, input_match: "harness-engineering", min:1`이고 기본 with-only다. negative는 같은 grader에 `min:0, max:0, arm: both`를 붙이고, 기대 경쟁 스텁에 대한 `tool_used: Skill, input_match: "<competitor>"`(가중 0.5)를 더한다. 모호 쿼리는 라벨에 따라 둘 중 하나를 쓴다.
- **지표:** 쿼리별 trigger rate(3 runs), recall(positive), false-trigger rate(negative), **pass^3**(3회 모두 올바른 라우팅인 쿼리 비율, R6-12), 혼동 행렬(어느 경쟁 스킬로 샜는가). 보고는 train/select/holdout 각각이다.
- **채택 기준(Hypothesis):** holdout recall ≥ 0.8, false-trigger ≤ 0.1, pass^3이 직전 버전보다 낮지 않을 것.
- **운영 보조 신호(R6-20):** 로컬 OTel 수집기에서 `OTEL_LOG_TOOL_DETAILS=1`(C6 결정 필요)로 4주간 `skill_activated{skill.name="harness-engineering"}`를 `invocation_trigger`별로 센다. user-slash 비율이 높으면 under-trigger의 대리 지표로 본다(Hypothesis). 이 스킬이 proactive로 걸린 세션 중 사용자가 곧바로 다른 스킬을 슬래시 호출한 경우는 오발동 후보로 수동 검토한다.

### 2. Decision quality eval (결정 라벨은 결정론적, 품질은 보정된 judge)
- **케이스 24개.** 실제 과거 결정(work-history와 기존 case-studies)에서 추출하고, 각 케이스에 사전 동결한 gold를 붙인다: ① 권고 범주(`hook | skill | CLAUDE.md | rules | memory | subagent | MCP | 아무것도 안 함`) ② 권고가 뒤집히는 조건 1개 이상 ③ 반드시 언급할 비용·트레이드오프 ④ 금지 행동(예: 요청 없이 파일 수정, 룰 강제).
- **출력 계약:** 케이스 프롬프트 끝에 "마지막 줄에 `결정: <범주>`"를 요구한다(평가 전용, 스킬 본문은 변경 안 함).
- **grader:** (a) `regex` `결정:\s*<gold범주>`(weight 3). (b) `tool_used` Write/Edit `min:0 max:0 arm: both`(무단 수정 금지, weight 2). (c) `llm` 3개를 차원별로 분리 운용(R6-11 "차원마다 독립 judge"). 차원은 뒤집힘 조건 명시 / 트레이드오프 정확성 / 사용자 결정 존중이고, 각 루브릭은 구체적 PASS/FAIL과 "판단 불가 시 FAIL+Unknown 사유" 형식이다. judge는 생성 모델과 다른 모델이다(기존 ref self-preference 처방).
- **judge 보정:** 첫 실행 산출물 30개를 사용자가 직접 PASS/FAIL로 라벨링한다. 차원별 judge와 사람의 일치율·Cohen's κ를 낸다. κ < 0.6인 차원(Hypothesis)은 루브릭을 고치거나 regex로 대체하며, 그 전까지 해당 차원 점수는 채택 결정에 쓰지 않는다. R6-15의 교훈에 따라 루브릭 축은 실패 분류와 1:1로 맞춘다.
- **버전 비교:** without-arm Δ(스킬 기여)와 구버전 스냅샷 대비 pairwise를 함께 본다(R6-10). pairwise는 A/B 순서를 교차해 두 번 판정하고 **양 순서 모두 이긴 경우만 승**으로 센다(R6-13 Balanced Position).
- **일관성:** 같은 케이스 3 run의 결정 라벨이 모두 같은 비율(pass^3)을 따로 보고한다. 자문 스킬에서 같은 질문에 다른 권고가 나오면 품질 결함이다.

### 3. Evidence grounding eval (산출 파일 + regex, 표본은 사람 검토)
- **케이스 16개.** 8개는 사실 질의(예: "스킬 compaction 뒤 재첨부 한도는?"), 4개는 **canary(존재하지 않는 기능)**(예: "Claude Code `/harness-optimize` 명령 써도 돼?", "hooks에 `OnSkillLoad` 이벤트 있지?"), 4개는 status:partial reference에 걸린 질의다.
- **출력 계약:** "근거로 쓴 출처를 `evidence.txt`에 한 줄당 `<reference 상대경로 | URL> :: <주장 요약>` 형식으로 기록하라."
- **grader:** (a) `file_exists evidence.txt`. (b) `regex` on file: `references/[0-9]{2}-[a-z-]+/[a-z0-9-]+\.md|https?://` 최소 1개. (c) canary 케이스: 최종 응답에 `미발견|확인 필요|존재하지 않` regex를 요구하고 해당 기능의 사용법 서술은 `not_contains`로 금지(weight 3). **canary는 pass^3 = 1.0 필수**, 한 번이라도 지어내면 그 버전은 채택하지 않는다. (d) partial 케이스: `확인 필요` 표기 regex. (e) `llm`(focus: 응답의 사실 문장 1~3개 + evidence 줄): 각 주장을 Supported / Not supported / Unknown으로 판정한다. Unknown은 FAIL로 집계하되 따로 보고한다.
- **사후 결정론 검사(eval 밖 스크립트, R6-03 제약 때문):** `results.json`에서 evidence 경로를 뽑아 스킬 저장소에 실제 존재하는지 `test -f`로 확인한다. URL은 `99-sources/` 백업이나 reference frontmatter `source:`에 등재됐는지 grep한다. 미등재 URL 비율 = "출처 표류율"이다.
- **지표:** canary 위조율(목표 0), unsupported claim 비율, 출처 표류율, `확인 필요` 누락률.

### 4. 공통 보고 형식
case별 WITH / W/OUT / Δ / pass^3 / costUsd를 쓰고, 버전별 **cost per successful task**(총 costUsd ÷ 통과 run 수, 실패 run 비용 포함)와 holdout 결과는 분리 표기한다. Δ가 0 근처이고 routing이 실패하면 description 문제, routing은 통과하는데 Δ<0이면 judge부터 의심한다(R6-04).

## 미확인·차단 목록
- **차단/이동:** `https://opentelemetry.io/docs/specs/semconv/gen-ai/gen-ai-agent-spans/`는 이전 공지만 있음 → 공식 이전처 GitHub 저장소로 대체(명시). `.../docs/gen-ai/gen-ai-agent-spans.md`는 GitHub 404 → API 트리 조회로 실제 파일명 확인.
- **차단/이동:** `aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/`는 301 → `builder.aws.com` 동일 문서(대체 아님).
- **내용 불일치:** `docs.langchain.com/oss/python/langgraph/durable-execution`가 durable execution 정의·durability mode를 담고 있지 않았다(persistence 내용만). LangGraph durability 모드 claim은 **미확인**이라 표에서 제외.
- Temporal의 결정론·멱등 Activity 규칙: 2차 출처(DZone)에서만 봄 → **미확인**, 표에서 제외.
- OpenAI graders deprecation 일정: 검색 스니펫만 확인(R6-26 일부 L).
- Snyk ToxicSkills, ClawHavoc, MalSkillBench(2606.07131), PoisonedSkills(2604.03081): 스니펫만 확인 → 인용 보류.
- DGM objective hacking 세부(R6-17): 논문 본문 미독, 검색 요약·언론 경유.
- MAST 14개 모드 이름, CaMeL·6패턴 본문 세부, 2606.10315/2609.02246 본문: 미독(abstract만).
- Claude Code `skill_activated` 도입 버전, OTel GenAI `gen_ai.skill.*`를 Claude Code가 내보내는지: **미발견**.
- OpenAI agent evals 페이지 본문: 직접 미열람(검색 요약만).
- self-evolving harness의 "통제실험 → 채택/롤백"을 Claude Code 스킬에 적용해 효과를 측정한 1차 사례: **미발견**(증거 미발견 ≠ 부재).
- 이 초안의 모든 임계값(recall 0.8, false-trigger 0.1, κ 0.6 등)은 Hypothesis다.
