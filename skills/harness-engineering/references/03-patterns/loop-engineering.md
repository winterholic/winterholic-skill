---
name: loop-engineering
topic: Loop Engineering — 정의·주창자·이론 근거·비판 지형 (2026-06 유행)
category: 03-patterns
added: 2026-07-07
source: https://addyosmani.com/blog/loop-engineering/ (2026-06-07) · https://lucumr.pocoo.org/2026/6/23/the-coming-loop/ · https://claude.com/blog/getting-started-with-loops (2026-06-30, WebFetch 직접) · https://www.theregister.com/ai-and-ml/2026/06/24/loop-engineering-latest-ai-buzzword-still-needs-humans-in-the-loop/5261735
tags: [loop-engineering, autonomy, verification, cognitive-surrender, 2026-06]
status: revised-2026-12-27
last_verified: 2026-12-27
volatility: runtime
revision_note: '`/goal`의 현행 공식 정의(세션 범위 prompt-based Stop hook, 소형 모델 판정, 대화에 드러난 것만 판정)와 Stop hook block 상한, 무인 루프의 완료 판정 공식 권고를 "판단 프레임" 앞에 한 절로 추가했다. 나머지 본문은 2026-07 판 그대로다.'
verification_note: lite-research external std(2026-07-07, wf_f0e93282-cb8)로 수집·배치 검증. Osmani·Ronacher 원문 직접 fetch 확인, 공식 loops 글 본문 WebFetch 직접 확인. Cherny 발언 원출처(팟캐스트 등)는 미확인 — Osmani 글 + Register 보도 이중 인용으로만 성립. Ronacher "appearing more robust while less understandable" 정확 문구는 재확인 필요(취지는 원문 일치).
---

# Loop Engineering

## 핵심 한 줄
**"에이전트를 프롬프트하는 사람인 자신을 대체하고, 그것을 하는 시스템을 설계한다"**(Osmani) — 2026-06에 유행한 프레임. 구조적으로는 내부 agent loop(모델의 tool call 반복) 밖에 **외부 harness loop**(작업 큐잉→실행→완료 평가→계속/재지시)를 한 겹 더 얹는 것(Ronacher). 옹호·비판 모두 1차 출처가 확보됨 — 아래 양쪽 병기.

## 정의 (3층위)

1. **Osmani (2026-06-07, 대중화 글)**: "Loop engineering is replacing yourself as the person who prompts the agent. You design the system that does it instead." 구성요소 6종 — automations(스케줄 발견·트리아지)·worktrees(병렬 격리)·skills·plugins/MCP·검증 전담 sub-agents(self-grading bias 방지)·외부 영속 상태(markdown/Linear).
2. **Ronacher (2026-06-23, 가장 명료한 구조 정의)**: 내부 agent loop vs 외부 harness loop의 이중 루프. 핵심 verbatim — "The task stays alive beyond the point where the model by itself would normally have said: I am done."
3. **Anthropic 공식 (2026-06-30 "Getting started with loops")**: "loops as agents repeating cycles of work until a stop condition is met." 'loop engineering'이라는 용어를 정면으로 쓰지 않고 루프 4유형으로 문서화 — turn-based / goal-based(`/goal`, "verifiable exit criteria" 있는 작업) / time-based(`/loop` 로컬·`/schedule` 클라우드) / proactive(버그 리포트·트리아지·마이그레이션·의존성 업그레이드 같은 "잘 정의된 반복 작업 스트림").

## 계보
Boris Cherny(Claude Code 책임자): "I don't prompt Claude anymore. I have loops running that prompt Claude... My job is to write loops" (2026-06, 원출처 미확인 — Osmani 글·Register 보도 이중 인용). Peter Steinberger(6/7 발언이 담론 촉발점, Register 확인) → Osmani가 6월 대중화.

## 옹호 논리 (이론 근거)
- **self-grading bias 회피**: 생성자와 검증자 분리 — [[generator-evaluator-separation]]과 동일 원리. Osmani의 검증 전담 sub-agent, 공식 글의 "A reviewer with fresh context is less biased".
- **인간 병목 제거**: 턴마다 사람이 프롬프트하는 것이 처리량 상한 → 루프가 발견·위임·검증을 대행.
- **Ronacher의 완화 조건**: 지속 신호는 "It does not have to be objective or binary, it just has to be useful enough to drive another iteration" — 검증 엄밀성 요구를 낮추는 옹호 측 핵심 문장 (비판 측이 정확히 이 지점을 공격).

## 비판 지형 (4갈래 — 전부 출처 있음)

1. **실무 비판 (Ronacher 본인, 가장 실질적)**: 루프는 *검증 가능한 기계적 작업*(포팅·성능 탐색·보안 스캔·비영속 PoC)에는 맞다. 그러나 영속 코드에선 반복마다 방어 코드가 누적("add fallbacks instead of making bad states impossible")되고, 인간 역할이 "My role is reduced to that of a messenger"로 축소되며, "People merge code they cannot fully explain" — 팀의 기계 없는 코드 이해 능력 상실.
2. **옹호자 내부 비판 (Osmani 스스로)**: "cognitive surrender" — 루프 산출물 무비판 수용 시 시스템 이해도 침식. "Your job is to ship code you confirmed works" — 검증 책임은 끝까지 인간에게. **비판의 1차 출처가 옹호 글 안에 있음.**
3. **개념 환원 비판**: "LLM 콜 달린 while 루프에 새 이름"(extra-steps.dev 풍자, HN 스레드 — 규모 수치 미검증) · The Register 2026-06-24 "still needs humans in the loop, 데모가 실제 조종 노력을 숨긴다" · Sonar "Loop engineering without verification is just automation" (제목만 확인, 본문 미확인).
4. **경제 비판 (Ed Zitron)**: "celebrating and evangelizing autonomous token consumption" — 벤더가 부추기고 싶은 지출 (Register 보도 경유 확인).

## 공식 가이드의 절제 (Anthropic 자체가 과열 방지 문구를 넣음)
- "Not all tasks require complex loops; **start with the simplest solution** and use these patterns selectively."
- "The quality of a loop's output depends on **the system around it**" — 루프 자체가 아니라 주변 검증 체계가 품질 결정.
- "The more **quantitative** the checks are, the easier it is for Claude to self-verify" + "Define clear success and stop criteria."

## 2026-12 런타임 사실 (추가)

- Claude Code `/goal`은 "a wrapper around a session-scoped prompt-based Stop hook"이다. 판정자는 small fast model이고 대화에 드러난 것만 본다(명령 실행·파일 읽기 안 함). 조건에 "or stop after 20 turns" 같은 상한을 넣으라고 권한다. Stop hook이 도구 호출 없이 8회 연속 block하면 무시된다(`CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`) [Official Doc · code.claude.com/docs/en/goal, hooks-guide · R2:D10 · 2026-12-27].
- Opus 5.5 무인 루프 공식 권고: text-only `end_turn`을 완료 증거로 보지 말고, 남은 항목은 체크리스트(to-do 도구나 파일)로 관리하고, 별도 소형 모델이 완료 조건을 판정하며, 자동 계속은 2~3회에서 멈춘다 [Official Doc · R2:E3, V-R2 추가 관찰].
- 함의: 판정자가 대화만 보므로 "완료"를 증명하는 출력(테스트 결과 등)이 대화에 찍히게 설계해야 한다. 정지 근거는 프롬프트보다 하네스가 강제할 때 증거를 따랐다는 preprint 결과도 있다 [R4:C-18].

## 본 라이브러리의 판단 프레임 (자문용)
- 이미 있는 [[../04-anti-patterns/loop-and-a-dream]]("그냥 while 루프 돌리면 안 돼")과 동전의 양면: loop engineering의 실체는 **루프가 아니라 루프를 감싼 검증 체계**다. 검증이 정량적·독립적이면 기존 [[generator-evaluator-separation]]의 연장이고, 아니면 loop-and-a-dream 안티패턴으로 퇴화.
- 적용 판별 질문 2개: ① 종료 조건이 기계 검증 가능한가(verifiable exit criteria)? ② 산출물이 영속 코드인가(영속이면 Ronacher 비판 직격)? — ①yes+②no일 때만 루프 후보.
- 'loop engineering' **용어 자체**를 다루는 학술 문헌은 미발견(2026-07-07 기준). 단 하네스/스킬 일반의 학술 문헌은 실재 → [[../07-llm-theory/harness-academic-literature-2026]].

## 관련 자료
- [[../04-anti-patterns/loop-and-a-dream]] · [[generator-evaluator-separation]] · [[../99-sources/getting-started-with-loops-anthropic-2026-07-07]]
