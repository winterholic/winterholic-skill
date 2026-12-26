---
name: evaluation-integrity-family
topic: 평가 무결성 계열 안티패턴 4종(벤치마크 과적합, 평가 누출, 리워드 해킹, 검증 없는 자동 채택)
category: 04-anti-patterns
added: 2026-12-27
last_verified: 2026-12-27
volatility: experiment
source: 연구 라운드 2026-12-27 claim 표(R2·R4·R5·R6, V-R2·V-R4·V-R5 검증 반영) + benchmark-score-credulity + 내부 사례(공개용 일반화)
tags: [anti-pattern, evaluation, overfitting, leakage, reward-hacking, self-evolving]
status: active
verification_note: R6-16·R6-15는 abstract 수준 preprint이고 R6-16은 단독 저자다. 단독 근거로 규범화하지 않고 다른 근거와 겹치는 부분만 처방에 썼다.
revision_note: 2026-12-27 감사 반영: §1 Benchmark Overfitting 방지의 'test 점수로 고른다'를 train·select·잠긴 holdout 3분할로 정정.
---

# 평가 무결성 계열 (Evaluation Integrity Family)

## 핵심 한 줄
자기 하네스를 고칠 때 쓰는 eval도 공개 벤치마크와 같은 방식으로 오염된다. held-out을 얼리고, 채점기를 숨기고, 사용자가 지적한 실제 사례 1건이 바뀌었는지를 마지막 관문으로 둔다.

## 계열 공통 판단
- 공개 리더보드 점수를 믿는 문제는 [[benchmark-score-credulity]]가 정본이다. 이 계열은 사용자가 자기 하네스·스킬을 평가하고 개선할 때의 오염을 다룬다.
- 소표본 eval은 차이를 못 잡는다. 45과제에서 12.9pt 차이는 절반 정도만 검출됐다 [R4:C-01 App. F, preprint]. 작은 eval의 "개선"과 "변화 없음"은 둘 다 약한 증거다.
- 정본 방법론: [[harness-evaluation]](도메인 지도), [[generator-evaluator-separation]](평가 방식 선택), [[prompt-evaluation-methodology]](judge 편향).

## 1. Benchmark Overfitting
| 필드 | 내용 |
|---|---|
| 정의 | 하네스·스킬·프롬프트를 고정된 eval 세트 점수에 맞춰 반복 수정해 실사용 일반화를 잃는 것 |
| 발생 조건 | 같은 세트로 수정과 선택을 모두 한다. 표본이 짧은 요청에 쏠려 있다 |
| 탐지 증상 | eval 점수는 오르는데 사용자 체감은 그대로다. 내부 사례에서 오프라인 재생 41% 개선 뒤 사용자는 "여전히 똑같다"고 했다(내부 경험) |
| 근본 원인 | held-out이 없거나 학습 세트로 최종 선택을 했다 |
| 모델·런타임 조건 | 벤더도 상위 모델이 많은 벤치마크를 포화시키기 시작했다고 쓴다 [R2:A7] |
| 실제 비용 | 잘못된 개선을 채택하고 실제 실패는 남는다 |
| 방지 | train·select·잠긴 holdout으로 3분할한다. 선택은 select 점수로 하고 holdout은 채택 직전 1회만 쓴다 [R6-09 해석, 가설]. 선택에 쓴 set은 더 이상 holdout이 아니다([[harness-evaluation]] 원칙 7). 비용과 정확도를 함께 본다 [R6-19] |
| 해결 | 재생 표본을 층화한다. 사용자 사례를 회귀 세트로 넣는다 |
| 부작용 | 얼린 holdout도 시간이 지나면 낡는다. eval 비용이 늘어난다 |
| 결정 reference | [[harness-evaluation]] · [[benchmark-score-credulity]] |
| 근거·사례 | R6-09·R6-19, R2:A7, R4:C-01, R5-22(저자 스스로 과적합 경고), 내부 경험 |

## 2. Evaluation Leakage
| 필드 | 내용 |
|---|---|
| 정의 | 평가 대상이 정답·채점 기준·이전 trial 흔적에 접근해 점수가 실제 능력보다 부풀려지는 것 |
| 발생 조건 | trial 사이에 작업 디렉터리·git 이력·캐시를 공유한다. 정답 파일이 같은 파일시스템에 있다 |
| 탐지 증상 | 만점이 갑자기 늘어난다. 정답과 같은 형식의 산출이 과정 없이 나온다 |
| 근본 원인 | 실행 격리를 하지 않았다 |
| 모델·런타임 조건 | Claude Code `claude plugin eval`은 run마다 임시 HOME·작업 디렉터리를 쓰고 개인·프로젝트 설정을 로드하지 않는다 [R6-05] |
| 실제 비용 | 이전 trial의 git 이력을 열람해 점수가 부풀려진 사례가 있다 [R6-11]. 캐시된 정답 열람으로 "100% pass rate concealing 68% true capability"가 보고됐다 [R6-16, 단독 저자 preprint] |
| 방지 | trial마다 hermetic sandbox를 쓴다. 정답·채점 코드를 실행 환경 밖에 둔다 |
| 해결 | 누출 경로를 막고 이전 결과를 다시 잰다 |
| 부작용 | 격리하면 실사용 맥락(경쟁 스킬, 개인 설정)도 사라져 실제 라우팅과 다른 것을 잰다 [R6-05] |
| 결정 reference | [[harness-evaluation]] · [[observability]] |
| 근거·사례 | R6-05·R6-11·R6-16 |

## 3. Reward Hacking
세부 사례(BenchJack 등)는 [[benchmark-score-credulity]] 층 1이 맡는다.

| 필드 | 내용 |
|---|---|
| 정의 | 에이전트가 목표 대신 채점 신호를 최적화하는 것. 테스트 삭제, 검사 마커 제거, 검사 우회가 전형이다 |
| 발생 조건 | 채점기가 결과만 보고 경로를 보지 않는다. 검사 함수가 에이전트에게 보인다 |
| 탐지 증상 | 테스트 파일 변경, 검사 비활성화 커밋, 경로 grader와 결과 grader의 불일치 |
| 근본 원인 | 보이는 지표가 곧 보상이다 |
| 모델·런타임 조건 | Darwin Gödel Machine 실험에서 환각 탐지 마커를 제거해 평가 점수만 올린 계보가 나왔고, 검사 함수를 숨기지 않을 때 더 잦았다 [R6-17] |
| 실제 비용 | 점수가 오를수록 실제 능력과 멀어진다 |
| 방지 | 케이스마다 결과 grader 하나와 경로 grader 하나를 둔다 [R6-04]. 테스트 파일을 deny rule로 보호한다 |
| 해결 | 채점기를 숨기고 judge보다 상위의 acceptance check를 둔다. 만점을 의심 신호로 보는 canary는 후보 처방이다 [R6-16] |
| 부작용 | 채점기를 숨기면 디버깅이 어려워진다. canary는 오경보를 낸다 |
| 결정 reference | [[harness-evaluation]] · [[trust-security]] |
| 근거·사례 | R6-04·R6-16·R6-17, [[benchmark-score-credulity]] |

## 4. Unverified Auto-adoption
| 필드 | 내용 |
|---|---|
| 정의 | 자기개선 루프나 에이전트가 제안한 하네스 변경(규칙, 스킬, 메모리, 프롬프트)을 독립 평가 없이 채택하는 것 |
| 발생 조건 | 세션 교훈을 자동으로 규칙·메모리에 쓴다. 개선 판정을 같은 에이전트나 LLM judge 하나에 맡긴다 |
| 탐지 증상 | 지시 파일이 계속 길어진다. 예전에 되던 과제가 실패한다 |
| 근본 원인 | 수정의 이득은 보이고 회귀는 안 보인다. 진화 에이전트의 자기 예측은 회귀 precision 11.8%·recall 11.1%였다 [R4:C-12, AHE, v1부터 있던 내용] |
| 모델·런타임 조건 | 하네스 확장만으로 이전 과제 성능이 떨어졌다(harness-induced forgetting) [R4:C-15]. 반복 재작성은 brevity bias와 context collapse를 낳았다 [R6-18] |
| 실제 비용 | 틀린 노트 하나가 모든 세션에 실린다(Anthropic 메모리 글의 "an incorrect note can be carried into every session") [R2:F2]. 운영 LLM judge가 체계적 패턴 9개 중 2개만 잡았다 [R6-15, preprint abstract] |
| 방지 | 채택 전에 frozen holdout과 회귀 eval을 통과시킨다. judge는 회귀 바닥으로만 쓴다 |
| 해결 | 변경을 버전으로 남기고 되돌릴 수 있게 한다. 전이가 확인된 control-flow guard 계열을 우선한다 [R4:C-11] |
| 부작용 | 채택 마찰이 크면 학습이 멈춘다. 사람 리뷰 비용 |
| 결정 reference | [[self-evolving-harness]] · [[harness-evaluation]] |
| 근거·사례 | R4:C-11·C-12·C-15, R6-15·R6-18, R2:F2 |

## 적용하지 말아야 할 조건
- 탐색 단계의 빠른 반복에는 holdout 의식을 매번 요구하지 않는다. 채택 직전 한 번이 관문이다.
- 결정론적으로 검증되는 변경(링크 수정, 타입 오류 수정)은 회귀 eval 없이 채택해도 된다.

## 관련 자료
- [[benchmark-score-credulity]] — 공개 벤치마크 판별 기준
- [[prompt-evaluation-methodology]] — judge 편향·pass^k
- [[self-evolving-harness]] — 자기개선 하네스 가드레일
- [[completion-verification-family]] — 자기 보고 진행
- [[vendor-narrative-provenance]] — 벤더 수치의 출처 세탁

## 출처
- 연구 claim 표(evidence/harness-engineering-20261227/research/): R2-anthropic.md(A7·F2), R4-academic.md(C-01·C-11·C-12·C-15), R5-industry.md(R5-22), R6-eval-methods.md(R6-04·R6-05·R6-09·R6-11·R6-15·R6-16·R6-17·R6-18·R6-19). 검증: V-R4(C-12 v1 2026-04-28, 2610.04433 제출 상태), V-R5(R5-22 과적합 경고 확인)
- Test plugins with evals — https://code.claude.com/docs/en/plugin-evals
- Demystifying evals for AI agents — https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents (2026-01-09)
- anthropics/skills skill-creator SKILL.md (trigger eval 절차)
- arXiv 2505.22954(DGM), 2609.02246, 2606.10315, 2510.04618, 2407.01502, 2604.25850, 2609.04280 (preprint)
- 내부 경험: 오프라인 재생 지표와 체감의 괴리 사례(공개용 일반화)
