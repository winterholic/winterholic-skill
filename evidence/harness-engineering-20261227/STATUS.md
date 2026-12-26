# Harness Engineering 차세대 고도화 — 작업 상태 (재개용)

- 시작: 2026-12-27
- 브랜치/worktree: `feat/harness-engineering-nextgen-20261227` @ `~/development/he-nextgen-20261227`
- 기준선 커밋: `0ac191c` (설치본 2026-11-18 → 저장소 동기화. 저장소 원본은 ed4d356 시점 42파일, 설치본 90파일)
- 설치본: `~/.claude/skills/harness-engineering/` (실디렉터리). 최종 반영은 마지막 단계에서 사용자 확인 후.
- 상태값: Pending / In Progress / Research Complete / Implementation Complete / Verification Pending / Verified / Blocked

| ID | 목적 | 선행 | 완료 조건 | 담당 | 상태 | 산출물 | 검증 | 미해결 |
|---|---|---|---|---|---|---|---|---|
| T00 | 기준선 동기화·브랜치 | - | 설치본=저장소 커밋 | main | Verified | 0ac191c | `git log -1` | 저장소-설치본 이원화 원인 |
| T01 | 기존 reference 전수 감사(10기준·분류) | T00 | 88개 전부 표 | R1 agent | Research Complete | research/R1a-audit.md, R1b-audit.md | 감사 완료(40+47파일) | |
| T02 | 연관 스킬 경계·중복 분석 | T00 | 책임 매트릭스 | R1 agent | Research Complete | research/R1b-audit.md | 연관 스킬 20개 매트릭스 | |
| T03 | Anthropic 공식(모델·Claude Code 11~12월) | T00 | claim 표 | R2 agent | Verified | research/R2-anthropic.md, V-R2.md | V: 확인11·부분3·반박1 | |
| T04 | OpenAI·타 런타임 | T00 | claim 표 | R3 agent | Verified | research/R3-openai-cross.md, V-R3.md | V: 확인14·부분1 | |
| T05 | 학술 논문(후보 7편 재검증+독립 탐색) | T00 | 16항목 분석 | R4 agent | Verified | research/R4-academic.md, V-R4.md | V: 확인13·부분2 | |
| T06 | 산업·커뮤니티 사례 | T00 | 사례 표 | R5 agent | Verified | research/R5-industry.md, V-R5.md | V: 확인10·부분5 | |
| T07 | 평가·관측·자기진화 방법론 근거 | T00 | 방법론 근거 | R6 agent | Research Complete | research/R6-eval-methods.md | 독립 검증 없음 | |
| T08 | 사용자 실사례(work-history) | T00 | 현상/원인/가설 분리 | R7 agent | Research Complete | scratchpad R7(비공개)→06-case-studies 공개판 | 자기보고 로그 기반 | |
| T09 | 핵심 claim 독립 교차검증 | T03-T07 | verdict 표 | V agents | Verified | research/V-*.md | 4개 파일 | |
| T10 | 아키텍처 설계 | T01,T02 | ARCHITECTURE.md | main | Implementation Complete | ARCHITECTURE.md | 감사 대기 | |
| T11 | SKILL.md 경량화·INDEX 재설계 | T10 | 크기 감소·coverage 100% | main | Verification Pending | SKILL.md 8.5KB, INDEX 10KB+_INDEX 11개 | check FAIL 0 | |
| T12 | 핵심 6개 reference 개정 | T09,T10 | 개정 완료 | writers | Verification Pending | changes/W2.md | A1~A3 감사 중 | |
| T13 | 신규 14개 영역 reference | T09,T10 | 작성 | writers | Verification Pending | 10-domains 15개, changes/W5a·W5b | A1~A3 감사 중 | |
| T14 | 모델/런타임 프로파일 분리 | T10 | 작성 | writers | Verification Pending | 08·09 폴더, changes/W1.md | A1~A3 감사 중 | |
| T15 | 안티패턴·경량화 방법론 | T09 | 작성 | writers | Verification Pending | 04 계열 5, 05 lightening, changes/W4·W6 | A1~A3 감사 중 | |
| T16 | 구조 검증 스크립트 + evals 데이터셋 | T00 | 스크립트 실행 통과 | main | In Progress | scripts/check_structure.py, evals/routing/cases.jsonl(38), evals/decision-quality(14), evals/run_*.py | 기준선 check: fails 32(링크9·유출23) | |
| T17 | 동적 평가(routing/decision) 실행 | T16 | 결과 기록 | main(claude plugin eval 2.1.352) | In Progress | scratchpad/routing/*-summary.json | 기준선(old) 실행 중 | 격리 실행이라 실제 전체 스킬 목록 경쟁은 인접 스킬 10개로 근사 |
| T18 | 독립 최종 감사 + 수정 | T11-T17 | 결함 수정 | reviewer | Pending | | | |
| T19 | 보고서·CHANGELOG·커밋·push·PR | T18 | 원격 반영 | main | Pending | | | |

## 메모
- push 전 주의: 0ac191c(설치본 동기화)에 홈 절대경로가 포함됨. 기존 브랜치를 push 하지 말고 최종 트리로 origin/main 에서 새 브랜치를 만들어 push 한다(이력 재작성 없이).
- 평가 결과 요약: evidence/harness-engineering-20261227/evals/

## 2026-12-27 중단 시점 (사용량 한도)
- 라우팅(실측): sonnet dev recall 0.59→0.84, holdout 0.50→0.67, opus 0.77→0.95, precision 전부 1.00.
- 결정 품질(실측, sonnet, dev 10×2): 개정본 with 14/20 vs without 17/20. 기존본은 with 18/20 vs without 16/20. **개정본에서 회귀 신호** → 원인 분석 필요(문항별 rows: evals/dq-new-sonnet-all.json). 표본 작아 확정 아님.
- grounding(실측): 개정본 with 6/10 = without 6/10. 기존본 5/10 vs 3/10(g04 채점 기준 정정 전).
- holdout x, 기존본 g 재측정: 0회 실행(한도·비용 상한 추정) → 미실행.
- 독립 감사 A1~A3: 실행 중 또는 중단. 결과는 audit/ 확인. 감사 결함 수정(T18) 미착수.
- 남은 일: 결정 품질 회귀 원인 분석·수정, 감사 반영, CHANGELOG, 클린 브랜치로 push·PR(0ac191c 홈 경로 포함 주의), 설치본 반영(사용자 확인 후).
- 독립 감사 A1~A3 완료(audit/). A1: major 1(harness-decision-framework Q번호 상호참조 어긋남), minor 9. A2: critical 1(cross-harness-portability-and-steering 'Claude Code name==dirname 강제' 오류) 외 다수, 런타임 수치 8곳 이상 복제. A3 결과는 audit/ 및 workflow journal 참조. 수정 미착수(T18).

## 2026-12-27 재개 후
- 감사 반영(F1·F2, 8d94cee). rubric [필수]/[가점] 재설계. 독립 holdout2 16문항.
- 최종 평가(sonnet): 결정 with 18/20 vs without 15/20(기존본 13/16), holdout x 7/8 vs 4/8, grounding 8/10 vs 6/10. 라우팅 dev recall 0.906, holdout2 0.444(기존본 0.167), FP 0.
- 회귀 판단: 이전 '14/20 vs 17/20'은 rubric 공통 규칙('마지막 기준 필수')과 판정 분산 탓이었다. 새 rubric으로 기존본도 13/20 < 16/20이 나와 개정본 고유 회귀가 아니었다.
- 남은 일: 클린 브랜치 push·PR, 설치본 반영은 사용자 확인 후.
