---
name: product-layer-silent-regression
topic: 하네스는 제품 레이어에서 조용히 망가진다 — 2026년 3~4월 Claude Code 품질 회귀 사태
category: 04-anti-patterns
added: 2026-07-07
source: https://www.anthropic.com/engineering/april-23-postmortem (원문, WebFetch 직접 확인 2026-07-07) · https://www.buildthisnow.com/blog/models/claude-code-quality-regression-2026 (AMD 수치 등 2차)
tags: [regression, product-layer, thinking-budget, postmortem, safe-mode, 2026-04]
status: revised-2026-07-07
revision_note: 초판(같은 날 오전, 2차 출처 의존)을 포스트모템 원문 직접 확인으로 갱신. 확정된 것 — 3% 하락은 "Opus 4.6 and 4.7"(초판의 모델명 상이 문제 해소), 3건 날짜·수정일 전부 원문 일치. 원문에 없는 것으로 확정 — AMD read-to-edit·일 비용·BridgeBench 수치는 포스트모템에 부재, 전부 3rd-party 출처(그 부분만 계속 단일 출처 취급). "≤25 words" 정확 문구도 3rd-party 경유.
verification_note: AMD 6,852세션·read-to-edit 6.6→2.0·BridgeBench 83.3→68.3%는 복수 커뮤니티 출처 교차 확인, "일 비용 $12→$1,504"는 buildthisnow 단일 출처 — 이 수치들은 Anthropic 원문에 없음.
---

# 제품 레이어의 조용한 회귀 — 2026-03~04 사태

## 핵심 한 줄
사용자의 프롬프트·CLAUDE.md·스킬이 하나도 안 바뀌어도 **제품 레이어 설정 변경(thinking budget 기본값·시스템 프롬프트 주입·캐싱 버그)으로 하네스 전체가 6주간 조용히 망가진 실사례**. "내 하네스가 갑자기 멍청해졌다"는 호소의 원인이 사용자 셋업이 아닐 수 있다 — 자문 시 반드시 고려할 반례.

## 사건 요약 (교차 확인된 부분)

2026년 3~4월, 무관한 변경 3건이 약 4주 안에 겹침 (전부 포스트모템 원문 확인):
1. **default reasoning effort `high`→`medium` 하향** (3/4, 4/7 원복) — Sonnet 4.6·Opus 4.6 영향
2. **thinking history 삭제 버그** — idle 세션당 1회 의도가 매 턴 실행 (3/26, 4/10 수정) — Sonnet 4.6·Opus 4.6 영향
3. **verbosity 감소 시스템 프롬프트 주입** (4/16, 4/20 원복) — Sonnet 4.6·Opus 4.6·Opus 4.7 영향, ablation eval에서 "3% drop for both Opus 4.6 and 4.7"

"All three issues have now been resolved as of April 20 (v2.1.116)" + 4/23 포스트모템 발행.

**감지가 늦은 이유** (원문 verbatim): "they were challenging to distinguish from normal variation in user feedback at first, and neither our internal usage nor evals initially reproduced the issues" — 내부 사용도 eval도 처음엔 재현 못함.

**커뮤니티 관측 피해** (⚠ 포스트모템 원문에 없음 — 3rd-party): AMD Stella Laurenzo의 6,852세션·234,760 툴콜 분석에서 read-to-edit 비율 6.6→2.0, BridgeBench(NS3.AI) Opus 4.6 정확도 83.3%→68.3%·순위 #2→#10 (복수 커뮤니티 출처 교차). 일 비용 ~$12→~$1,504는 단일 출처 (확인 필요).

## 자문에의 함의 (이 안티패턴의 교훈)

1. **"셋업이 약해졌다" 진단 전에 제품 레이어부터 배제하라.** 사용자 하네스 점검("지금 셋업 어디가 약해")에서 최근 CLI 버전·모델 기본값 변경 여부를 1차 확인 항목으로. `--safe-mode`(2026-06 신설, [[../01-fundamentals/2026-06-claude-code-updates]])로 커스터마이징 전체를 끄고 재현되면 제품 레이어 문제.
2. **하네스 성능은 하네스 파일만의 함수가 아니다** — thinking budget·주입 프롬프트·캐싱은 사용자 파일 밖 변수. 벤치마크 없이 "스킬 고쳤더니 좋아졌다/나빠졌다"를 단정하는 것 자체가 오염된 실험일 수 있음.
3. **verbosity 강제가 코딩 품질을 3% 떨어뜨렸다는 Anthropic 자체 ablation** — 출력 길이 제약이 공짜가 아니라는 공식 측정. 사용자 셋업의 "답변 간결히" 계열 룰과 품질의 트레이드오프를 논할 때 참고.
4. **"내부 사용도 eval도 재현 못했다"는 공식 인정** — 하네스 회귀는 표준 eval 슬라이스 밖에서 발생 가능. 사용자 자신의 대표 워크로드 기반 스모크(고정 태스크 재실행)가 유일한 조기 감지선이라는 논거.

## 관련 자료
- 원문 발췌: [[../99-sources/claude-code-postmortem-anthropic-2026-07-07]]
- [[../01-fundamentals/2026-06-claude-code-updates]] (`--safe-mode`) · [[hook-noise]] (하네스 신호 오염의 내부 버전 — 이 자료는 외부/제품 버전) · [[../07-llm-theory/harness-academic-literature-2026]] (§2 Binding Constraint Thesis — 같은 문제의식의 학술판)
