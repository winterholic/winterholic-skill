---
name: instruction-file-decay
topic: 지시 파일의 부패 — 모순 누적·낡은 규칙·"읽었지만 안 따름", 그리고 스킬 vs 항상-로드 논쟁
category: 04-anti-patterns
added: 2026-08-25
source: HN 원 스레드 다수(ID 표기) + Vercel eval + anthropics/claude-code 이슈
tags: [claude-md, agents-md, skills, rules, decay, community, 2026-08]
status: revised-2026-12-27
volatility: runtime
revision_note: 공식 점검 도구 /doctor prompt-audit(Claude Code v2.1.283)와 stale 참조 정량 근거(arXiv 2606.09090)를 7절로 추가했다. 기존 1~6절의 커뮤니티 근거는 유지한다.
verification_note: 원 스레드 직접 열람분과 스니펫분을 구분 표기. 다수가 community 일화. 7절의 prompt-audit 도입 버전은 V-R2 #11에서 CHANGELOG와 docs 일치 확인, 2606.09090은 abstract 수준 preprint.
---

# 지시 파일의 부패 (instruction file decay)

## 핵심 한 줄
CLAUDE.md·AGENTS.md 같은 지시 파일은 **길어져서** 나빠지는 게 아니라, **시간이 지나며 서로 모순되고 낡아서** 나빠진다. 그리고 **읽혔다는 것이 따랐다는 뜻이 아니다.**

> [[description-bloat]]는 **크기** 축, [[rule-over-enforcement]]는 **강도** 축이다. 이 문서는 **시간** 축이다.

---

## 1. 모순 누적 — 크기보다 이것이 문제다

HN 49051361(463pt/404댓글, 원 스레드 직접 열람) 실무자 발언:
> 커밋·문서·채팅 이력에서 **수년간 자라난 50개 지침은 결국 서로 모순**하게 되고, 상황에 따라 원치 않는 행동이 된다. **"지침을 더 줘서 똑똑하게 만들기"는 헛된 희망**이다 — 기본으로 돌아가라. (작성자 `anon-3988`)

벤더 자신도 같은 진단을 냈다 — 2026-07-24 공식 글이 자사 사례로 *"leave documentation as appropriate"* vs *"DO NOT add comments"* 라는 **내부 상충 지시**를 든다. → [[vendor-narrative-provenance]]

## 2. 낡은 규칙이 끌어내린다 (stale rule drag)

HN 49376287 스레드의 원문(`alex-jacobs.com/posts/claudemd/`) 요지:
> **"CLAUDE.md의 상당 부분이 이제는 존재하지 않는 모델을 위해 쓰인 지시라서, 더 똑똑해진 모델을 스스로 맞혔을 답에서 적극적으로 밀어내고 있다고 확신하지만 — 어느 줄이 그런지는 알 수 없다."**

⇒ 이것이 [[../05-decision-trees/harness-component-stress-test]]가 필요한 이유의 커뮤니티판이다. **부품마다 "언제·왜 넣었는지"를 적어두지 않으면, 나중에 무엇을 빼야 하는지 알 수 없다.**
> ⚠️ 그 스레드는 후반부가 "글이 AI 생성 아니냐"는 논쟁으로 흐른다(29pt/28댓글). **인용은 위 한 문장까지만.**

## 3. "읽었다"와 "따랐다"는 별개 상태다

anthropics/claude-code 이슈 **#43557** — 규칙을 **문자 그대로 인용까지 시켜놓고**(로드 확인됨) **실행 단계에서만** 어긴 사례. 보고자가 `git diff`·`ls -lt`로 파일 무결성까지 검증해 보고했고, **`REQUIRED`/`MUST` 대문자 강조로도 안 먹혔다.**

⇒ description 튜닝이 아니라 **강제 지점을 프롬프트에서 훅으로 내려야 하는 근거**. 상세는 [[fake-multi-agent-verification]]에 함께 기록.

## 4. ★ 미해결 논쟁 — 스킬(지연 로드) vs 항상 컨텍스트에 있는 파일

**양쪽 다 근거가 약하다. 이 코퍼스는 한쪽 편을 들지 않는다.**

| | 주장 | 근거 |
|---|---|---|
| **지연 로드(스킬)** | 상세 지침을 스킬로 분리하고 필요할 때 로드하라 | Anthropic 공식(2026-07-24), progressive disclosure |
| **항상 로드(AGENTS.md)** | 지연 로드는 아예 발동하지 않는다 | Vercel *"AGENTS.md outperforms skills in our agent evals"* — **eval 케이스의 56%에서 스킬이 한 번도 호출되지 않았다**(문서 접근 권한은 있었으나 사용하지 않음) |

**그러나 그 eval도 약하다** (같은 HN 스레드 46809708의 즉각 반론, 직접 열람):
- **33케이스 규모** — baseline 29/33 · skills 31/33 · skills+명시 프롬프트 32/33 · AGENTS.md 33/33
- 본문 표와 스크린샷 수치가 불일치
- **4점 차이는 비결정적 모델에서 노이즈와 구분 불가**

⇒ **방향성("항상 컨텍스트에 있는 것이 유리")은 그럴듯해도 수치가 주장 강도를 뒷받침하지 못한다.** 이 코퍼스에 넣을 결론은 **"스킬이 열등하다"가 아니라 "스킬이 발동하지 않을 수 있다는 것을 설계 변수로 다뤄라"** 다. → [[../03-patterns/skill-description-tuning]]

관련 실무 관찰(HN 47034087, arXiv 2602.11988 "Evaluating AGENTS.md" 스레드, 직접 열람) — 최고 평가 댓글의 처방:
> *"정적 지시문이 LLM을 다른 파일로 안내하는 방식은 현행 모델 기준 안티패턴"* 이며, 대신 **해당 하위 폴더에 별도 AGENTS.md를 두면 그 폴더 파일을 읽을 때 자동으로 컨텍스트에 들어온다.**
⇒ Claude Code의 **path-scoped rules**([[../02-components/rules]])가 정확히 이 형태다. **다른 생태계가 같은 문제에 도달했다는 수렴 신호.**

같은 스레드의 자기기만 경고:
> 룰 튜닝이 효과 있다는 **'느낌'은 항상 동의해주는 도구가 만든 자기기만일 수 있고**, 실제로는 규칙 적용이 일관되지 않고 준수도가 주 단위로 흔들려, **보상이 불분명한 메타문서 수정에 몇 시간을 쓰게 된다.**

## 5. 근거가 약해 채택하지 않은 것 (명시적 기각)

- **"부정형 지시가 오히려 그 행동을 유발한다"** — 복수의 비공식 관찰이 있으나 **본인들이 "과학적 근거 없는 체감"이라고 명시**. 그럴듯하지만 코퍼스 규범으로 쓰지 않는다
- **"Claude Code에 Opus 5더러 서브에이전트를 쓰지 말라는 하드코딩 지시가 있다"** — 출처가 Reddit 게시물이고, **같은 스레드에 반증 관찰 2건**(Opus 5가 첫 태스크에서 곧바로 서브에이전트 2개를 띄웠다)이 달렸다. 스레드도 28pt/13댓글로 작다. **미검증으로 죽여둔다**
- **롱컨텍스트 열화 여부** — 한쪽은 "Opus 4.6+에서 700~900K 토큰에도 저하 없음", 다른 쪽은 "그 절반에서 오케스트레이터가 5단계 루프를 잊는다"(스크린샷 2장). **양쪽 다 태스크셋·재현 절차 없음** — 일화 대 일화라 어느 쪽도 규범이 될 수 없다. [[../07-llm-theory/context-rot-length-vs-performance]]를 **자명한 법칙처럼 인용하지 말라는 반례쌍**으로만 기록

## 6. 실무 처방 — 룰 대신 강제장치

HN 46098838(748pt/290댓글, 직접 열람) 계열의 실무 입장:
> CLAUDE.md를 만지는 대신 **린트·타입체크·테스트를 자동화하고 완료 전 반드시 실행**시켜라. 에이전트가 반복해서 싫은 짓을 하면 룰 추가보다 **린트 규칙·테스트 추가**가 낫다.

**반론도 같이 적는다**: 규칙 파일은 *"적합한 코드 여러 개를 매번 읽게 하는 것"* 보다 컨텍스트를 덜 먹고, git hook은 **커밋 시점에야 알려줘 이미 쓴 코드를 되돌리게 만든다**.

같은 스레드의 **재현 가능한 절차** (이 문서에서 가장 실용적인 항목):
> **`ANTHROPIC_BASE_URL`을 로깅 프록시로 지정하면 하네스가 실제로 컨텍스트에 무엇을 주입하는지 볼 수 있다.** 글 저자는 Cloudflare AI Gateway, 다른 실무자는 mitmproxy를 권한다.
⇒ [[../03-patterns/harness-cost-measurement]]의 오버헤드 실측이 바로 이 방법으로 나왔다. **자기 하네스를 재려면 이것부터 하면 된다.**

## 7. 2026-12 보강 — 공식 점검 도구와 정량 근거

- Claude Code `/doctor prompt-audit`(v2.1.283, 2026-09-25 릴리스)는 CLAUDE.md·skills·agents·rules에서 낡은 지시, 존재하지 않는 파일·명령 참조, 파일 간 모순, 이전 모델용 프롬프트 패턴을 찾아 수정안을 보고한다. 사용자가 요청하기 전에는 아무것도 고치지 않는다 [R2:D2·R1b:C10, V-R2 #11]. 정확도는 미확인이다. 결과는 후보 목록으로 읽고 제거는 [[harness-lightening-and-removal]] 절차로 잰다
- 저장소 356개 표본의 23.0%에서 CLAUDE.md·AGENTS.md·.cursorrules의 stale 코드 참조가 나왔고, 기존 문서 일관성 검사기로 잡을 수 있었다 [R4:C-33, arXiv 2606.09090, preprint abstract]
- 시간 축 실패의 계열 지도: 낡은 참조는 [[harness-bloat-family]] 7절(Dead Reference), 복사본끼리의 모순은 8절(Duplicate Knowledge), 낡은 모델 가정은 [[stale-assumption-family]] 1절

## 관련 자료
- [[description-bloat]](크기) · [[rule-over-enforcement]](강도) — 이 문서는 시간 축
- [[../02-components/rules]] — path-scoped가 §4 수렴 처방의 구현
- [[fake-multi-agent-verification]] — "읽었다 ≠ 따랐다"의 이슈 근거
- [[../05-decision-trees/harness-component-stress-test]] — 낡은 부품을 빼는 결정
- [[../03-patterns/harness-cost-measurement]] — 프록시 계측

## 출처 (HN은 전부 원 스레드 직접 열람, Algolia API로 댓글 트리 파싱)
- https://news.ycombinator.com/item?id=49051361 (463pt/404c)
- https://news.ycombinator.com/item?id=46809708 · 46816705 · 46970901 (Vercel eval + 반론)
- https://news.ycombinator.com/item?id=47034087 · 47045128 (AGENTS.md 논문 스레드)
- https://news.ycombinator.com/item?id=46098838 · 46100225 (프록시 계측)
- https://news.ycombinator.com/item?id=49376287 (stale rule drag, 원문 alex-jacobs.com/posts/claudemd/)
- https://github.com/anthropics/claude-code/issues/43557
- Vercel, "AGENTS.md outperforms skills in our agent evals" · arXiv 2602.11988 (스레드 경유, 원문 미열람)
