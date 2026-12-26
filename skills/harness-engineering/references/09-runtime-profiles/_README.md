---
name: _README
topic: 09-runtime-profiles 폴더의 범위, 런타임 프로파일 템플릿, 버전 기준과 갱신 트리거
category: 09-runtime-profiles
added: 2026-12-27
last_verified: 2026-12-27
volatility: runtime
source: 내부 설계 (차세대 고도화 2026-12-27), 각 런타임 공식 문서와 changelog
tags: [runtime-profile, template, version-pinning, update-trigger, navigation]
status: active
---

# 09-runtime-profiles: 런타임 기능 프로파일

## 핵심 한 줄
Claude Code·Codex·Antigravity 같은 실행 런타임의 기능과 제약(지시 파일 로딩, 스킬 노출, hook 이벤트, 서브에이전트 한도, 메모리, compaction, 권한, 진단 도구)만 버전과 확인일을 붙여 모은다. 모델 행동은 [../08-model-profiles/_README.md](../08-model-profiles/_README.md)로, "그래서 어디에 둘까"는 결정 트리로 간다.

## 왜 모델과 분리하나
같은 Claude 모델이라도 Claude Code에서 도는지, Grok Build나 Copilot에서 도는지에 따라 지시 파일 해석, 스킬 노출 방식, hook 실행 여부가 다르다. 예를 들어 Codex CLI 0.176.0 이후 초기 스킬 목록에는 description이 없고 [R3:C5], Claude Code는 description이 트리거의 핵심 입력이다 [R2:D1]. 같은 AGENTS.md도 Codex는 루트에서 CWD까지 이어붙이고 Copilot은 가장 가까운 파일을 우선한다 [R3:C2·X13]. 그래서 런타임 사실은 모델 서술과 섞지 않는다.

## 범위 규칙
- 넣는다: 공식 문서·CHANGELOG에 있는 기능, 한도 값, 설정 키, 기본값, 도입 버전.
- 넣지 않는다: 모델의 행동 경향, 사용자 하네스 권고. 권고가 필요하면 한 줄로 결정 트리에 링크한다.
- 로컬 설치본보다 높은 버전의 항목은 "문서상 존재, 로컬 미확인"으로 표기한다.
- 두 1차 출처가 충돌하면(예: docs의 도입 버전과 CHANGELOG의 도입 버전) 둘 다 적고 `확인 필요`로 둔다.

## 프로파일 목록
| 파일 | 대상 | 기준 |
|---|---|---|
| [[claude-code]] | Claude Code | 로컬 v2.1.352, 문서·CHANGELOG는 v2.1.358(2026-12-24)까지 |
| [[codex]] | OpenAI Codex CLI·App·IDE | learn.chatgpt.com 문서, CLI 0.176.0 이후 |
| [[antigravity]] | Google Antigravity App·CLI | 2026-10-16 기록 이후 변경점, CLI 1.5.x |
| [[other-runtimes]] | Grok Build(구 Cursor), GitHub Copilot, OpenCode, Gemini CLI | 각 공식 문서 2026-12-27 |
| [[capability-matrix]] | 위 런타임 비교표 | 셀마다 근거 ID |

## 프로파일 템플릿
`_TEMPLATE.md` frontmatter에 `volatility: runtime`을 쓰고, 본문은 아래 순서를 따른다. 해당 기능이 없으면 "미지원" 또는 "미확인"을 명시한다.

```
# <런타임명> 런타임 프로파일
## 핵심 한 줄
## 기준 버전과 확인 범위
## 지시 파일 로딩
## 스킬
## hooks
## 서브에이전트·병렬
## 메모리
## 컨텍스트·compaction
## 권한·샌드박스
## 측정·진단 도구
## 이식성 주의
## 기존 코퍼스 정정
## 관련 자료
## 출처
```

## 갱신 트리거와 추적 방법
| 런타임 | 추적할 곳 | 메모 |
|---|---|---|
| Claude Code | GitHub CHANGELOG 원문 + Releases API의 `published_at` | 주간 whats-new 다이제스트는 Week 37 이후 발행되지 않는다(Week 38-52 404). CHANGELOG 기준으로 추적한다 [R2:D21] |
| Codex | learn.chatgpt.com/docs 의 whats-new | 문서가 developers.openai.com/codex 에서 이전됐다 [R3:C1] |
| Antigravity | antigravity.google/changelog | App과 CLI 버전 번호가 따로다 [R3:X4·X5] |
| Grok Build·Copilot·OpenCode | 각 공식 문서 | 리브랜드·리다이렉트를 확인한다 [R3:X8] |

트리거: 런타임 메이저 기능 추가, 한도 값 변경, 기본값 변경, 지시 파일·스킬 경로 변경, 기능 deprecated. 바뀐 항목만 제자리 개정하고 `revision_note`를 남긴다. 날짜별 다이제스트를 새로 만들지 않는다. 다이제스트는 시점 기록일 뿐이고 현재 상태는 이 폴더가 맡는다.

## 관련 자료
- [../08-model-profiles/_README.md](../08-model-profiles/_README.md) — 모델 행동 프로파일
- [[harness-portability]] — 여러 런타임 이식 hub
- [[cross-harness-portability-and-steering]] — 이식 판정 결정 트리

## 출처
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md (2026-12-27, 원문)
- https://learn.chatgpt.com/docs/ (R3, V-R3 원문 대조)
- https://antigravity.google/changelog/ (R3:X4·X5, V-R3#13)
- 연구 산출물: `evidence/harness-engineering-20261227/research/R2-anthropic.md`, `R3-openai-cross.md`, `V-R2.md`, `V-R3.md`
