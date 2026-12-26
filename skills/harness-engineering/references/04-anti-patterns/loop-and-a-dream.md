---
name: loop-and-a-dream
topic: "Loop and a dream" — while 루프에 LLM만 박은 구조
category: 04-anti-patterns
added: 2026-05-26
source: 내부 분석 + Addy Osmani 블로그 (간접 참고)
volatility: principle
tags: [anti-pattern, naive-loop, no-learning, no-recovery]
status: revised-2026-12-27
revision_note: R1b 판정(통합)에 따라 루프 설계 정본을 loop-engineering으로, 무제한 자율 실행·재시도 폭주 세부를 orchestration-failure-family로 넘기고 이 파일은 원형 설명만 남겼다. "모델 commodity 시대, 하네스가 진짜 IP" 서술은 2026 preprint 근거와 충돌해 정정했다. 2026-12-27 감사 반영: 출처의 개인 홈 경로를 '내부 분석 보고서(2026-05-26, 비공개)' 같은 일반 표기로 바꿨다.
verification_note: "Loop and a dream"이라는 정확 표현은 Addy Osmani 블로그에서 직접 인용 못함 (확인일 2026-05-26 WebFetch 결과). 안티 패턴 자체는 일반적 인식 — 단 정확한 표현 출처는 미확인.
---

# "Loop and a dream" 안티 패턴

## 핵심 한 줄
**while True에 LLM만 박은 구조**. 같은 실패가 반복돼도 학습이 남지 않고, 권한·평가·관측 없이 무작정 도구만 쥐여준 상태.

> 2026-12-27: 루프 설계 정본은 [[loop-engineering]], 런타임별 반복 상한과 처방은 [[orchestration-failure-family]] 4·5절(Retry Storm, Unbounded Autonomous Execution)이다. 이 파일은 원형 설명으로 남긴다.

## 본문

### 증상
- `while not done: result = llm.run(prompt)` 같은 단순 루프
- 같은 에러가 5회, 10회 반복돼도 모델이 같은 답을 시도
- 실패 정보가 다음 시도에 누적되지 않음
- 권한·평가·관측 인프라 없음
- "모델만 좋아지면 다 해결된다"는 기대

### 왜 안 되는가
- LLM은 상태가 없음 — 같은 컨텍스트에서 같은 입력이면 비슷한 결과
- "loop"만 있고 "learning"이 없으면 비효율 무한 반복
- 실패가 audit trail에 안 남으면 사람도 디버깅 불가능

### 좋은 하네스의 대척점

| Loop and a dream | 좋은 하네스 |
|------------------|------------|
| while 루프에 LLM만 | plan-act-observe + 평가 게이트 |
| 같은 실패 반복 | 학습이 AGENTS.md/Skill로 굳어짐 |
| 권한 무제한 | deny-first, ask 모드 |
| self-eval만 | Generator/Evaluator 분리 |
| 무관측 | logging, trace, audit trail |
| 모델 의존 | 시스템적 회복 메커니즘 |

### 교정 절차
1. **실패 학습 저장**: 반복 실패 → CLAUDE.md/Memory/Skill에 정리
2. **평가 단계 분리**: 결과 검증을 별도 에이전트로
3. **관측 인프라**: 로깅·statusline·hook으로 진행 가시화
4. **권한 deny-first**: 처음 보는 도구는 ask, 검증 후 allow
5. **회복 메커니즘**: 파괴적 작업 전 snapshot, 실패 시 revert

### "모델만 업그레이드하면 된다"와 "하네스가 전부다"는 둘 다 과장이다
- 2026-05판은 "모델 commodity 시대, 하네스가 진짜 IP"라고 적었다. 이후 근거는 더 조건부다. 같은 모델에서 production 하네스 3종을 바꿔도 결과는 재실행만큼만 뒤집혔고, 크게 달라진 것은 토큰·비용이었다 [R4:C-01·C-02, arXiv 2610.04433, preprint. ICLR 2027 표기는 OpenReview상 제출 상태]
- 하네스 효과는 특정 모델×하네스 쌍에서만 나타나고 방향도 바뀐다 [R4:C-03]
- 그래도 이 안티패턴의 요점은 유효하다. 루프에 종료 조건·실패 기록·권한 경계·관측이 없으면 모델이 좋아져도 같은 실패를 반복하고, 그 비용은 하네스가 키운다

## 관련 자료
- [[harness-concept]] — 좋은 하네스 vs 나쁜 하네스
- [[generator-evaluator-separation]] — 평가 분리
- [[memory]] — 학습 저장 자리
- [[rule-over-enforcement]] — 반대편 안티 패턴
- [[loop-engineering]] — 루프 설계 정본
- [[orchestration-failure-family]] — 무제한 자율 실행·재시도 폭주

## 출처
- arXiv 2610.04433 "What Does a Harness Buy? Tokens, Mostly" (preprint, 연구 claim R4:C-01~C-03, 검증 V-R4 #1~#4)
- 내부 분석 보고서(2026-05-26, 비공개) (섹션 2.4)
- Addy Osmani, "Agent Harness Engineering" — https://addyosmani.com/blog/agent-harness-engineering/ (관련 안티 패턴 논의, 단 "loop and a dream" 정확 표현은 미확인)
- Viv Trivedy "Anatomy of an Agent Harness" — https://x.com/Vtrivedy10/status/2031408954517971368 — harness 정의 출처
