---
name: ttakkari-kb-harness-collection-2026-11-18
topic: 따까리 지식도서관에 수집된 하네스·에이전트 자료 — 위치·문서 ID·수집 한계 (2026-11-18 점검)
category: 99-sources
added: 2026-11-18
source: 내부 지식도서관 운영 집계 (2026-11-18, 읽기 전용 조회, 비공개)
tags: [ttakkari, knowledge-library, collection, sources, extraction-limits]
status: active
revision_note: 2026-12-27 감사 반영: 운영 API 경로와 내부 CLI 경로를 지우고 '내부 지식도서관 운영 집계(비공개)'로 일반화했다.
---

# 따까리 지식도서관 수집본 (하네스 주제)

## 임무 (2026-11-10 실행, 둘 다 `partial`)
- `dd31c7d4-f3be-4b97-94df-ed7420e64054` — 교재·문서 루트: 발견 2,213 / 확보 330 / 적재 310 / 실패 2 / 보류 17 / 중복 6. 검토필요 311, 정밀 대기 275.
- `7ad7178f-b5ab-43bc-9cd4-588f7ee01dbc` — 개별 문서: 56건 중 53 적재, 빈틈 없음.
- 도서관 전체(11/18 조회): 문서 7,702, 구절 309,474, 파이프라인 `degraded` 7,796, 의미 처리 `unverified`, 관계 25. 검색(`harness`)은 82건.

## 이번 갱신에 쓴 문서 (지식도서관 문서 ID)
| 문서 | ID |
|---|---|
| code.claude.com/docs/en/hooks | `bce44acb-bd35-4bf5-948a-ad04151b69c4` |
| code.claude.com/docs/en/skills | `97279870-99eb-479e-ac15-fd1e52847b58` |
| code.claude.com/docs/en/whats-new | `efef9a2d-505c-4a63-b810-38c164a43487` |
| code.claude.com/docs/en/agent-view | `a2344070-390d-4ad0-b860-91a85d208191` |
| code.claude.com/docs/en/sub-agents | `1bfb0d3b-381f-4921-be69-e1d82a8040c8` |
| anthropic.com/research/code-execution-with-mcp | `561b5483-8339-4cdc-a74f-ada330841467` |
| anthropic.com/research/advanced-tool-use | `8205fce7-073b-4d54-a7ad-41e9cb5e6a58` |
| anthropic.com/research/multi-agent-research-system | `87379dd9-64d1-4903-9b23-393fb9b4b61f` |
| modelcontextprotocol.io/community/working-groups/skills-over-mcp | `1cd41ec1-828c-487a-a37a-87b1dd26fb50` |
| anthropic.com/research/harness-design-long-running-apps | `9e76acd3-3b5f-4f49-bda2-3abfbccba232` |
| anthropic.com/research/effective-harnesses-for-long-running-agents | `73c3bfc1-c7f2-4bbe-bac7-3e6477dcb730` |

조회는 내부 CLI로 문서 ID를 넣어 구절 본문을 받는다(비공개).

## 수집본을 근거로 쓸 때의 한계 (이번에 확인)
1. **표가 소실된다.** 본문 추출(trafilatura)이 HTML 표를 떨어뜨려 hooks 문서의 "필드 목록"이 문장 중간에서 끊겨 있다(예: "These fields apply to all hook types:" 뒤에 표가 없음). 필드명·기본값은 원문으로 다시 확인해야 한다.
2. **구절 일부만 반환될 수 있다.** hooks 문서는 `char_count` 156,018 인데 구절 본문을 이어 붙이면 약 57K자였다. 페이지 분할 때문인지 추출 손실인지는 구분하지 못했다(확인 필요).
3. **임무 수집 예산(`mission_page_budget`)으로 빠진 URL이 있다.** Claude Code 개요·Agent SDK 개요, MCP 시작하기·2025-06-18 사양, OpenAI Agents Python 문서 등. 이 스킬이 자주 의존하는 일부 1차 자료가 도서관에 없을 수 있다.
4. **의미 처리 미검증.** 도서관 검색은 되지만 온톨로지(관계)는 거의 비어 있어, "무엇이 충돌하는가" 같은 질의는 아직 못 쓴다.
5. 구절 제목이 같은 줄로 반복되는 추출 잡음이 있다(내용 손실은 아님).

## 쓰는 법
- 외부 1차 자료의 확인 경로로는 쓸 만하나, **수치·필드를 단정하기 전에 원문 대조**를 거친다(스킬의 교수 모드 절차와 동일).
- 빠진 URL 은 후속 수집 임무로 보충하거나 직접 가져온다.
