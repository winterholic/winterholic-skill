---
name: pretooluse-fact-forcing-gate
topic: 자기평가 질문 대신 사실 수집을 강제하는 PreToolUse 3단계 게이트와 거짓 양성 억제 장치
category: 03-patterns
added: 2026-12-27
last_verified: 2026-12-27
volatility: internal
source: "내부 이식(2026-11-18 이전 SKILL.md 본문, 원 출처 미기록) · 방향이 같은 preprint 근거(arXiv 2612.41450, 2610.06191, 2607.17937)"
tags: [hooks, pretooluse, gate, false-positive, self-assessment, enforcement]
status: partial
revision_note: 2026-12-27 근거 수준을 점검했다. 원문의 "실험 검증됐다"는 근거를 찾지 못해 미발견으로 표기했다. 방향이 같은 외부 근거와, 정지형 게이트가 자율 작업을 막을 수 있다는 공식 경고를 추가했다.
verification_note: "원 출처와 '자기평가에 항상 아니라고 답한다, 실험 검증됐다'의 근거는 미발견이다(R1b:C14). 증거 미발견은 부재를 뜻하지 않는다. 게이트 세부 규칙(크레딧·collapse·민감 경로)은 내부 설계이고 효과 측정이 없다."
---

# PreToolUse 사실 강제 게이트(gateguard)

## 핵심 한 줄
"정책 위반했어?" 같은 자기평가 질문 대신, 편집 전에 "이 모듈을 import하는 파일을 전부 나열해"처럼 **검색으로만 답할 수 있는 사실**을 요구한다. 조사 자체가 맥락을 만든다. 다만 첫 편집을 막는 게이트는 정지 조건이므로 거짓 양성 억제 장치 없이 쓰면 자율 작업을 막는다.

## 1. 주장과 근거 수준

- 원문 주장: "LLM 자가평가는 안 된다. 물으면 답은 항상 '아니'다. 실험 검증됐다." → **근거 미발견.** 출처 실험을 찾지 못했다 [Internal · R1b:C14].
- 방향이 같은 외부 근거(모두 preprint):
  - 검색 에이전트는 실패 소스를 97~100% "쓸모없다"고 판단하면서도 그 판단으로 멈추지 않았고, 하네스가 규칙을 강제했을 때만 증거를 따랐다. Claude Sonnet 5는 부분 예외였다 [Preprint · arXiv 2610.06191 · R4:C-18].
  - 하네스 자기개선에서 held-out으로 전이된 것은 재시도·테스트 재실행을 강제하는 control-flow guard였고, 열린 검증 프롬프트는 전이되지 않았다 [Preprint · arXiv 2612.41450 · R4:C-11].
  - 코드 감사에서 상세한 외부 체크리스트는 10/10, 범용 자기점검은 5/10이었다 [Preprint · arXiv 2607.17937 · R4:C-28, n=10·단독저자·abstract].
- 해석: "자기평가 질문보다 강제된 사실 수집과 구조적 guard가 낫다"는 방향은 지지되지만, "항상 아니라고 답한다"는 전칭은 근거가 없다. 자기선호 자체가 약하다는 결과도 있다([[generator-evaluator-separation]] §3).

## 2. 3단계 게이트

1. **DENY**: 첫 Edit·Write·Bash 시도를 막는다.
2. **FORCE**: 모델에 수집할 사실을 정확히 지시한다.
3. **ALLOW**: 사실 제시 뒤 재시도를 허용한다.

대부분의 게이트는 DENY에서 멈춘다. FORCE가 없으면 모델은 무엇을 해야 통과하는지 모른다. Claude Code PreToolUse hook은 거부 사유를 모델에 돌려줄 수 있어 이 구조를 만들 수 있다. 핸들러 종류는 [[hook-handler-types]].

## 3. 거짓 양성 억제 장치 (내부 설계)

- **prior-search credit.** 현재 사람 턴에서 적격 검색(Glob·Grep·LS·rg·grep·git grep·find·fd·ls·tree 등)이 그 파일을 이미 덮었으면 통과시키고 메모를 단다. `Read`는 크레딧에서 뺀다. Claude Code가 Edit 전에 Read를 요구하므로 Read만으로는 추가 조사를 입증하지 못한다.
- **sibling collapse.** 한 디렉터리에 새 파일을 여럿 만들면 답이 같으므로 첫 건만 막는다. code·test·prose 신규 Write에 한정하고, config·instruction·dot 경로는 제외한다. 같은 사람 턴·같은 디렉터리·같은 종류만 묶는다. Edit·MultiEdit은 묶지 않는다.
- **민감 대상 상시 거부.** `.env`·`.pem`·`.key`·`id_rsa`·`credentials`·`secrets.` 파일명, `auth`·`security`·`secrets`·`payment`·`billing`·`migrations` 경로 세그먼트, `.github/workflows/` 아래는 크레딧·collapse를 무시하고 첫 접근에서 막는다. 심링크를 푼 실제 경로로도 판정하고, 판정 오류(깨진 링크·권한 오류)는 민감으로 취급한다.

검사 순서: 면제 → 서브에이전트(부모 게이트를 이미 통과했다고 보고 통과. 민감·하드링크는 예외) → 세션 기검사 → 민감·하드링크 → 크레딧 → 주석·공백만 바뀐 변경 → collapse → deny.

## 4. 비용과 충돌

- 공식 Fable 5.2 가이드는 "첫 에러에서 멈춰 검토" 같은 정지 조건이 자율 작업을 막을 수 있으니 필요 없는 정지 조건을 좁히라고 한다. 동시에 위험·비가역 행동의 확인 단계는 유지하라고 한다 [Official Doc · R2:B4]. 이 게이트는 정지 조건이므로 민감 대상과 넓은 영향 범위 편집에 좁혀 두는 편이 이 경고와 맞는다.
- 모든 편집에 걸면 왕복 턴과 토큰이 는다. 도입 전후로 거부 횟수와 실제로 바뀐 결정(조사 뒤 편집 대상이 달라진 비율)을 기록해 효과를 잰다. 측정 전까지는 가설이다.

## 적용하지 말아야 할 조건

- 짧은 단일 파일 수정, 오타, 문서 편집에는 쓰지 않는다.
- 무인 장기 실행에서 FORCE 지시 없이 DENY만 거는 게이트는 쓰지 않는다. 같은 거부가 반복되는 루프가 된다. Claude Code Stop hook은 도구 호출 없이 8회 연속 block하면 무시된다는 런타임 상한도 있다 [Official Doc · R2:D10].

## 관련 자료
- [[hooks]] · [[hook-handler-types]] — 구현 수단
- [[enforcement-placement-and-promotion]] — 규칙을 hook으로 올리는 기준
- [[hook-noise]] — 과잉 hook 안티패턴
- [[iron-laws-pattern]] — 산문 규칙과 구조적 강제
- [[generator-evaluator-separation]] — 자기평가 근거의 강도

## 출처
- arXiv 2610.06191, 2612.41450 (preprint, full 주요 절), 2607.17937 (preprint, abstract) — 2026-12-27
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 (2026-12-27, V-R2 원문 대조)
- 연구 claim 표(저장소 evidence/harness-engineering-20261227/research/): R1b C14, R2 B4·D10, R4 C-11·C-18·C-28
- 내부 이식분: 2026-11-18 이전 SKILL.md 본문(원 출처 미기록)
