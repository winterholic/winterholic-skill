---
name: observability
topic: 하네스 운영 신호(trace·도구 호출·실패·재시도·토큰·캐시·지연·비용·사람 개입·검증 결과)를 수집해 개선 결정으로 잇는 영역 hub
category: 10-domains
added: 2026-12-27
last_verified: 2026-12-27
volatility: runtime
source: R6-11·R6-15·R6-20·R6-21·R6-22·R6-23·R6-24·R6-25·R6-26, R3:X7, R7 공개용 일반화 버전 (evidence/harness-engineering-20261227/research/)
tags: [observability, otel, telemetry, trace, failure-taxonomy, claude-code, genai-semconv]
status: active
verification_note: 사실은 R6 연구 파일(공식 문서 원문 grep)과 R3·V-R3 에서 가져왔다. 이 hub 작성자가 Claude Code monitoring 문서를 다시 열지는 않았다. OTel GenAI 규격의 Development 상태 표기는 연구 단계에서 내려받은 원문 사본으로 재확인했다. skill_activated 이벤트의 도입 버전은 미확인이다.
---

# 관측 (Observability)

## 핵심 한 줄
로그가 쌓이는 것과 관측되는 것은 다르다. 신호를 실패 분류 축에 맞춰 모으고, 임계와 담당자를 붙이고, 같은 지표로 개선 전후를 다시 잴 때만 관측이 결정으로 이어진다.

## 언제 이 hub 를 여나
- "에이전트가 어디서 시간을 쓰는지, 왜 멈췄는지 모르겠다"
- "스킬이 실제로 몇 번 발동되는지 재고 싶다"
- "Claude Code OTel 을 켜면 무엇이 보이고 무엇이 가려지나"
- "여러 런타임을 한 대시보드로 보고 싶다. 표준 어휘가 있나"
- "로그는 넘치는데 장애를 늦게 알았다"

## 핵심 원칙
1. **관측 대상은 결과가 아니라 경로까지다.** 최소 단위는 trace와 span, 도구 호출, 실패와 그 분류, 재시도, 토큰과 캐시 적중, 지연과 소요 시간, 비용, 사람 개입(승인 대기 포함), 검증 결과, 결정 근거(decision trace)다. Anthropic 의 평가 용어로는 task·trial·grader·transcript·outcome 을 따로 남겨야 사후에 원인을 가를 수 있다 [R6-11].
2. **Claude Code 는 자체 OTel 신호를 낸다. 의미를 확인하고 쓴다.** `claude_code.skill_activated` 의 `invocation_trigger`(user-slash, claude-proactive, nested-skill)로 스킬이 사용자 호출인지 모델 판단인지 가를 수 있다 [R6-20]. `api_retries_exhausted` 는 재시도 고갈을, `subagent_completed` 는 서브에이전트 소요를 보여 준다. 단 `subagent_completed` 의 `total_tokens` 는 마지막 요청 크기이고 합계가 아니다 [R6-21]. trace(beta)는 `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA=1` 로 켜고, `tool.blocked_on_user` span 으로 사람 대기와 정지(stall)를 구분한다 [R6-22]. 런타임 세부는 [[claude-code]] 가 정본이다.
3. **기본 redaction 은 프라이버시 결정과 묶여 있다.** 사용자 스킬 이름은 `OTEL_LOG_TOOL_DETAILS=1` 없이는 `custom_skill` 로 가려진다 [R6-20]. 이 값을 켜면 Bash 명령과 파일 경로도 함께 기록된다. 라우팅을 재려면 먼저 수집기를 로컬로 한정할지, 외부 전송을 막을지 정해야 한다 [R6 시사점 C6].
4. **표준 어휘는 참고용이다.** OTel GenAI semantic conventions 는 `open-telemetry/semantic-conventions-genai` 저장소로 옮겨졌고 전부 Development 상태다(하위 호환 보장 없음). `invoke_agent`(LLM 이 제어 흐름)와 `invoke_workflow`(앱이 제어 흐름)를 구분하고, `execute_tool` 의 `load_skill`·`read_skill_resource` refinement 와 `gen_ai.skill.*` 속성이 2026-12-24 커밋에 생겼다 [R6-23, R6-24]. Claude Code 가 이 속성을 내보낸다는 근거는 찾지 못했다. 구 opentelemetry.io 페이지는 "no longer maintained"라 인용하지 않는다.
5. **런타임마다 관측 표면이 다르고 바뀐다.** OpenAI Evals 대시보드의 trace grading 워크플로는 2026-11-30 에 종료됐고 trace 열람은 남았다 [R6-26]. Antigravity 는 App 2.39.0 에서 OpenTelemetry 내보내기를 추가했다 [R3:X7, changelog 요약 수준]. 비교 표는 [[capability-matrix]].
6. **로그 노출은 관측이 아니다.** 한 개인 업무 에이전트 플랫폼에서 관리 계정이 12일간 로그아웃 상태였고 같은 오류 로그가 64,363회 쌓였지만 아무도 알지 못했다(작업 기록 자기보고) [[user-harness-failure-patterns-2026]]. 로그는 있었고 상태와 알림이 없었다. 관측은 "상태 + 임계 + 담당자 + 한 번만 크게 알림"이다.
7. **루브릭 축과 실패 분류 축을 맞춘다.** 운영 거래 에이전트의 내장 LLM judge 는 사람이 찾은 체계적 패턴 9개 중 2개만 잡았고, 거친 3축 루브릭 탓에 상태 결함 114건 중 113건을 엉뚱한 범주로 보냈다 [R6-15, preprint, 단일 배포]. 실패 분류의 출발점으로 MAST 의 14개 모드·3개 범주(system design, inter-agent misalignment, task verification)를 쓸 수 있다 [R6-25, preprint, 모드 이름은 본문 미독].
8. **관측은 개선 루프의 첫 칸이다.** 신호 → 실패 분류 → 가설 → 변경 → 같은 지표로 재측정 순서가 지켜지지 않으면 대시보드는 장식이다. 변경의 채택 판정은 [[harness-evaluation]] 과 [[self-evolving-harness]] 가 맡는다.

## 결정 규칙

| 상황 | 선택 | 이동 |
|---|---|---|
| 스킬이 덜 발동되는지 의심 | `skill_activated` 를 `invocation_trigger` 별로 센다. user-slash 비율이 높으면 under-trigger 후보(가설). 먼저 C6 프라이버시 결정 | [[harness-evaluation]] |
| 에이전트가 멈춘 것인지 사람을 기다리는 것인지 모름 | trace beta 의 `tool.blocked_on_user` 와 도구 실행 span 을 분리해 본다 | [[reliability-recovery]] |
| 같은 오류가 반복됨 | 반복 횟수 대신 상태 전이를 기록하고, 상태가 바뀔 때만 알린다 | [[reliability-recovery]] |
| 수치를 의사결정에 쓰려 함 | 필드 정의를 먼저 확인한다(합계인지 마지막 값인지, 캐시 포함인지) | [[silent-source-substitution]] |
| 여러 런타임을 한 곳에서 관측 | GenAI semconv 어휘로 이름을 맞추되 규격 버전을 고정하고 Development 임을 적는다 | [[harness-portability]] |
| 비용을 보고 싶음 | 토큰·캐시·실패 run 비용까지 포함해 해결 과업당 비용으로 본다 | [[cost-performance]] |

## 적용하지 말아야 할 조건
- 관측을 위해 상세 로깅을 켜면서 외부 수집기로 명령·경로를 보내지 않는다. 비밀이 transcript 와 로그에 남을 수 있다 [[trust-security]].
- OTel GenAI 속성 이름을 안정 API 처럼 하드코딩하지 않는다. Development 단계다.
- 종료된 OpenAI trace grading 을 현행 기능으로 인용하지 않는다.
- LLM judge 점수 하나를 운영 품질 지표로 쓰지 않는다. 회귀 최저선으로만 쓴다 [R6-15].
- 관측 지표를 개선 목표로 직접 최적화하지 않는다. 지표가 목표가 되면 하네스가 지표를 맞추도록 변한다 [[evaluation-integrity-family]].

## 측정 지표
- 재시도 고갈 비율(`api_retries_exhausted`)과 같은 오류의 연속 횟수
- 장애 발생부터 감지까지의 시간(time-to-detect)
- 스킬 발동 중 proactive 비율, 발동 직후 다른 스킬로 갈아탄 비율(오발동 후보)
- 사람 대기 시간 비중(`tool.blocked_on_user`)과 사람 개입 횟수
- 실패 분류별 건수와 미분류 비율
- 해결 과업당 비용과 소요 시간

## 관련 자료
- [[harness-evaluation]] — 관측 신호를 채택 판정으로 바꾸는 방법
- [[reliability-recovery]] — 감지한 실패를 분류하고 복구하는 규칙
- [[cost-performance]] — 토큰·캐시·지연 지표를 비용 결정으로
- [[claude-code]], [[codex]], [[capability-matrix]] — 런타임별 관측 기능
- [[user-harness-failure-patterns-2026]] — 로그 폭주와 침묵 장애 사례
- [[ttakkari-harness-audit-2026-11]] — 지표 필드 이름 불일치로 숫자가 조용히 바뀐 사례
- [[silent-source-substitution]] — 실패를 보고하지 않고 대체하는 계열
- [[evaluation-integrity-family]] — 지표를 목표로 삼을 때의 왜곡

## 출처
- Claude Code Monitoring: https://code.claude.com/docs/en/monitoring-usage (R6-20·R6-21·R6-22, 확인일 2026-12-27, 문서 일부 grep)
- OTel GenAI semconv: https://github.com/open-telemetry/semantic-conventions-genai (R6-23·R6-24, 2026-12-24 커밋, 확인일 2026-12-27)
- OpenAI Trace grading: https://developers.openai.com/api/docs/guides/trace-grading.md (R6-26)
- Demystifying evals for AI agents (2026-01-09): https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents (R6-11)
- Catching One in Five, arXiv 2606.10315 (preprint, R6-15) · MAST, arXiv 2503.13657 (preprint, R6-25)
- Antigravity changelog: https://antigravity.google/changelog/ (R3:X7)
- 연구 파일: evidence/harness-engineering-20261227/research/R6-eval-methods.md, R3-openai-cross.md, V-R3.md
