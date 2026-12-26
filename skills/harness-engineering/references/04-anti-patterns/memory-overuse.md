---
name: memory-overuse
topic: 메모리 남용 — 모든 걸 auto memory에 박아넣음
category: 04-anti-patterns
added: 2026-05-26
source: 내부 분석 + awesome-harness-engineering · 사용자 운영 관행
last_verified: 2026-12-27
volatility: runtime
tags: [anti-pattern, memory, context-bloat, persistence]
status: revised-2026-12-27
revision_note: Claude Code 공식 로드 한도(MEMORY.md 앞 200줄 또는 25KB)와 v2.1.348의 "반드시 따를 지시로 제시하지 않음" 변경을 반영했다. 50~150줄 가이드는 내부 관행으로 명시했다. 메모리 규칙의 모델 의존성 근거를 추가하고 오경로 링크를 고쳤다. 2026-12-27 감사 반영: 출처의 개인 홈 경로를 '내부 분석 보고서(2026-05-26, 비공개)' 같은 일반 표기로 바꿨다.
verification_note: 메모리 freshness 명제는 awesome-harness-engineering README verbatim. 200줄/25KB·v2.1.348은 V-R2 #14 원문 확인. F2(Anthropic 메모리 글)는 V-R2 부수 확인에서 HTML 원문 대조, 실험 대상은 Opus 4.7·Opus 5.
---

# 메모리 남용 안티 패턴

## 핵심 한 줄
**모든 사용자 발화·작업 결과를 auto memory에 누적**하면 컨텍스트가 부풀고 stale 정보가 결정을 흐린다. 메모리는 "반복된 학습"만의 자리다.

> **근저 학술 물리**: [[../07-llm-theory/context-rot-length-vs-performance]] — 누적 메모리 = 매 세션 입력 길이↑ + distractor↑. Chroma: *"Even a single distractor reduces performance."* stale 메모리는 의미상 distractor. 메모리 freshness가 품질이라는 명제의 물리적 근거.

## 본문

### 증상
- 일회성 작업 결과까지 메모리에 저장
- 코드 스니펫·파일 경로·도메인 데이터를 메모리에 누적
- 메모리 파일 개수가 50+, 100+로 무제한 증가
- 매 세션 메모리 인덱스 자체가 컨텍스트의 큰 부분 차지
- stale된 피드백(이미 해결된 것)이 계속 주입됨

### 왜 안 되는가
- 메모리는 **매 턴 자동 주입** — 부풀수록 다른 컨텍스트 밀려남
- stale 정보는 잘못된 결정 유도
- 검색·인덱싱 없이 누적만 하면 어느 메모리가 적용될지 예측 불가

### 메모리에 들어갈 것 vs 안 들어갈 것 (재강조)

| 들어감 (반복 학습) | 안 들어감 |
|-------------------|----------|
| 같은 피드백 2회 이상 받음 | 일회성 작업 결과 (→ work-history) |
| 응답 태도 메타 룰 | 코드 스니펫 (→ git) |
| 자주 묻는 컨벤션 | 도메인 지식 (→ Skill) |
| 프로젝트 unrelated 글로벌 룰 | 프로젝트 설정 (→ 프로젝트 CLAUDE.md) |

### 교정
1. **주기적 정리**: 메모리 파일을 분기마다 점검, stale 표시 또는 삭제
2. **인덱스 + 본문 분리**: 한 줄 요약만 인덱스에, 본문은 별도 파일
3. **카테고리 명시**: `feedback_<topic>` 같은 명명으로 그룹화
4. **삭제 가능성 인정**: 학습이 굳어진 메모리는 CLAUDE.md/Skill로 승격 후 삭제

### 공식 런타임 사실 (Claude Code, 2026-12-27)
- 세션 시작 시 `MEMORY.md`는 앞 200줄 또는 25KB만 로드되고, 주제 파일은 필요할 때 읽힌다 [R2:D12·R1b:C08]. 인덱스가 길어지면 뒷부분은 조용히 안 보인다
- v2.1.348부터 "MEMORY.md is no longer presented to Claude as instructions it must follow exactly" [R2:D12, V-R2 #14]. 반드시 지켜야 할 규칙을 메모리에 두면 강제력이 없다. 그런 것은 CLAUDE.md나 hook으로 옮긴다
- Anthropic 메모리 연구 글: 강한 모델에는 메모리가 무엇을 위한 것인지만 말하고 방법은 고정하지 않는 편이 나았고, 약한 모델(Sonnet 4.6)은 지시 보강으로 점수가 약 2배가 됐다. "an incorrect note can be carried into every session" [R2:F2]. 메모리 운영 규칙도 모델 의존적이다 [[stale-assumption-family]]

### 좋은 메모리 사이즈 가이드 (내부 관행, 공식 기준 아님)
- 인덱스(MEMORY.md): 50~150줄 이내. 공식 로드 한도 200줄 안쪽에 여유를 두는 값
- 개별 메모리 파일: 각 30~100줄
- 전체 메모리 파일 수: 두 자리 (수십 개) 수준 유지

### 메모리 vs work-history 혼동
사용자 셋업에서 자주 헷갈리는 경계:
- **메모리**: 사용자 학습 (영구적 선호·룰)
- **work-history**: 일별 작업 일지 (날짜별 파일, 비공개)
- 일회성은 work-history로, 반복 학습은 메모리로

## 관련 자료
- [[memory]] — 메모리 컴포넌트
- [[claude-md]] — 정적 정책 자리
- [[memory-vs-claude-md-vs-skill]] — 어디에 둘지
- [[evaluation-integrity-family]] — 검증 없는 자동 채택(틀린 노트의 전파)

## 출처
- **외부 (확인일 2026-05-26)**:
  - https://github.com/ai-boost/awesome-harness-engineering — "Memory quality is mostly a freshness and invalidation problem — stale, branch-specific memories are often more dangerous than having no memory at all." verbatim
- **공식 (확인일 2026-12-27)**: https://code.claude.com/docs/en/memory (200줄/25KB) · Claude Code CHANGELOG 2.1.348 [R2:D12]
- Anthropic, The components of agent memory — https://www.anthropic.com/research/components-of-agent-memory (2026-11-06) [R2:F2]
- 내부 분석 보고서(2026-05-26, 비공개) (섹션 2.4, 4.3)
