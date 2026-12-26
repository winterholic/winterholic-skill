---
name: research-methodology
topic: 런타임 독립 연구 방법론 — 근거 유형 분류, claim 단위 추적, 확인 범위, 상충 결과 분석, 최신성 재검증
category: 03-patterns
added: 2026-05-26
last_verified: 2026-12-27
volatility: principle
source: 내부 연구 라운드(2026-05에서 2026-12까지) 교훈 · 2026-12-27 독립 검증 결과(V-R2·V-R3·V-R4·V-R5)
tags: [methodology, evidence, claim-tracking, verification, freshness, source-substitution, conflicting-results]
status: revised-2026-12-27
revision_note: 도구 폴백 절차 중심이던 문서를 런타임 독립 방법론으로 다시 썼다. 근거 유형 11종과 주장 유형별 적합 근거, claim 추적 필드, 확인 범위 등급, 상충 결과 체크리스트, volatility 기반 재검증, 이번 라운드 검증자가 잡은 오류 유형을 넣었다. "Anthropic docs는 WebFetch로 본문이 빈다", Plugin Marketplace 날짜 단정, 구 도메인, "(예정)" 링크를 정정·삭제했다. 2026-12-27 감사 반영: docs-page 정의를 연구 파일 R2·V-R2 기준(원문을 받아 해당 절을 직접 읽음)으로 맞추고, 잘리거나 일부만 읽은 경우를 docs-page(부분)으로 분리했다(A1 F10).
---

# 연구 방법론

## 핵심 한 줄
주장 하나마다 **근거 유형, 확인 범위, 적용 조건(모델·버전·런타임)**을 붙여 추적하고, 주장의 종류에 맞는 근거만 받아들인다. 출처가 막히면 막혔다고 기록한 뒤 대체 사실을 밝히고, 조용히 다른 출처로 바꾸지 않는다.

## 1. 근거 유형 11종

| 유형 | 예 | 강점 | 주의 |
|---|---|---|---|
| Official Doc | 제품 문서, changelog, 모델 가이드 | 기능·한도·설정의 정본 | 개정이 잦다. 확인일 필수 |
| Official Eng Research | 벤더 엔지니어링 블로그 실험 | 내부 실험 맥락 | 자사 측정, 재현 불가 |
| Peer-reviewed | 학회·저널 채택 논문 | 심사 통과 | 채택은 학회 기록으로 확인한다 |
| Preprint | arXiv 등 | 최신 | 심사 전. 단독저자·소규모가 많다 |
| Reproducible Benchmark | 코드·데이터 공개 벤치 | 재실행 가능 | 실사용 성능과 다르다 |
| Independent Replication | 제3자 재현 | 일반화 근거 | 드물다 |
| OSS Implementation | 공개 코드 | 실제 동작 확인 | 버전 고정 필요 |
| Industry Case | 기업 사례·블로그 | 운영 맥락 | 벤더 서사, n이 작다 |
| Community Observation | 포럼·HN·개인 글 | 초기 신호 | 일화. 인기는 정확성이 아니다 |
| Internal Experiment | 이 사용자 환경 실측 | 직접 적용 가능 | 단일 실험, 환경 한정 |
| Hypothesis | 추론·제안 | 다음 실험 설계 | 결론 근거로 쓰지 않는다 |

## 2. 주장 유형별 적합 근거

| 주장 유형 | 1순위 | 받아들이지 않는 것 |
|---|---|---|
| 제품 기능·한도·설정 | Official Doc, changelog | 블로그 요약, 기억 |
| 기능 도입 시점 | changelog 원문, 릴리스 게시 시각 | 문서 개정일 |
| 모델 행동 특성 | 모델별 공식 가이드 + Internal Experiment | 다른 모델 세대 관찰 |
| 모델·하네스 성능 비교 | Independent Replication, 반복 실행이 있는 실험 | 벤더 발표 수치 단독, 단일 실행 |
| 하네스 패턴의 효과 | 통제 비교(with/without), 재현 | 사례 서사 |
| 비용·토큰 | 계측 데이터(프록시 로그, usage) | 추정 환산 |
| 이 사용자 환경 판단 | Internal Experiment | 외부 일반론 단독 |
| 학술적 메커니즘 | Peer-reviewed, Preprint(표기) | 2차 요약 |

## 3. claim 단위 추적 필드

중요한 주장은 문서가 아니라 claim 단위로 적는다. 연구 claim 표의 열이 그대로 표준이다.

`ID · 주장 · 근거유형 · 출처 제목+URL · 발표일 · 확인일 · 적용 모델·버전 · 적용 런타임·버전 · 확인범위 · 신뢰도 · 한계 · 적용할 reference`

- 발표일과 개정일을 따로 적는다. arXiv는 v1 제출일이 발표일이다.
- 모델 특성, 런타임 기능, 사용자 하네스 기능을 한 claim에 섞지 않는다.
- 정정이 생기면 그 claim을 인용한 모든 reference에 전파됐는지 grep으로 확인한다. 정정이 한 파일에만 남은 사례가 실제로 있었다(harness-cost-measurement의 40배 인용).

## 4. 확인 범위 등급

| 등급 | 뜻 |
|---|---|
| full | 원문 전체를 직접 읽었다(원문 마크다운, raw 파일, PDF 본문) |
| docs-page | 공식 문서 페이지 원문(.md나 HTML)을 받아 해당 절을 직접 읽었다. 문서 전체가 아니라 주장이 걸린 절 기준이다 |
| docs-page(부분) | 원문을 받았지만 잘렸거나 grep으로 일부만 읽어 해당 절 전체를 확인하지 못했다 |
| abstract | 논문 초록만 |
| snippet | 검색 결과 스니펫만 |
| 요약기 경유 | WebFetch 같은 요약 모델이 낸 인용 |

**요약기 경유는 full이 아니다.** 인용문이 load-bearing이면 원문으로 다시 대조한다. 이번 라운드 독립 검증자는 공식 문서를 `.md` 원문으로, 블로그는 HTML 원문으로, changelog는 raw 원문으로 받아 grep으로 대조했다 [Internal · V-R2 방법].

도구 실측(2026-12-27): code.claude.com과 platform.claude.com 문서는 WebFetch로 본문이 받아진다 [R1a:C11]. 다만 긴 페이지는 잘리고(109,715자 중 100,000자) 요약 모델을 거친다. anthropic.com/engineering 목록은 JS 렌더링이라 curl로는 글 목록이 비었다 [R2 차단 목록]. 봇 차단 사이트는 우회하지 않는다.

## 5. probe-first와 조용한 대체 금지

1. 목표 출처를 먼저 시도한다.
2. 막히면 URL과 사유(404, 403, 차단, 잘림)를 기록한다.
3. 합법적인 대체 출처를 찾는다.
4. 답변과 문서에 "무엇이 막혔고 무엇으로 대체했는지"를 밝힌다.

실례: Claude Code 주간 다이제스트 Week 38 이후가 404였다. 연구자는 이를 기록하고 GitHub CHANGELOG 원문과 Releases API 게시 시각으로 대체했으며, 주간 선별이 없으니 선별은 연구자 판단이라고 밝혔다 [R2 차단 목록]. 대체 사실을 숨기면 [[silent-source-substitution]]이 된다.

"증거 미발견"은 "부재"가 아니다. 미발견은 미발견으로 적는다.

## 6. 상충 결과 분석 체크리스트

두 결과가 다르면 결론을 고르기 전에 조건부터 맞춰 본다.

- 모델과 버전(세대가 다르면 비교가 아니다)
- 프롬프트와 시스템 프롬프트
- 추론 예산(effort, thinking 설정)
- 도구 구성(도구 수, 정의, 권한)
- 컨텍스트 길이와 압축 설정
- 태스크 종류(SWE 수리, 개방형, 검색)
- 평가 기준(결과만인가 경로도인가, judge 종류)
- 비용 측정 방식(실패 시행 포함 여부, 캐시 단가)
- 데이터셋과 표본 크기, 반복 횟수

실례: "fan-out이 벽시계로 한 번도 빠르지 않았다"(Systima 실측)와 "시간 신호를 주면 소규모 팀이 더 빨리 끝났다"(Opus 5.5 가이드)는 모순이 아니라 시간 신호 유무와 모델 세대가 다른 조건부 결과다 [R2 충돌 5]. 하네스 간 차이가 재실행 노이즈 수준이라는 결과도 있으니 단일 실행 차이는 의심한다 [Preprint · 2610.04433 · R4:C-01].

## 7. volatility 기반 재검증

| volatility | 재검증 시점 |
|---|---|
| model | 새 모델 출시, 기본 모델 변경 |
| runtime | 런타임 버전 변경, changelog에 관련 항목 |
| experiment | 재현·반박 연구 등장, preprint 개정 |
| principle | 반례가 관측될 때 |
| internal | 사용자 환경·설정·스킬 구성 변경 |

`last_verified`는 1차 자료로 실제 확인한 날만 적는다. 기간 기준 재검증 주기는 근거가 없어 정하지 않는다.

## 8. 이번 라운드 검증자가 잡은 오류 유형

같은 실수를 반복하지 않도록 실례를 남긴다.

| 오류 유형 | 실례 | 막는 법 |
|---|---|---|
| 저자 자기표기를 심사 결과로 | arXiv comment "Accepted at ICLR 2027"을 채택으로 적었으나 OpenReview는 "Conference Submission" 상태였다 [V-R4 #2] | 채택은 학회 기록으로. 확인 전에는 Preprint |
| 개정일을 발표일로 | AHE의 수치를 "v5 신규"로 적었으나 v1(2026-04-28)부터 있었다 [V-R4 #9] | v1 제출일과 개정 이력을 따로 본다 |
| 대괄호 보충이 원문 뜻을 뒤집음 | "A never or always in your CLAUDE.md [is read as absolute]"로 보충했으나 원문은 "is still up to the model"이었다 [V-R2 #8] | 추출 누락분을 문맥으로 메우지 말고 원문을 다시 받는다 |
| 단서 누락 | "전문가 설계 MAS가 낫다"에서 synthetic 데이터셋 한정을 뺐다 [V-R5 R5-24]. "80% 축소"에서 "for more advanced models"를 뺐다 [V-R2 #15] | 한정어를 claim 문장 안에 남긴다 |
| 일화를 임계값으로 | "'하지 마라' 30개 이상이면 PR 시간 2배"는 과제 1건의 예시였다 [V-R5 R5-16] | 사례 수를 claim에 적는다 |
| 서로 다른 지시를 하나로 | "think carefully 제거"와 "treat as done 추가"를 같은 문구로 보고 "정반대 효과"라 했다 [V-R2 #9] | 지시 문구를 원문 그대로 비교한다 |

## 9. 답변 형식

결론을 먼저 쓰고, 근거마다 reference 경로나 URL과 확인일, 근거 유형, 확인 범위를 붙인다. 특정 모델·런타임에서만 확인된 결과면 조건을 붙인다. 미확인은 `확인 필요`로 적고 그 값 위에 결론을 세우지 않는다.

## 적용하지 말아야 할 조건

- 단순 정의 질문까지 claim 표를 만들지 않는다. 추적 비용은 결론이 기대는 주장에만 쓴다.
- 외부 확인을 사용자가 생략하라고 했으면 reference만으로 답하고 "외부 검증 생략"을 밝힌다.

## 관련 자료
- [[silent-source-substitution]] — 출처 대체를 숨기는 실패
- [[vendor-narrative-provenance]] — 벤더 서사와 메커니즘 분리
- [[benchmark-score-credulity]] — 벤치마크 과신
- [[stale-assumption-family]] — 낡은 전제 실패 계열
- [[prompt-evaluation-methodology]] — 평가 설계 이론
- [[harness-evaluation]] — 하네스 평가 hub

## 출처
- 독립 검증 결과(저장소 evidence/harness-engineering-20261227/research/): V-R2(15건 중 refuted 1, partially 3), V-R3(반박 0, 부분 정정 3), V-R4(15건 중 partially 2), V-R5
- 연구 claim 표 형식: 같은 폴더 R2에서 R6까지의 claim 표 머리글
- R1a C11(WebFetch 실측), R2 미확인·차단 목록
