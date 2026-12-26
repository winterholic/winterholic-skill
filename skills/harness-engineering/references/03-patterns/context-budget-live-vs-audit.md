---
name: context-budget-live-vs-audit
topic: 라이브 컨텍스트 잔량 질문은 네이티브 미터로, 설치 감사는 opt-in으로 분리한다
category: 03-patterns
added: 2026-12-27
last_verified: 2026-12-27
volatility: runtime
source: "내부 이식(2026-11-18 이전 SKILL.md 본문, 원 출처 미기록) · Claude Code skills 문서(/context Skills 행, /doctor, /skill-doctor)"
tags: [context, budget, audit, context-command, skill-doctor]
status: partial
revision_note: 2026-12-27 근거 수준을 점검했다. 네이티브 미터와 진단 명령은 공식 문서로 확인한 것만 남기고, 스캔 감사의 5원칙은 내부 운영 규칙으로 표기했다. 정적 추정치가 라이브 사용량이 아니라는 이유를 공식 수명주기로 보강했다.
verification_note: 원 출처와 실측 근거는 CHANGELOG에 없다(R1b:C14). `/context`의 Skills 행(v2.1.196 정정)과 `/doctor` listing 비용 추정은 공식 문서로 확인했다. `/context all` 확장 표기는 이번에 확인하지 못했다(확인 필요). `/skill-doctor` 도입 버전은 문서와 CHANGELOG가 다르다.
---

# 컨텍스트 잔량 질문은 네이티브 미터로

## 핵심 한 줄
"얼마 남았어", "컨텍스트 무거워" 같은 라이브 잔량 질문에는 파일을 스캔하지 말고 런타임의 네이티브 미터를 안내한다. 설치 요소를 뒤지는 감사는 사용자가 명시적으로 요청할 때만 돌린다. 정적 스캔으로 낸 토큰 수는 설정 오버헤드 추정치이지 현재 세션 사용량이 아니기 때문이다.

## 1. 기본 경로: 도구 호출 없이 안내

- Claude Code에서 현재 창 사용량은 `/context`로 본다. Skills 행은 v2.1.196부터 listing 예산을 적용한 뒤 크기를 보여 준다 [Official Doc · code.claude.com/docs/en/skills · R2:D1 · 2026-12-27]. 확장 보기 `/context all`은 확인 필요.
- 스킬별 컨텍스트 비용과 사용 빈도는 `/skill-doctor`, listing 비용 추정과 큰 기여자는 `/doctor`가 보여 준다 [Official Doc · R2:D2]. `/skill-doctor` 도입 버전은 문서(v2.1.252)와 CHANGELOG(2.1.261)가 달라 확인 필요다(V-R2 #11).
- 스킬은 사용자 대신 TUI 슬래시 명령을 칠 수 없다. 그래서 답은 "어떤 명령을 치면 되는지 + 한 줄 설명"이다.
- 감사 요청이 없는 잔량 질문을 감사 요청으로 추론하지 않는다. 추정 스캔으로 네이티브 명령을 대체하지 않는다.

이유: 라이브 사용량에는 대화 이력, 호출된 스킬 본문, 도구 결과가 들어 있고 compaction 뒤에는 일부만 다시 붙는다([[context-reset-vs-compaction]] §3). 설치 파일을 세어서는 이 값을 재구성할 수 없다.

## 2. 스캔 감사는 opt-in 뒤에만 (내부 운영 규칙)

`--audit`이나 "설치 요소 감사" 같은 명시 표현이 있을 때만 돈다. `--verbose`는 상세도만 바꾸고 감사를 켜지 않는다. 범위가 애매하면 대상 하네스·설치 루트를 먼저 묻는다.

읽기 범위 5원칙:
1. 지목된 플러그인·설치 루트와 그 하네스 설정만 본다.
2. 워크스페이스 루트, 홈, 제공자 캐시, 대화 기록, 디버그 로그, 무관한 worktree를 재귀 열거하지 않는다.
3. 도구 수를 세려고 제공자 CLI·MCP·디버그 모드를 띄우지 않는다.
4. 컴포넌트 종류당 50항목까지만 나열하고 나머지는 요약한다.
5. 임시 로그를 쓰거나 설정 내용을 리포트에 복사하지 않는다.

이 5원칙과 50항목 상한은 근거 실험이 없는 내부 규칙이다. 목적은 비밀 노출과 불필요한 비용을 막는 것이다.

## 3. 결과 표기

감사로 낸 토큰 수는 "정적 설정 오버헤드 추정"이라고 적는다. 제공자가 보고한 값, 현재 값, 정확한 값, 실현된 절감이라고 주장하지 않는다. 현행 사용량은 다시 네이티브 명령으로 돌려보낸다. 하네스 간 실제 비용은 프록시 계측이나 eval의 비용 필드로 잰다([[harness-cost-measurement]]).

## 적용하지 말아야 할 조건

- 네이티브 미터가 없는 런타임에서는 1절을 그대로 쓸 수 없다. 그 경우 미터가 없다는 사실과 추정 방법의 한계를 함께 밝힌다. 런타임별 기능은 [[capability-matrix]].
- 사용자가 설치 감사를 명시했는데 잔량 안내로 돌리지 않는다.

## 관련 자료
- [[skills]] — listing 예산과 진단 명령
- [[tool-definition-cost-and-on-demand-loading]] — 도구 정의 비용
- [[harness-cost-measurement]] — 실제 비용 계측
- [[context-engineering]] — 컨텍스트 영역 hub

## 출처
- https://code.claude.com/docs/en/skills (2026-12-27, docs-page 원문 대조: V-R2)
- 연구 claim 표(저장소 evidence/harness-engineering-20261227/research/): R1b C14, R2 D1·D2
- 내부 이식분: 2026-11-18 이전 SKILL.md 본문(원 출처 미기록)
