# V-R4: R4-academic.md 독립 사실 검증 (검증일 2026-12-27)

방법: arXiv API(`export.arxiv.org/api/query`, 15건 일괄)로 메타데이터를 확인했다. 대상 10편은 `arxiv.org/html/<id>`(최신 rev) 본문을 텍스트로 변환해 수치를 문자열 검색으로 대조했다. AHE 는 v1·v4 HTML 과 abs 의 제출 이력까지 비교했다. ICLR 표기는 OpenReview 공개 검색 API 로 대조했다. OpenReview forum(리뷰·결정 노트) 조회는 403 ChallengeRequired 로 막혔다. 수식 태그에 든 부호는 텍스트 변환에서 빠지므로, 부호가 결론을 좌우하는 RSIBench 표는 원 HTML 의 `<math>` 를 직접 확인했다.

메타데이터: R4 0절 표에 있는 7편과 claim 표의 2610.04433·2612.41450·2610.31778·2611.03223·2610.06191·2608.18091·2611.23283·2611.04169·2606.09090 은 모두 실재한다. 제목, 1저자, 최초 제출일, 최신 rev 는 R4 기재와 일치한다. 2608.18091(발표일 06-06)과 2611.23283(10-24)은 ID 의 연월과 제출일이 어긋나 보이지만 API 의 published 값이 R4 기재와 같다. R4 의 오기는 아니다.

| # | Claim | 판정 | 대조 근거 (원문) | 비고 |
|---|---|---|---|---|
| 1 | C-01 flip 13% 대 13%, model swap 26%, pool447 2~5pt, 45태스크 13pt 검출력 약 50% (+C-04 Opus 5 ablation 1태스크 이내) | confirmed | 2610.04433v3 §4.2 "reruns flip 13%... harness swaps the same 13%, while model swaps flip 26%". 초록 "the bound is 2 to 5 points". App. F "12.9 points is detected half the time". §4.6 "within one task... (Appendix I)" | 본문 기준으로는 "12개 중 8개가 5pt 이내"다. 나머지 4개는 상한이 정해지지 않는다. "상한 2~5pt"를 전 쌍에 일반화하면 안 된다 |
| 2 | C-01/C-02 "ICLR 2027 채택" (요약 2번, Peer-reviewed 표기) | partially | arXiv comment 에는 "Accepted at ICLR 2027"이 실제로 있다. 그러나 OpenReview 검색 결과 해당 논문(gtpwYkRqV6)은 venue "ICLR 2027 Conference Submission", venueid `ICLR.cc/2027/Conference/Submission` 이다(accepted venueid 아님). 같은 검색에 리뷰 "evidence for harness-selection claims is limited" 도 있다 | 저자의 자기 표기를 독립 사실("채택")로 올렸다. 결정 노트 조회는 403 으로 막혔다. 요약 2번의 "ICLR 2027 채택" 단정은 "arXiv comment 상 채택 표기, OpenReview 미확인"으로 낮춰야 한다. 근거유형 Peer-reviewed 도 보류해야 한다 |
| 3 | C-02 비용 차 10% 미만부터 3~4배, preamble 16.6k / 7.0k / 0.8k | confirmed | §4.5 Table 3: GLM-5.3-Flash 3.2/4.0배. DeepSeek-V4.1-Flash pool447 1.03배. "16.6k tokens in Claude Code, 7.0k in OpenCode, and 0.8k" | 10% 미만은 V4.1-Flash 의 pool447 결과다(hard45 에서는 1.3배). Opus 5.5 hard45(1.08배)도 10% 미만이다 |
| 4 | C-03 OpenCode 가 Qwen3.8 에서 8~9pt 뒤지고 DeepSeek-V4.1 에서 14pt 앞섬, 출력 cap 미이어쓰기 | confirmed | 초록 "trails by 8 to 9 points on one model and leads by 14". §1 "model responses cut off at the output cap, which OpenCode does not continue" | 14pt 는 hard45 2회 결과다. pool447 에서는 2pt 미만이었다 |
| 5 | C-05/C-06 T4 비용 최저 8패널 중 7, recall_event 64설정 중 36개 0회, T2 vs T1 15승 14패 3무 | confirmed | 2609.20804 "lowest cost in seven of eight model–benchmark panels". "Among the 64 T2 and T4 settings, 36 never call recall_event". "T2 outperforms T1 in 15 settings, underperforms in 14, and ties in three" | - |
| 6 | C-07 30B planning off 40→5턴, 무편집 27.8→68.6%, 550B 108→74턴 | confirmed | Table 6, §5 "from 40 to 5 turns", "108 to 74 turns for Nemotron-3 550B" | 단일 실행이라는 R4 한계 표기도 맞다 |
| 7 | C-09 tool registry +4.57/+3.54, 태스크 특화 subagent +5.91/+4.46, compression −4.86/−3.85, full +7.37/+6.21 | confirmed | 2609.32459 RQ2 본문에 수치가 모두 있다 | 컴포넌트 수치는 ProgramBench, 2개 모델(Qwen3.7-Max·DeepSeek-V4-Pro) 한정이다. 이 범위가 claim 문장에 빠져 있다 |
| 8 | C-11 control-flow guard 는 전이, 열린 검증 프롬프트는 미전이. Opus 5 +8.33, GPT-5.5 +0.55, 일부 도메인 −8.33 | confirmed | 2612.41450 §4.2 "Concrete control-flow guards that force retries or test reruns accompany held-out gains, whereas open-ended verification prompts... without transferring". Table 2 원 HTML 부호: Opus 5 (+8.33), GPT-5.5 (+0.55), Science (−8.33) | 각 셀은 탐색 궤적 1회의 점추정이다(저자 명시). 저자 수가 62명이라 R4 표에는 없던 정보다 |
| 9 | C-12 "(AHE v5 신규)" fix precision 33.7%·recall 51.4%, regression 11.8%·11.1% | partially | 수치는 v5 본문과 일치한다. 그러나 **v1(2026-04-28) HTML 에 같은 문단과 수치가 이미 있다**(v4 에도 있음) | "v5 신규"와 발표일 "v5 2026-11-22"는 틀렸다. 실제 발표일은 2026-04-28 이고, 기존 코퍼스에 이미 있었어야 할 내용이다. 버전 날짜와 발표일을 혼동했다 |
| 10 | C-13 103쌍, GPT-5.6-luna +31.1, Gemma-4-E4B −8.8, 86%, meta-skill +5.1~14.1 | confirmed | 2610.33024 초록과 §3 문장이 일치한다 | +5.1~14.1 은 외부 재작성자 Kimi-K3 가 실행 증거 없이 쓴 경우다. 자기진화 루프에서는 +2.0~5.1 이다. R4 도 P2 에서 구분했다 |
| 11 | C-17 Qwen 3.7-Plus WeaveBench 51.8→80.7, TB2.1 69.7→77.2, OSWorld 2.8→8.3, Opus 4.7 20.0→34.3(34태스크), auditor 19.4~38.1% | confirmed | 2608.01964 초록, §1, 비용 분석 문장이 일치한다 | - |
| 12 | C-18 무용 판단 97~100%, 연속 5회 강제 규칙만 정지가 증거를 따름, 300문항 사전등록 재현 | confirmed | 2610.06191 초록 "useless 97–100%", "after five consecutive results it judged useless", "pre-registered replication on 300 fresh questions" | 원문에는 "only Claude Sonnet 5 partly do[es]" 증거에 따라 멈췄다는 예외가 있다. R4 본문의 전칭 서술("멈추지 않았다")은 이 예외만큼 완화해야 한다 |
| 13 | C-19 블라인드에서 자기선호 소멸, self/other 라벨이 점수를 양방향으로 이동 | confirmed | 2608.18091 초록 "Under blind evaluation, self-preference disappears... self- and other-labels alone... shift scores bidirectionally". comment "EMNLP Findings 2026" | abstract 수준 확인이다(R4 표기와 같음). EMNLP 채택은 comment 표기만 있다(ACL Anthology 미대조) |
| 14 | C-22/C-24 1M 모델은 임계값에 둔감, Codex 0.38→약 0.60, 규칙 탈락 2.73/1.76/0.51, 약 6배, 보존 81%, 44세션 269제약 | confirmed | 2610.31778 §4 "0.38 at 160K to about 0.60 at 260K". Table 3 2.73/1.76/0.51. 초록 "around 6 times". "Overall 81% of constraints are preserved" | 81% 는 판정자 의존이다. 다른 계열 판정자로는 탈락이 24.5% 였다. R4 claim 에는 이 단서가 없다 |
| 15 | C-25 규칙 보존 compacted 위반 21.1% 대 전체 컨텍스트 8.1%(2.6배), selective 규칙 손실 84.1% | confirmed | 2611.03223 §4.2 "21.1% of these runs still violate, which is 2.6 times". Table 5 "lose the rule in 84.1%" | rule preservation 방어 99.0%, 위반 29.4% 대 23.5%(P9)도 일치한다 |

## 종합

- 15건 중 confirmed 13, partially 2, refuted 0, unverifiable 0.
- 존재하지 않는 논문, 제목·저자 오류, 원문에 없는 수치는 발견하지 못했다. R4 의 수치 전사 정확도는 높다.
- 핵심 결함은 2건이다.
  1. **ICLR 2027 "채택"을 독립 사실처럼 표기했다.** 근거는 저자 comment 뿐이다. OpenReview 공개 기록은 아직 "Conference Submission" 상태다. 이번 배치의 최강 근거(C-01~C-04)를 Peer-reviewed 로 올린 판단은 보류해야 한다.
  2. **AHE C-12 를 "v5 신규"로 표기했다.** 같은 수치가 v1(2026-04-28)부터 있었다. rev 날짜를 발표일로 혼동했다.
- 과잉 일반화 경미 4건: C-01("상한 2~5pt"는 12쌍 중 8쌍만 해당), C-09(ProgramBench·2개 모델 한정), C-18(Sonnet 5 부분 예외), C-24(81% 는 판정자 의존).
- 막힌 경로: OpenReview forum 노트(결정·리뷰 본문)는 403 ChallengeRequired 였다. 검색 API 결과로만 판정했다.
