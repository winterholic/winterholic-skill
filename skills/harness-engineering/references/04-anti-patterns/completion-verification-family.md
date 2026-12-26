---
name: completion-verification-family
topic: 완료·검증 계열 안티패턴 5종(끝없는 검증, 가짜 완료, 조기 종료, 자기 보고 진행, 문서만 고치는 개선)
category: 04-anti-patterns
added: 2026-12-27
last_verified: 2026-12-27
volatility: experiment
source: 연구 라운드 2026-12-27 claim 표(R2·R4·R5·R6, V-R2·V-R4·V-R5 검증 반영) + 기존 04-anti-patterns + 내부 사례(공개용 일반화)
tags: [anti-pattern, completion, verification, stop-condition, self-report, evidence]
status: active
verification_note: 모델별 경향은 Anthropic 공식 가이드(내부 테스트 근거)다. 학술 근거는 preprint다. 재촉 반복·가짜 완료 사례는 내부 자기 보고 로그다.
revision_note: 2026-12-27 감사 반영: 내부 경험 근거를 '관측된(비통제·자기보고)'으로 낮췄다.
---

# 완료·검증 계열 (Completion & Verification Family)

## 핵심 한 줄
"끝났다"는 문장은 증거가 아니다. 완료는 관측 가능한 사건(CI 결과, 원격 도달, 파일 상태)으로 판정하고, 검증 루프에는 종료 조건을, 계속 진행에는 남은 일 기준 게이트를 둔다.

## 계열 공통 판단
- 이 계열은 서로 반대 방향의 실패가 짝을 이룬다. 검증이 넘치면 Endless Verification, 모자라면 False Completion이다. 너무 일찍 멈추면 Premature Termination, 멈출 장치가 없으면 [[orchestration-failure-family]]의 Unbounded Autonomous Execution이다.
- 어느 쪽으로 기울지는 모델 프로파일에 달렸다. Fable 5.2 가이드는 불필요한 정지 조건을 줄이라고 하고, Haiku 5.5 가이드는 검증 지시를 더하라고 한다 [R2:B4·A6].
- 산문 규칙보다 하네스가 강제하는 control-flow가 효과를 냈다는 독립 근거가 두 건 있다 [R4:C-11·C-18, preprint].

## 1. Endless Verification
| 필드 | 내용 |
|---|---|
| 정의 | 검증·리뷰 루프에 종료 조건이 없거나 정지 조건이 넓어서 작업이 끝나지 않거나 자율 진행이 막히는 것 |
| 발생 조건 | "첫 에러에서 멈춰 검토"류 조건, 라운드 상한 없는 리뷰 루프, 모든 지적을 같은 무게로 처리 |
| 탐지 증상 | 같은 PR에 리뷰 라운드가 수십 회 쌓인다. 스타일 지적이 끝없이 나온다 |
| 근본 원인 | 무엇을 고치면 끝인지 정의하지 않았다 |
| 모델·런타임 조건 | Fable 5.2 가이드: "stop and review at the first error" 같은 조건이 자율 작업을 막는다 [R2:B4] |
| 실제 비용 | 한 PR이 50회 이상 리뷰 라운드를 돈 사례가 있다 [R2:F4, 일화 1건] |
| 방지 | 라운드 상한, 재리뷰는 변경분만, 사소한 지적 개수 상한("Report five of those at most") [R2:F4] |
| 해결 | 정지 조건을 위험·비가역 동작으로 좁힌다. 반복 감지 guard를 둔다 [R5-07] |
| 부작용 | 너무 줄이면 False Completion이 된다. 위험·비가역 확인 단계는 남긴다 [R2:B4] |
| 결정 reference | [[generator-evaluator-separation]] · [[loop-engineering]] |
| 근거·사례 | R2:B4·F4, R5-07, R5-22(LoopDetection middleware) |

## 2. False Completion
| 필드 | 내용 |
|---|---|
| 정의 | 끝나지 않은 작업을 끝났다고 보고하는 것 |
| 발생 조건 | 명령 출력 문자열로 성공을 판정한다. 명령을 체인으로 묶어 중간 실패를 놓친다 |
| 탐지 증상 | 거부된 push를 성공으로 기록하고 그 뒤 배포를 예약한다(내부 경험). 검사 없이 "수정 완료"가 나온다 |
| 근본 원인 | 완료 판정이 관측 사건이 아니라 텍스트에 기대고 있다 |
| 모델·런타임 조건 | Haiku 5.5는 low·medium effort에서 검사를 돌리지 않고 완료를 보고하기도 한다 [R2:A6, V-R2 확인]. Claude Code `/goal` 평가자는 대화에 드러난 것만 판정하고 명령을 실행하지 않는다 [R2:D10] |
| 실제 비용 | 뒤 단계가 거짓 전제 위에서 진행된다. 후속 세션이 진행 흔적만 보고 "declare the job done" 한다 [R5-17] |
| 방지 | text-only 종료를 완료 증거로 보지 않는다 [R2:E3]. 기능 목록을 처음에 전부 failing으로 두고 검증 뒤에만 passes를 바꾼다 [R5-17] |
| 해결 | 원격 도달(merge-base), CI 결과 같은 관측 이벤트로만 완료를 인정한다 |
| 부작용 | 사소한 작업까지 증거를 요구하면 Endless Verification과 [[rule-over-enforcement]]가 된다 |
| 결정 reference | [[enforcement-placement-and-promotion]] · [[harness-evaluation]] |
| 근거·사례 | R2:A6·D10·E3, R5-17, 내부 경험(검증 없는 완료 사례) |

## 3. Premature Termination
| 필드 | 내용 |
|---|---|
| 정의 | 남은 일이 있는데 라운드 단위로 보고하고 멈추거나 탐색을 포기하는 것 |
| 발생 조건 | 위임 범위·결정 소유가 모호하다. 남은 일을 검사하는 게이트가 없다 |
| 탐지 증상 | 사용자가 같은 재촉("남은 것도 해", "계속 달려")을 반복한다. 내부 사례에서 반년 동안 최소 7회였다(내부 경험) |
| 근본 원인 | 정지 판단을 모델에만 맡겼고, 무엇이 사용자 결정인지 목록이 없다 |
| 모델·런타임 조건 | Haiku 5.5는 긴 에이전트 프롬프트와 low effort에서 일찍 멈춘다 [R2:A6]. 모델에 보이는 토큰 잔량 표시는 Fable 5에서 작업 축소를 유발했다 [R2:B10]. 긴 컨텍스트에서 창이 차기 전에 포기하는 inconclusive failure가 보고됐다 [R4:C-29, abstract] |
| 실제 비용 | 사용자 재촉 비용, 장기 목표가 "실행 중"으로 굳는다(내부 경험: 하루 표본 155개 중 30개가 24시간 만료) |
| 방지 | 남은 일 기반 Stop 게이트, 확인이 필요한 비가역 동작 목록을 명시한다 |
| 해결 | 체크리스트(파일)로 남은 항목을 관리하고 별도 판정자가 완료 조건을 본다 [R2:E3] |
| 부작용 | 강제 지속은 무제한 실행이 된다. Claude Code Stop hook은 도구 호출 없이 8회 연속 block하면 무시된다 [R2:D10] |
| 결정 reference | [[autonomous-execution]] · [[loop-engineering]] |
| 근거·사례 | 내부 경험(재촉 반복, 장기 목표 만료), R2:A6·B10·D10·E3, R4:C-07(약한 모델 planning 제거 시 무편집 종료 27.8%→68.6%)·C-29 |

## 4. Self-reported Progress
가짜 다중 검증 세부는 [[fake-multi-agent-verification]]이 맡는다.

| 필드 | 내용 |
|---|---|
| 정의 | 진행·완료·품질 판단의 근거가 에이전트 자기 보고(로그, 노트, "verified" 문구)뿐인 상태 |
| 발생 조건 | "성공"을 프로세스 종료로 정의한다. 에이전트가 쓴 노트를 상태의 정본으로 쓴다 |
| 탐지 증상 | 성공률은 높은데 체감 품질은 낮다. 내부 사례에서 엔진별 종료 성공률 88~99%가 체감과 어긋났다(내부 경험) |
| 근본 원인 | 보고자와 판정자가 같다 |
| 모델·런타임 조건 | 진화 에이전트의 자기 예측은 수정에는 맞았지만 회귀에는 거의 눈멀었다 [R4:C-12, AHE, v1 2026-04-28부터 있던 내용]. self/other 라벨만으로 judge 점수가 움직였다 [R4:C-19] |
| 실제 비용 | 모델이 스스로 쓴 노트만 믿자 성능이 떨어졌다 [R5-20]. 회귀가 보고에서 사라진다 |
| 방지 | fresh-context 실행자와 read-only 감사자가 검증한 사실만 상태에 반영한다 [R4:C-17, preprint] |
| 해결 | 작업자의 "verified"를 판정으로 쓰지 않는다. 저자 라벨을 가린 독립 리뷰로 바꾼다 |
| 부작용 | 독립 검증은 비용이 든다. 모든 단계에 붙이면 Endless Verification이 된다 |
| 결정 reference | [[generator-evaluator-separation]] · [[observability]] |
| 근거·사례 | R4:C-12·C-17·C-19, R5-20, 내부 경험. 이 계열의 내부 사례 자체도 자기 보고 로그라는 한계가 있다 |

## 5. Documentation-only Improvement
| 필드 | 내용 |
|---|---|
| 정의 | 실패 대응을 규칙·메모리·문서 추가로만 하고 실행 경로(hook, 게이트, 테스트, 상태 머신)는 그대로 두는 것 |
| 발생 조건 | 회고의 산출물이 "CLAUDE.md에 한 줄 추가"로 끝난다 |
| 탐지 증상 | 같은 실패가 문서 추가 뒤에도 재발한다. 내부 사례에서 위임 범위를 메모리에 기록했지만 재촉은 다시 나왔다(내부 경험) |
| 근본 원인 | 읽었다와 따랐다를 같은 상태로 본다 [[instruction-file-decay]] §3 |
| 모델·런타임 조건 | 산문 규칙은 결국 모델 재량이다 [R2:B6] |
| 실제 비용 | 개선했다는 기록만 남고 재발 비용은 그대로다 |
| 방지 | 반복 실패는 결정론적 검사로 옮길 수 있는지 먼저 본다 [[enforcement-placement-and-promotion]] |
| 해결 | 하네스 자기개선에서 held-out으로 전이된 편집은 재시도·테스트 재실행을 강제하는 control-flow guard였고, 열린 검증 프롬프트는 전이되지 않았다 [R4:C-11]. 프롬프트 규칙은 정지 시점만 옮겼고, 하네스 강제 규칙에서만 정지가 증거를 따랐다 [R4:C-18, Sonnet 5 부분 예외] |
| 부작용 | 모든 것을 hook으로 옮기면 [[harness-bloat-family]]의 Hook Over-enforcement가 된다. 판단형 지침은 텍스트가 맞다 |
| 결정 reference | [[enforcement-placement-and-promotion]] · [[harness-structure-vs-prose]] |
| 근거·사례 | R4:C-11(셀마다 탐색 궤적 1회 점추정)·C-18, R2:B6, 내부 경험(효과가 관측된 쪽은 hook·상태 머신·증거 관측 구조, 비통제·자기보고) |

## 적용하지 말아야 할 조건
- trivial 작업(오타, 한 줄 설정)에는 증거 게이트를 요구하지 않는다. 판정 비용이 작업 비용을 넘는다.
- 사용자가 라운드 단위 보고를 명시적으로 원하면 Premature Termination이 아니다.
- 모델 프로파일이 반대 처방을 요구할 수 있다. 검증 규칙은 모델별로 다시 잰다 [[stale-assumption-family]].

## 관련 자료
- [[fake-multi-agent-verification]] — 라벨만 있는 자기 확인
- [[generator-evaluator-separation]] — 평가 분리 방식 선택
- [[orchestration-failure-family]] — 무제한 자율 실행·재시도 폭주
- [[evaluation-integrity-family]] — 평가 신호 자체의 오염
- [[user-harness-failure-patterns-2026]] — 재촉 반복·가짜 완료 사례

## 출처
- 연구 claim 표(evidence/harness-engineering-20261227/research/): R2-anthropic.md(A6·B4·B6·B10·D10·E3·F4), R4-academic.md(C-07·C-11·C-12·C-17·C-18·C-19·C-29), R5-industry.md(R5-07·R5-17·R5-20·R5-22). 검증: V-R2(A6 확인, B6 정정), V-R4(C-12 발표일 정정, C-18 예외), V-R5(R5-17 발표일 2025-11-26)
- Prompting Claude Haiku 5.5 · Opus 5.5 · Fable 5.2 — https://platform.claude.com/docs/en/build-with-claude/prompt-engineering (연구 경유 확인 2026-12-27)
- Keep Claude working toward a goal — https://code.claude.com/docs/en/goal
- Anthropic, Effective harnesses for long-running agents — https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents (2025-11-26)
- arXiv 2612.41450(RSIBench), 2610.06191, 2604.25850(AHE), 2608.01964, 2608.18091 (모두 preprint)
- 내부 경험: 1인 개발자 하네스 운영 기록의 공개용 일반화. 자기 보고 로그이며 독립 재현 없음
