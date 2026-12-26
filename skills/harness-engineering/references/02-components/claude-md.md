---
name: claude-md
topic: CLAUDE.md — 매 세션 로드되는 지시 파일, 계층·크기 기준·AGENTS.md 읽기·비용 모델
category: 02-components
added: 2026-05-26
last_verified: 2026-12-27
volatility: runtime
source: https://code.claude.com/docs/en/memory (원문 .md 직접 수신, 2026-12-27) · Claude Code CHANGELOG 2.1.277/2.1.283/2.1.309 · https://claude.dev/blog/rethinking-claude-code-best-practices/
tags: [claude-md, agents-md, instruction-file, size, prompt-audit, cost]
status: revised-2026-12-27
revision_note: 200줄은 절단이 아니라 권장임을 명시하고 실제 절단·경고 수치(4MiB, 40,000자, on-demand 150,000자)를 분리했다. AGENTS.md 직접 읽기(v2.1.277), /doctor prompt-audit, 서브에이전트마다 복제되는 비용, 이전 모델용 문구 정리 권고를 추가했다. "캐시로 매 턴 비용 거의 0"이라는 과단순화를 고쳤다. 2026-12-27 감사 반영: 경고·절단 문자 수 한도를 claude-code 한 곳으로 옮기고 권장·경고·절단 구분만 남겼다(A2#6).
---

# CLAUDE.md: 지시 파일 컴포넌트

## 핵심 한 줄
CLAUDE.md는 매 세션 로드되지만 강제 설정이 아니라 컨텍스트다. 파일당 200줄은 "넘으면 잘린다"가 아니라 "넘으면 컨텍스트를 더 쓰고 준수가 떨어질 수 있다"는 권장선이다.

## 1. 계층과 충돌
| 계층 | 위치 | 범위 |
|---|---|---|
| managed policy | 시스템 배포 경로 | 조직 전체 |
| user | `~/.claude/CLAUDE.md` | 내 모든 프로젝트 |
| project | `./CLAUDE.md` 또는 `./.claude/CLAUDE.md` | 저장소 공유 |
| local | `./CLAUDE.local.md` | 이 프로젝트, 나만 |
| 하위 디렉터리 | `<subdir>/CLAUDE.md` | 그 디렉터리 파일을 읽을 때 on-demand |

- 두 지시가 상충하면 Claude가 임의로 하나를 고를 수 있다. CSS식 override가 아니다. 공식 처방은 주기적으로 상충과 낡은 지시를 지우는 것이다 [Official Doc · memory §Write effective instructions · 2026-12-27].
- user rules와 project rules도 어느 쪽이 덮어쓰지 않는다. 둘이 상충하면 어느 것을 따를지 모른다([[rules]]).
- `@path` import는 정리에는 도움이 되지만 컨텍스트 비용은 줄지 않는다. import된 파일이 함께 로드된다.

## 2. 크기: 권장선과 실제 한도를 구분한다
[Official Doc · memory §My CLAUDE.md is too large / §Claude ignores the end · 2026-12-27, R2:D13]

경고·절단의 현행 문자 수 한도는 [[claude-code]] §지시 파일 로딩 한 곳에 둔다. 이 표는 어떤 수치가 권장이고 어떤 것이 실제 절단인지만 가른다.

| 수치 | 성격 | 내용 |
|---|---|---|
| 파일당 200줄 이하 | **권장** | 길수록 컨텍스트를 더 쓰고 준수가 떨어질 수 있다 |
| 4MiB 초과 | 실제 동작 | 그 파일을 건너뛴다 |
| 시작 시 로드 파일 문자 수 한도 | 경고 | `/status` 경고. 합계 한도 경고도 별도로 있다 |
| on-demand 파일 문자 수 한도(창 크기·모델별로 다름) | **실제 절단** | 하위 CLAUDE.md, 하위 rules, path-scoped rules가 대상. 앞부분만 받고 나머지는 Read로 읽으라는 메모가 붙는다. v2.1.309부터 적용 |

루트 CLAUDE.md는 compaction 뒤 디스크에서 다시 읽어 재주입된다. path-scoped rules와 하위 CLAUDE.md는 다시 on-demand로 로드된다. 대화로만 준 지시는 compaction에서 사라질 수 있다.

## 3. AGENTS.md를 읽는 조건
Claude Code는 v2.1.277부터 AGENTS.md를 직접 읽는다 [Official Doc · memory §AGENTS.md · 2026-12-27, R3:X19, V-R3 #15].
- 기본값(`claude-md-or-agents-md`): 작업 디렉터리와 그 위에 `CLAUDE.md`, `.claude/CLAUDE.md`, `CLAUDE.local.md`가 하나도 없을 때만 AGENTS.md를 읽는다. `~/.claude/CLAUDE.md`, managed, `.claude/rules/`는 이 판정에 세지 않는다.
- 함정: 개인용 `CLAUDE.local.md` 하나를 추가하면 그 프로젝트의 AGENTS.md를 더 이상 읽지 않는다. 둘 다 원하면 Project instructions를 `claude-md-and-agents-md`로 둔다. 이 설정은 사용자·managed 설정에서만 읽는다.
- `.agents/` 디렉터리 아래는 읽지 않는다. 다른 런타임의 AGENTS.md 해석(Codex 누적 연결, Copilot nearest 우선)은 [[capability-matrix]]에 있다.

## 4. 비용 모델
- prompt cache 덕에 반복 턴의 단가는 낮아지지만 0은 아니다. 캐시 쓰기, 만료 뒤 재처리, 창 점유는 남는다.
- non-fork 서브에이전트마다 CLAUDE.md 전 계층이 복제된다. 서브에이전트를 많이 쓰면 길이 비용이 곱해진다. `omitClaudeMd`로 뺄 수 있다([[subagent-context-inheritance]]).
- 컨텍스트 창 일부를 상시 차지하므로 길어질수록 다른 자료가 밀린다.

## 5. 무엇을 남기고 무엇을 뺄 것인가
Anthropic Claude Code 팀 블로그(2026-12-16)는 최신 모델에서 빼도 되는 것으로 폴더 구조 설명, 대문자 강조 규칙, 단계 나열, 몇 달 전 실수에 대한 수정, 도구가 검사할 수 있는 것을 든다. 이전 모델처럼 세게 밀어붙이면 오히려 역효과가 날 수 있다고 쓴다. 예로 `IMPORTANT: always use the auth helper`가 원치 않는 곳에서도 helper 사용을 낳았다 [R2:B5]. 효과 수치는 없다. `/doctor`는 코드에서 도출 가능한 내용(디렉터리 구조, 의존성 목록, 아키텍처 개요)을 빼고 함정·이유·기본값과 다른 관례를 남기라고 제안한다.

남길 것: 응답 언어 같은 상시 정책, 코드로 알 수 없는 이유와 함정, 이유와 범위가 붙은 금지. 뺄 것: 코드로 알 수 있는 사실, 특정 경로에서만 필요한 관례(path-scoped rule로), 다단계 절차(스킬로), 반드시 지켜야 하는 금지(hook이나 deny rule로). `never` 같은 절대 문구는 Fable 5.2가 문자 그대로 받는다는 공식 경고가 있다 [R2:B3]. 범위와 이유를 붙여 다시 쓴다.

정기 점검 도구: `/doctor prompt-audit`(CHANGELOG 2.1.283)가 CLAUDE.md, AGENTS.md, rules, 스킬, 서브에이전트에서 이전 모델용 문구, 없는 파일·명령 참조, 파일 간 상충을 찾아 diff로 제안하고 승인 전엔 바꾸지 않는다 [R2:D2, V-R2 #11]. 모델을 바꿀 때 한 번 돌리는 것이 공식 권고 방향이다 [R2:F3]. 경량화 절차는 [[harness-lightening-and-removal]].

## 언제 이 컴포넌트를 쓰지 않는가
- 반드시 지켜야 하는 금지. CLAUDE.md의 never나 always도 결국 모델 재량이다. deny rule, hook, CI로 옮긴다([[enforcement-placement-and-promotion]]).
- 특정 디렉터리나 파일 형식에서만 필요한 관례. path-scoped rule이 더 싸다([[rules]]).
- 작업 의도가 있을 때만 필요한 절차나 도메인 지식. 스킬로 둔다([[skills]]).
- 자주 바뀌는 사실이나 Claude가 학습한 선호. 메모리나 문서가 맞다([[memory]]).
- 코드나 도구로 확인할 수 있는 사실. 적어 두면 낡아서 상충의 원천이 된다([[instruction-file-decay]]).

## 관련 자료
- [[rules]] · [[skills]] · [[memory]] · [[hooks]] · [[subagent-context-inheritance]]
- [[steering-mechanisms-official]] · [[rule-over-enforcement]] · [[instruction-file-decay]] · [[iron-laws-pattern]]
- [[harness-decision-framework]] · [[harness-lightening-and-removal]] · [[capability-matrix]]

## 출처
- How Claude remembers your project, https://code.claude.com/docs/en/memory (원문 .md, 2026-12-27 확인): 계층, 상충, 200줄 권장, 4MiB, 시작 로드 경고·on-demand 절단 한도, AGENTS.md, prompt audit
- Claude Code CHANGELOG 2.1.277(AGENTS.md 지원), 2.1.283(/doctor prompt-audit), 2.1.309(on-demand 절단) (2026-12-27 확인)
- Rethinking Claude Code best practices, https://claude.dev/blog/rethinking-claude-code-best-practices/ (2026-12-16) [R2:B5, B6, F3]
- Prompting Claude Fable 5.2 §Keep caution from piling up [R2:B3]
- 연구 기록: ~/development/he-nextgen-20261227/evidence/harness-engineering-20261227/research/R2-anthropic.md, V-R2.md, R3-openai-cross.md, V-R3.md
