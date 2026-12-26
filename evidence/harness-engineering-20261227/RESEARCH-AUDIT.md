# 연구 감사 보고 (2026-12-27)

결론: 이번 개정에 쓴 외부 주장은 모두 연구 파일의 claim 표로 추적되고, 표본 교차검증에서 존재하지 않는 출처는 0건이었다. 반박 1건과 부분 정정 11건은 정정된 형태로만 스킬에 들어갔다. 독립 감사가 찾은 critical 1건과 major 지적은 같은 날 반영했다.

## 1. 조사 범위와 claim 표

| 파일 | 영역 | claim 표 행 수 |
|---|---|---|
| research/R1a-audit.md, R1b-audit.md | 기존 스킬 86개 문서, 연관 스킬 20개 감사 | (감사, claim 표 아님) |
| research/R2-anthropic.md | Anthropic 공식 문서·블로그·모델 가이드 | 56 |
| research/R3-openai-cross.md | OpenAI·Codex·Antigravity·기타 런타임 | 57 |
| research/R4-academic.md | arXiv 논문(후보 7편 재검증 포함) | 36 |
| research/R5-industry.md | 업계·커뮤니티 사례 | 27 |
| research/R6-eval-methods.md | 평가 방법론·관측 | 38 |

행 수는 표의 claim 행을 센 값이다. 각 claim에는 근거 유형, 확인 범위(docs-page, docs-page(부분), abstract, full-text 등), 신뢰도가 붙어 있다.

## 2. 독립 교차검증 (다른 컨텍스트, 표본 15건 내외)

| 검증 | confirmed | partially | refuted | 대표 정정 |
|---|---|---|---|---|
| V-R2 (Anthropic) | 11 | 3 | 1 | B9 반박, B6 원문 문구 정정, /skill-doctor 도입 버전 docs·CHANGELOG 충돌 병기 |
| V-R3 (OpenAI·교차) | 14 | 1 | 0 | Codex hook 정확히 14개, `.agents/` 미로드는 공식 명시로 강화 |
| V-R4 (학술) | 13 | 2 | 0 | 2610.04433은 ICLR 2027 제출 상태(채택 아님), AHE 수치는 v1부터 존재 |
| V-R5 (업계) | 10 | 5 | 0 | Schmid '90% 삭제'는 비용 맥락, '30+ 금지'는 단일 일화 |

## 3. 기존 지식에서 바로잡은 사실

- Codex AGENTS.md는 nearest-wins가 아니라 루트에서 현재 디렉터리까지 디렉터리당 1개씩 이어붙이고 32KiB에서 멈춘다. nearest-wins는 agents.md 스펙 문구다.
- CLAUDE.md 200줄은 권장이다. 200줄·25KB에서 잘리는 것은 MEMORY.md다.
- Claude Code hook 이벤트는 29개가 아니라 35개(v2.1.352 기준). 수치는 09-runtime-profiles/claude-code.md 한 곳에만 둔다.
- Antigravity workflows는 deprecated지만 동작한다. 10-19 종료 근거는 찾지 못했다.
- 스킬 `name`은 Claude Code·Antigravity 모두 선택이다. name==dirname은 사용자 로컬 검사 규칙이다.
- 'pushy description'은 보편 규칙이 아니다. 경쟁 스킬이 있는 환경에서는 과발동 위험이 있다.

## 4. 독립 감사 (audit/)

| 감사 | 관점 | 결과 | 반영 |
|---|---|---|---|
| A1 fact-claims.md | 핵심 주장 40건 1차 출처 대조 | major 1, minor 9 | 전부 반영(F1·F2) |
| A2 structure-consistency.md | 구조·중복·낡은 서술 | critical 1, major 7, minor 7 | 전부 반영. 런타임 수치는 09 프로파일로 모음 |
| A3 efficacy-safety.md | 철학·안전·평가 무결성 | major 10, minor 9 | 문서 지적은 F1, SKILL.md·평가 지적은 메인에서 반영 |

A3 평가 무결성 지적 처리: 첫 라우팅 holdout(h01..h10)은 오염으로 기록하고 description을 보지 않은 작성자가 holdout2(16문항)를 새로 만들었다. 결정 rubric은 문항별 [필수]/[가점]으로 나눴다.

## 5. 남은 한계

- R6 영역은 독립 교차검증 파일이 없다. 해당 claim은 대부분 abstract 수준이라 문서에서 가설·preprint로 표기했다.
- 표본 교차검증이라 claim 전수 검증은 아니다.
- 사용자 사례(R7)는 공개 저장소라 추상화한 형태만 06-case-studies에 넣었고, 원본은 저장소 밖에 있다. 확인 못 한 원인은 쓰지 않았다.
- '치케' 프로젝트는 로컬에서 찾지 못해 사례에 넣지 않았다.
