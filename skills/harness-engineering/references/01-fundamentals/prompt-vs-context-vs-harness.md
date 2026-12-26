---
name: prompt-vs-context-vs-harness
topic: 프롬프트·컨텍스트·하네스 3계층 중첩 모델과, 문제를 어느 계층·어느 소유층에서 고칠지 판단하는 법
category: 01-fundamentals
added: 2026-05-26
last_verified: 2026-12-27
volatility: principle
source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · Atlan blog · Anthropic·OpenAI 2026 모델 가이드
tags: [layering, prompt, context, harness, fundamentals, diagnosis, ownership]
status: revised-2026-12-27
revision_note: 2026-12-27 3계층(범위 축)에 소유 축(모델·런타임·SDK·사용자, canonical은 harness-concept)을 교차시킨 진단표를 추가했다. 모델 교체 뒤 증상, 같은 문장의 위치 효과, 재실행 노이즈 확인을 진단 가이드에 넣었다. 2026-05-26 공식 정의 인용은 유지.
verification_note: Anthropic context engineering 정의 인용은 2026-05-26 확인분을 유지했다. 추가한 근거는 2026-12-27 연구 라운드 claim(R2·R3·R4)이다.
---

# 프롬프트 vs 컨텍스트 vs 하네스

## 핵심 한 줄
**하네스 ⊃ 컨텍스트 ⊃ 프롬프트**는 범위의 축이다. 실제로 고칠 곳을 고르려면 여기에 "누가 그 층을 소유하나(모델·런타임·SDK·사용자)"라는 두 번째 축을 겹친다. 사용자가 바꿀 수 있는 것은 사용자 하네스뿐이고, 나머지는 설정·모델 선택·버전으로만 움직인다.

## 본문

### Anthropic 공식 정의 (Context Engineering)
> "Context engineering refers to the set of strategies for curating and maintaining the optimal set of tokens (information) during LLM inference, including all the other information that may land there outside of the prompts."
> "At Anthropic, context engineering is viewed as the natural progression of prompt engineering."
> "As we move towards engineering more capable agents that operate over multiple turns of inference and longer time horizons, we need strategies for managing the entire context state."

Anthropic은 context engineering을 prompt engineering의 자연스러운 확장으로 본다. 하네스는 그 위의 시스템 전체 층으로 이 라이브러리가 정리한다.

### 3계층 정의 (범위 축)
| 레이어 | 답하는 질문 | 범위 | 산출물 |
|--------|------------|------|--------|
| **Prompt** | 한 턴에서 모델에게 뭐라고 시킬까 | 단일 메시지 | 잘 쓰인 instruction |
| **Context** | 이 턴에서 모델이 뭘 봐야 하나 | 한 턴의 입력 전체 | 선별된 RAG·도구 결과·메모리 |
| **Harness** | 에이전트 전체가 어떻게 굴러가나 | 시스템 전체 | 루프·도구·권한·평가·관측 인프라 |

프롬프트는 컨텍스트의 한 조각이고, 컨텍스트는 하네스가 매 턴 만들어내는 산출물이다.

### 두 번째 축: 소유층
소유층 정의(모델 안으로 흡수된 하네스, 런타임, SDK·플랫폼, 사용자)는 [[harness-concept]]이 canonical이다. 여기서는 범위 축과 겹친 배치만 보인다.

| 범위 \ 소유 | 모델 | 런타임 | 사용자 |
|---|---|---|---|
| Prompt | 지시를 얼마나 문자 그대로 읽나(예: never 절대 해석) | 런타임 시스템 프롬프트 | 사용자 메시지, 스킬 본문 |
| Context | adaptive thinking이 스스로 정하는 사고량 | 스킬 listing 예산, compaction 재첨부, 서브에이전트 시작 컨텍스트 | 지시 파일 크기, 메모리, 무엇을 읽힐지 |
| Harness | 스스로 위임·지속하는 경향 | 루프, hook 실행기, 동시성 한도, 권한 엔진 | hook 스크립트, 권한 규칙, 평가 |

예: 스킬이 안 켜지는 문제는 사용자 프롬프트(description 문구)처럼 보이지만, Claude Code에서는 런타임 컨텍스트 층의 listing 예산 때문에 덜 쓰는 스킬의 description이 아예 빠졌을 수 있다 [공식 문서 · Claude Code skills · R2:D1]. Codex CLI에서는 description이 초기 목록에 들어가지 않는 것이 기본이다 [공식 문서 · R3:C5].

### 어느 계층 문제인가 — 판단 가이드
| 증상 | 의심 계층 | 먼저 할 일 |
|------|------------|-----------|
| 한 번의 답이 안 좋다 | Prompt(사용자) | 지시문 다시 쓰기, 예시, 구조화 출력 |
| 답이 들쭉날쭉, 맥락을 놓침 | Context(사용자·런타임) | 무엇이 실제로 컨텍스트에 들어갔는지 런타임 도구로 확인(`/context` 등), 메모리·도구 결과 정리 |
| 같은 실수 반복, 시스템적 결함 | Harness(사용자) | hook·스킬·권한·평가 재설계 |
| 모델을 바꾼 뒤 과잉 승인·과위임·끊기는 문체 | 사용자 하네스에 남은 이전 모델용 지시 | 모델 프로파일의 재평가 체크리스트([[claude-fable-5-2]] 등) [R2:B1] |
| 런타임 업데이트 뒤 동작이 바뀜 | 런타임 기본값 | 런타임 프로파일의 정정 표([[claude-code]]) |
| 같은 문장인데 효과가 들쭉날쭉 | 위치(시스템 프롬프트 대 턴 단위 메시지) | 위치를 바꿔 비교. Opus 5.6에서 같은 리마인더가 턴 단위 system message일 때 시간 약 15%, 시스템 프롬프트일 때 약 8% 단축됐다(벤더 내부) [R2:E6] |
| 하네스를 바꾸니 점수가 올랐다 | 측정 노이즈일 수 있음 | 재실행 분산부터 잰다. 성숙한 하네스 간 교체 효과가 재실행 flip과 같은 13%였다(preprint) [R4:C-01] |

### 흔한 혼동
- "프롬프트 엔지니어링"이라고 부르지만 실제로는 컨텍스트나 하네스 문제인 경우가 많다.
- 모델 교체로 해결될 줄 알았는데 안 되는 문제는 대개 하네스 문제다. 반대로 모델을 교체한 뒤 생긴 문제는 하네스가 이전 모델에 맞춰져 있어서일 수 있다.
- 런타임이 이미 하는 일(예: 최신 모델의 Todo 관리 제외, compaction 뒤 스킬 재첨부)을 사용자 하네스로 다시 만드는 것도 흔한 낭비다.
- 하네스 과설계로 한 줄 응답을 무겁게 만드는 것도 흔한 실수다.

## 적용하지 말아야 할 조건
- 소유층 표의 예시는 2026-12-27 기준 Claude Code·Codex 사실이다. 다른 런타임에서는 해당 런타임 프로파일로 다시 확인한다.

## 관련 자료
- [[harness-concept]] — 4계층 소유 모델 canonical
- [[12-standard-components]] — 구성 요소 진단 체크리스트
- [[context-engineering]] — 컨텍스트 영역 hub
- [[capability-matrix]] — 런타임별 컨텍스트·스킬 노출 차이

## 출처
- Anthropic, Effective context engineering for AI agents — https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (2026-05-26 확인)
- Atlan, Harness Engineering vs Prompt Engineering — https://atlan.com/know/harness-engineering-vs-prompt-engineering/
- 연구 claim: R2:B1·D1·E6, R3:C5, R4:C-01 (`evidence/harness-engineering-20261227/research/`)
