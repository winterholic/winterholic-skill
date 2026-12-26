# harness-engineering 평가

문서 점수(skills-estimate)와 실제 동작을 분리해서 잰다. 여기 있는 것은 실제 동작 평가다.

## 무엇을 재나

| 영역 | 데이터 | 채점 | 실행기 |
|---|---|---|---|
| 라우팅(발동) | `routing/cases.jsonl` 38문항: dev 28, holdout 10(오염, 아래 참고). `routing/holdout2.jsonl` 16문항: description을 보지 않은 독립 작성자가 만든 새 holdout. 한국어·영어, 명시·암묵·짧은 질의, 인접 스킬 경계, 무관 질의 | `tool_used: Skill` grader. 발동해야 할 문항은 1회 이상, 아닌 문항은 0회 | `run_routing_eval.py` |
| 의사결정 품질 | `decision-quality/d01..d10`(dev), `x01..x04`(holdout) | LLM 판정자 rubric. 특정 문구가 아니라 판단의 실질(조건, 대안, 과잉 설계 회피, 근거 정직성) | `run_decision_eval.py` |
| 근거 기반(grounding) | `decision-quality/g01..g05` | LLM rubric + 핵심 사실 regex | `run_decision_eval.py --only g` |
| 구조·상주 비용 | 스킬 디렉터리 전체 | 링크·도달성·frontmatter·유출, description 길이·SKILL.md 크기 | `../scripts/check_structure.py` |

## 실행

```bash
# 비용이 든다(사용자 자격 증명으로 claude 자식 프로세스 실행). 상한을 건다.
python3 evals/run_routing_eval.py --variant <스킬 디렉터리> --label new --out <작업 디렉터리> --split dev --runs 2 --max-cost-usd 15
python3 evals/run_decision_eval.py --variant <스킬 디렉터리> --label new --out <작업 디렉터리> --split dev --runs 2 --max-cost-usd 25
python3 scripts/check_structure.py . --json <out.json>
```

비교 실험군: A 스킬 없음(`run_decision_eval`의 with-without ablation이 자동으로 만든다), B 이전 스킬(git의 이전 커밋을 `--variant`로), C 현재 스킬. 같은 모델·같은 문항·같은 `--runs`로 돌린다.

## 설계상 한계

- `claude plugin eval`은 실행마다 격리된 설정으로 대상 플러그인만 로드한다. 실제 환경의 스킬 목록 경쟁을 흉내 내려고 인접 스킬 10개를 함께 넣지만, 전체 목록(50개 이상)의 경쟁과 listing 예산 탈락은 재현하지 못한다.
- 라우팅 실행은 `max_turns: 3`이다. 턴 상한에 걸린 실행도 grader가 채점했으면 유효로 센다. 발동 판단은 첫 턴에 일어나기 때문이다.
- LLM 판정자는 관대해지기 쉽다. 의사결정 세트는 기준선(스킬 없음)도 대부분 통과하는 천장 효과가 있다. 차이를 보려면 grounding 세트처럼 사실 확인이 필요한 문항이 더 유효하다.
- 표본이 작다(문항당 2회). 한 번의 차이로 개선을 확정하지 않는다. holdout은 description을 고칠 때 보지 않고 마지막에 한 번만 돌린다.
- 2026-12-27 기록: 첫 holdout(h01..h10)은 개정 변형 두 개(v1·v2)에 모두 돌렸고, 개정 description의 증상 어휘가 holdout과 같은 출처에서 나왔다. 그래서 이 세트의 결과는 오염된 것으로 본다. 최종 판정에는 `holdout2.jsonl`을 한 번만 쓴다.
- 의사결정 rubric은 2026-12-27 독립 감사 뒤 문항마다 [필수]와 [가점]을 나눴다. 그 전의 결과(공통 '과반 충족' 규칙)와 그 뒤의 결과는 직접 비교하지 않는다.
- 문항은 이 스킬 작성자가 만들었다. 독립 작성 문항이 아니므로 작성자 편향이 있다.

## 결과 기록

실행 결과 요약은 저장소의 `evidence/harness-engineering-20261227/evals/`에 둔다(스킬 번들 밖). 최신 수치와 해석은 CHANGELOG의 해당 날짜 항목에 적는다.
