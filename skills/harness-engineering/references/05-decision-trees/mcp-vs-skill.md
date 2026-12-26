---
name: mcp-vs-skill
topic: 외부 도구/서비스 통합을 CLI·MCP 서버·Skill 중 무엇으로 만들지
category: 05-decision-trees
added: 2026-05-26
last_verified: 2026-12-27
volatility: runtime
source: https://modelcontextprotocol.io · https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview · code.claude.com skills·CHANGELOG · 연구 R2·R3·R4·R5
tags: [decision-tree, mcp, skill, cli, integration, tool-definition-cost]
status: revised-2026-12-27
revision_note: 2026-12-27 개정. 도구 정의 비용과 Tool Search 축, MCP 서버가 스킬을 제공하는 경로(Claude Code beta, SEP-2640), MCP 2026-07-28 stateless 사양, 도구 축소 이득의 모델 의존성, MCP 도구 파라미터 단위 권한 규칙을 반영했다. 존재하지 않는 plugin-marketplace 링크를 plugins 로 바꾸고 등록 경로 서술의 부정확한 파일명을 지웠다.
verification_note: MCP "USB-C for AI applications" 정의와 Skill progressive disclosure 3-level은 2026-05-26 원문 확인. SEP-2640 사양 본문은 읽지 않았다(2026-11-claude-code-updates 기록 기준, 확인 필요). MCP 서버 제공 스킬은 Claude Code CHANGELOG 기준 beta다.
---

# 결정 트리 — CLI vs MCP vs Skill

## 핵심 한 줄
**MCP = 외부 시스템과의 도구 호출 프로토콜 / Skill = 모델이 읽고 따르는 절차 묶음 / CLI = 이미 있는 셸 도구.** 기본 도구와 기존 CLI로 되면 그쪽이 가장 싸다. MCP는 인증·세션·반복 호출이 필요할 때 쓰고, 도구 정의가 상주 토큰을 먹는다는 비용을 함께 설계한다.

## 본질 차이

| 항목 | MCP 서버 | Skill | CLI(기본 셸) |
|------|----------|-------|-----|
| 위치 | 별도 프로세스 (로컬·원격) | `~/.claude/skills/` 등 | 시스템에 설치된 명령 |
| 실행 | 외부 프로세스가 도구 호출 받음 | 컨텍스트에 SKILL.md 로드 | Bash 도구로 실행 |
| 발견 | `claude mcp add` 또는 설정 파일 등록(경로는 [[mcp]]) | description 트리거(Codex CLI ≥0.176은 이름·위치만) | 모델의 사전 지식, `--help` |
| 적합 | 인증·토큰 관리, 구조화된 입출력, 다중 턴 반복 호출 | 절차·체크리스트·결정 트리·템플릿 | gh·git·jq처럼 성숙한 CLI가 있는 작업 |
| 상주 비용 | 도구 정의 전체(지연 로딩 안 하면) | 목록 항목만, 본문은 발동 시 | 거의 없음 |
| 권한 | 도구 단위, 파라미터 단위 deny/ask 규칙 가능(Claude Code v2.1.352) | 호출 시 일반 tool 권한 | Bash 권한 규칙 |

## 결정 트리

```
1. 외부 시스템(DB·API·SaaS)을 호출해야 하는가?
   ├─ NO  → Skill (절차·결정·템플릿)
   └─ YES → 2번

2. 기본 도구(Bash, WebFetch, Read)와 기존 CLI로 해결 가능한가?
   ├─ YES → CLI + Skill에 절차만. MCP는 과잉
   │        예: gh CLI로 PR 다루기
   └─ NO  → 3번 (네이티브 인증·세션·구조화된 응답 필요)

3. 반복적이고 다중 턴으로 호출되는가?
   ├─ NO  → 일회성이면 스크립트 한 번 + 사용자 직접 실행
   └─ YES → MCP 서버. 그리고 4번

4. 도구가 많아 정의가 상주 토큰을 크게 먹는가?
   └─ YES → Tool Search(defer_loading)로 지연 로딩, 자주 쓰는 도구만 상시 로드,
            또는 코드 실행형(여러 호출을 코드 한 번으로)
```

## 2026-12 기준 달라진 점

- **도구 정의 비용이 1급 결정 변수가 됐다.** MCP 서버를 연결할수록 요청 전에 도구 정의만으로 컨텍스트가 찬다. Anthropic API와 Claude Code(`ToolSearch`), OpenAI Responses API 모두 지연 로딩을 제공한다 [공식 문서 · R2:D19, R3:D4]. 세부는 [[tool-definition-cost-and-on-demand-loading]].
- **도구 축소 이득은 모델 의존적이다.** bash를 잘 쓰는 모델은 bash 중심이 더 싸고 때로 더 정확했고, 약한 모델에는 미리 정의한 typed tool이 도움이 됐다 [preprint, 태스크당 1회 실행 · 2609.20804, R4:C-08]. 업계 데모에서도 강한 모델만 Bash 한 번에 여러 명령을 묶어 토큰이 줄었다 [R5-03]. 모델을 바꾸면 같은 과제로 다시 잰다.
- **스킬과 MCP의 경계가 흐려졌다.** Claude Code는 MCP 서버가 제공하는 스킬을 beta로 지원한다(`server:skill`, v2.1.332) [공식 CHANGELOG · R2:D5]. MCP 쪽에는 SEP-2640 Skills Extension이 Final로 기록돼 있다(사양 본문 미확인) [[2026-11-claude-code-updates]]. 절차는 Skill, 접근은 MCP라는 경계는 여전히 유효하지만, 배포 경로로 MCP를 쓸 수 있다.
- **MCP 사양이 stateless 코어로 바뀌었다(2026-07-28).** 세션 전제를 둔 서버 설계 조언 일부가 무효다 [[mcp-spec-2026-07-28]].
- **Code Mode(experimental)**: Claude가 JS로 여러 도구 호출을 한 번에 묶는다 [공식 문서 · R2:D20]. 중간 결과가 컨텍스트를 두 번 지나는 비용을 줄이는 방향이다.

## 함께 쓰는 패턴

MCP와 Skill은 **조합 가능**하다.
- MCP가 외부 시스템 도구를 제공한다.
- Skill이 그 도구를 언제·어떻게 쓸지 안내한다.

## 본 사용자 셋업 사례 (2026-05-26 기록)

| 통합 | 방식 | 이유 |
|------|------|------|
| Obsidian Vault | MCP | 파일 다수, 인증 없음, 자주 호출 |
| GitHub | gh CLI + Skill | 기본 도구로 충분 |
| Notion | MCP | 외부 API + 인증 |

## 안티 패턴

- **CLI로 충분한데 MCP 만들기**: 유지보수와 상주 토큰 비용이 늘어난다.
- **MCP 서버를 연결만 해 두고 지연 로딩 안 하기**: 쓰지 않는 도구 정의가 매 요청 컨텍스트를 먹는다.
- **MCP 도구를 워크플로 없이 던지기**: 언제 어떤 도구를 쓸지 모른다. Skill로 절차를 묶는다.
- **Skill에 외부 API 호출 코드 직접 박기**: 인증·재시도·세션 관리가 안 된다. MCP나 CLI가 맞다.

## 관련 자료
- [[harness-decision-framework]] — Q3(Skill vs Tool), Q4(CLI·MCP·API)
- [[tool-definition-cost-and-on-demand-loading]] — 도구 정의 비용과 지연 로딩
- [[skill-vs-hook-vs-claude-md]] — 조향 수단 선택
- [[plugins]] — Plugin은 MCP+Skill+hook 묶음 배포 단위
- [[tool-engineering]] — 도구 설계 영역 hub

## 출처
- **공식 (확인일 2026-05-26)**:
  - https://modelcontextprotocol.io/ — MCP "USB-C for AI applications"
  - https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview — Skill 3-level progressive disclosure
  - https://code.claude.com/docs/en/skills — Claude Code Skills
- **공식 (확인일 2026-12-27, 연구 R2·R3 원문 대조)**:
  - https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool · https://developers.openai.com/api/docs/guides/tools-tool-search.md
  - https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md (v2.1.332 MCP 서버 제공 스킬, v2.1.352 MCP 파라미터 권한 규칙)
  - https://code.claude.com/docs/en/code-mode
- arXiv 2609.20804 (preprint, V-R4 대조 범위 밖, R4 본문 읽음)
