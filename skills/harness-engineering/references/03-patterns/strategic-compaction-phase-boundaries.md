---
name: strategic-compaction-phase-boundaries
topic: Phase 경계에서 수동 압축하고 압축 전에 계획을 파일로 쓴다 (context-reset-vs-compaction으로 흡수됨)
category: 03-patterns
added: 2026-12-27
last_verified: 2026-12-27
volatility: runtime
source: "내부 이식 — 2026-11-18 이전 SKILL.md 본문에 출처 기록 없이 들어 있던 절"
tags: [context, compaction, phase-boundary, write-first]
status: superseded
superseded_by: context-reset-vs-compaction
revision_note: 2026-12-27 컨텍스트 전략 결정 체계를 한 파일로 모으면서 단계 경계 표와 쓰기-먼저 원칙을 context-reset-vs-compaction §5로 옮겼다. 같은 지식을 두 곳에 두지 않기 위해 이 파일은 안내만 남긴다.
verification_note: "원 출처와 실측 근거는 여전히 미발견이다. 흡수된 표는 canonical 파일에서도 내부 경험 규칙으로 표기했다. '살아남는 것·사라지는 것' 표는 공식 문서(compaction 뒤 루트 CLAUDE.md·unscoped rules·auto memory 재로드, 최근 수정 파일 경로 최대 5개 전달)로 대체했다."
---

# 압축은 Phase 경계에서 (흡수됨)

## 핵심 한 줄
Phase 경계에서 수동으로 정리하고 정리 전에 계획을 파일로 쓴다. 이 내용은 [[context-reset-vs-compaction]] §5 "단계 전환"으로 옮겨졌다.

## 무엇이 어디로 갔나

| 원래 내용 | 새 위치 |
|---|---|
| Phase 전환별 압축 결정표 | [[context-reset-vs-compaction]] §5 단계 전환 표 |
| 쓰기-먼저 원칙(todo 도구를 믿지 않음) | 같은 절. todo 도구 기본 제공 조건은 공식 문서로 보강 |
| 살아남는 것·사라지는 것 표 | 같은 파일 §3. 공식 재로드 경로와 도구 결과 재첨부 규칙으로 대체 |
| `/compact`에 초점 지시 붙이기 | 같은 절 |

## 근거 수준 메모

- compaction 임계값과 단계 경계의 관계를 다룬 근거는 preprint 수준이다. 1M 모델은 임계값에 둔감했고 400K 모델은 낮은 임계에서 떨어졌다 [Preprint · arXiv 2610.31778 · R4:C-22].
- "자동 압축이 한복판에 터지면 맥락을 잃는다"는 관찰은 Claude Code가 compaction 뒤 최근 수정 파일 경로를 최대 5개만 넘긴다는 공식 사실과 방향이 같다 [Official Doc · CHANGELOG v2.1.345 · R2:D14].

## 관련 자료
- [[context-reset-vs-compaction]] — canonical

## 출처
- 내부 이식분(원 출처 미기록). 보강 근거는 canonical 파일의 출처 절을 따른다.
