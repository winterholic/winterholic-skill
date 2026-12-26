---
name: living-docs-governance
topic: 장기 프로젝트 문서를 Constitution·Map·Status·History 4역할로 나누고 사실당 단일 소유자를 둔다
category: 03-patterns
added: 2026-12-27
last_verified: 2026-12-27
volatility: principle
source: "내부 이식(2026-11-18 이전 SKILL.md 본문, 원 출처 미기록) · OpenAI Harness engineering 글 · Augment AGENTS.md 글 · arXiv 2606.09090(preprint)"
tags: [docs, governance, environment, repository, agents-md, stale-docs]
status: partial
revision_note: 2026-12-27 근거 수준을 점검했다. 4역할 틀 자체의 출처는 미발견이지만, "짧은 진입 문서 + 정본 문서로 링크"와 "참조되지 않은 문서는 발견되지 않는다"는 방향의 업계 사례와 preprint를 붙였다. working-discipline 스킬과의 경계를 적었다.
verification_note: 4역할 이름과 delete-zone 형식은 내부 설계다. 업계 수치는 벤더 자체 eval이고 일부는 단서가 붙는다(V-R5 R5-16).
---

# 장기 문서 거버넌스 4역할

## 핵심 한 줄
장기 프로젝트는 문서층부터 썩는다. 기존 문서에 겹치지 않는 4역할(Constitution·Map·Status·History)을 주고, **사실 하나에 소유 문서 하나**만 두며, 하네스 진입 파일은 짧게 두고 정본으로 링크한다. 역할이 중요하지 파일명은 중요하지 않다.

## 1. 왜 필요한가 — 근거

- 저장소 356개 표본의 23.0%에서 CLAUDE.md·AGENTS.md·.cursorrules가 이미 없는 코드를 참조했다 [Preprint · arXiv 2606.09090 · R4:C-33, abstract·예비 증거].
- OpenAI Codex 팀은 거대한 단일 AGENTS.md가 실패해 약 100줄 목차형으로 바꾸고 `docs/`를 system of record로 썼다 [Industry Case(벤더 자사) · R5:R5-12].
- Augment 내부 eval에서 AGENTS.md는 대부분 하네스가 발견했고, 거기서 참조된 문서는 90% 넘게 발견됐지만 참조 없는 `_docs/`는 10% 미만이었다 [Industry Case(벤더 내부 eval) · R5:R5-16, one-shot 한정·V-R5 단서]. 정본은 진입 문서에서 링크돼야 읽힌다.

## 2. 4역할

| 역할 | 한 가지 일 | 채울 수 있는 기존 소스 | 되면 안 되는 것 |
|---|---|---|---|
| Constitution | 에이전트·기여자가 지킬 규칙 + 정본 링크 | 하네스 지시, 기여 가이드, 정책 | 라이브 상태, 장문 설명, 정책 복제 |
| Map | 무엇이 어디에, 소유권, 다음에 볼 곳 | 아키텍처 개요, 코드맵, 문서 인덱스 | 건강 대시보드, 이벤트 원장 |
| Status | 현재 건강, 차단, 임계, delete-zone | 로드맵, 상태, 유지 대시보드 | 구조 참조, 역사 서술 |
| History | 오래 갈 결정, 의도적 제거, 교체, 중대 인시던트 | ADR 인덱스, 결정 로그, 체인지로그 | 커밋마다 복제, Git 역사 복제 |

예: "auth가 어디야"는 Map, "auth 마이그레이션 막혔어"는 Status, "레거시 auth를 왜 지웠어"는 History다. 다른 파일은 복사하지 말고 소유 문서에 링크한다.

## 3. 하네스 배선

- 하네스 파일(CLAUDE.md·AGENTS.md)은 짧게 두고 Map·Status·최근 History에 이정표를 단다.
- "자동으로 읽힌다"고 주장하지 않는다. 실제 하네스 지시나 수명주기 hook이 있어야 자동이다. 없으면 진입 시 읽기 순서를 적는다: Map → Status(차단·delete-zone) → 관련 최근 History만.
- 문서 주장은 코드·테스트·설정·Git으로 검증한다. 기계 검사 결과가 문서와 다르면 기계를 믿고 불일치를 기록한다.
- Claude Code에서 compaction 뒤 디스크에서 다시 읽히는 것은 루트 CLAUDE.md와 unscoped rules다 [Official Doc · R2:D13]. 반드시 남아야 하는 짧은 규칙은 Constitution 쪽에 둔다.

## 4. delete-zone

Status에 둔다. 경로·개념, 제거 사유, 대체재, 다시 만들 수 있는 조건을 적는다.

| 경로 | 제거 사유 | 대체 | 재생성 조건 |
|---|---|---|---|
| `legacy_parser.py` | 중복 파서 | `src/parser/` | 승인된 ADR을 거칠 때만 |

지운 것이 다시 살아나는 문제를 막는다.

## 5. 경계

- 이 문서는 하네스 차원의 문서 **역할 설계**를 다룬다. 살아 있는 문서를 고치기 직전의 편집 규율은 working-discipline 스킬 몫이다 [R1b 경계 표].
- 지시 파일이 시간이 지나며 썩는 현상 자체는 [[instruction-file-decay]].

## 적용하지 말아야 할 조건

- 몇 주 안에 끝나는 작은 프로젝트에 4역할 문서를 새로 만들지 않는다. README 하나가 더 싸다.
- 이미 역할이 분명한 문서 체계가 있으면 이름을 바꾸지 말고 역할만 대응시킨다.

## 관련 자료
- [[instruction-file-decay]] — 지시 파일 부패
- [[claude-md]] — 진입 파일 설계
- [[progressive-disclosure]] — 짧은 색인 + 필요 시 본문
- [[environment-engineering]] — 환경 설계 hub

## 출처
- arXiv 2606.09090 (preprint, abstract, 2026-12-27)
- https://openai.com/index/harness-engineering/ (2026-02-11, R5-12 full 요약 경유)
- https://www.augmentcode.com/blog/how-to-write-good-agents-dot-md-files (2026-04-22, 갱신 2026-06-18, V-R5 원문 대조)
- 연구 claim 표(저장소 evidence/harness-engineering-20261227/research/): R1b C14·경계 표, R2 D13, R4 C-33, R5 R5-12·R5-16
- 내부 이식분: 2026-11-18 이전 SKILL.md 본문(원 출처 미기록)
