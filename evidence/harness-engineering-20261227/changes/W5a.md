# W5a 변경 기록: 10-domains hub (작성자 A)

작성일 2026-12-27. 대상 경로: skills/harness-engineering/references/10-domains/

## 파일별 변경

| 파일 | 구분 | 사유 |
|---|---|---|
| _README.md | 신규 | 10-domains 목적, hub 15개 목록, 작성 규칙, 승격 기준(hub 밖 전용 문서 4개 이상이면 폴더 승격) |
| model-adaptive-harness.md | 신규 | 모델 교체 재평가, 한 묶음씩 제거, 컴포넌트 모델 의존·비가산·스킬 효과 역전. V-R2 정정(B1 7항목, B6 원문, B9 반박) 반영 |
| context-engineering.md | 신규 | 창≠유효 길이, 도구 결과 96.3%, compaction 규칙 손실(C-22/24/25), 캐시 append-only, Factory 98% 단서(V-R5) |
| tool-engineering.md | 신규 | 도구 수 비단조(C-15), Tool Search 양 벤더, 실패 메시지(C-30), 축소 이득 모델 의존(R5-03), CLI·MCP·API, 구조화 출력, 권한 경계 |
| environment-engineering.md | 신규 | OpenAI harness engineering(H1-H8, executable docs 표현 미사용), Stripe blueprint·CI 2회, 브라우저 검증, 운영 빌드 검증 내부 사례 |
| agent-orchestration.md | 신규 | 패턴 12종 표, 패턴마다 '쓰지 말아야 할 조건'. R5-24 synthetic 한정, R5-23 SWE-bench Verified 하락 반영 |
| state-engineering.md | 신규 | 외부 상태, 검증 결과 기반 완료 전이, 진행/프로세스 상태 분리, checkpoint≠VCS, 멱등·단일층 재시도, 대조, 인계 |
| autonomous-execution.md | 신규 | 조기 종료 두 방향(R5-17·22 성급 완료 / R5-07 등 루프 상한), 정지 규칙은 하네스가 강제(C-18, Sonnet 5 예외), 예산, 에스컬레이션, 네이티브 /goal vs 외부 관리 |
| harness-evaluation.md | 신규 | baseline·A/B·ablation·회귀·교차 모델·트리거·결정 품질·근거·비용·holdout·누설·과적합·판정자 보정, 문서 평가 vs 동작 평가 분리, plugin eval 요점(원문 직접 확인), evals/ 실례 링크(수치 없음) |

## 직접 확인한 1차 출처
- https://code.claude.com/docs/en/plugin-evals.md (2026-12-27 curl): --runs 기본 3, --judge-model(기본 background task 모델), --ablation none/with-without, --threshold 기본 1.0, --max-cost-usd, exit 0/1/2, custom-code grader 없음, scored:false 규칙.

## 남은 미해결 문제
1. 계획상 신규 파일 링크([[claude-code]], [[codex]], [[antigravity]], 모델 프로파일 5종, [[harness-decision-framework]], [[enforcement-placement-and-promotion]], [[harness-lightening-and-removal]], 안티패턴 계열 5종, [[harness-design-principles]])는 작성 시점에 아직 없었다. 최종 링크 검사 필요.
2. harness-evaluation 이 링크한 evals/README.md 는 메인 작성 예정이다. 없으면 깨진 링크다.
3. R6 연구에는 독립 검증 파일(V-R6)이 없다. harness-evaluation 의 R6 claim 은 plugin eval 부분만 원문 재확인했다.
4. 근거 없는 내부 원칙으로 표기한 부분: 구조화 출력(tool-engineering 원칙 7), 진행/프로세스 상태 분리(state-engineering 원칙 4), 작업 큐·격리 패턴의 금지 조건(agent-orchestration 표).
5. 중복 위험: W5b 의 reliability-recovery.md 와 cost-performance.md 가 Factory loop guard(R5-07), Stop hook 8회 상한, C-01/C-02 수치를 본문에 다시 적었다. autonomous-execution·harness-evaluation 과 겹친다. 루프 guard 수치의 canonical 은 loop-engineering 또는 autonomous-execution 하나로 정하고 나머지는 링크로 줄이는 정리가 필요하다.
6. agent-orchestration(약 10.7KB), harness-evaluation(약 11KB)은 권장 크기 9KB 를 조금 넘는다. 패턴 표와 plugin eval 요점을 별도 canonical(예: 03-patterns/skill-eval-harness)로 빼는 것을 검토할 만하다.
7. 운영 빌드 검증 내부 사례는 사용자 메모리 기록만 근거다. case-study 정본 파일이 없다. user-harness-failure-patterns-2026(W5b)에 정본을 두고 environment-engineering 은 링크로 바꾸는 편이 중복 규칙에 맞다.
8. 연구 claim 의 99-sources 백업 경로는 아직 없어 연구 파일 경로(evidence/...)와 원 URL 로 표기했다. 99-sources 스냅샷이 생기면 출처 절 갱신 필요.

## INDEX 항목 제안

| 파일 | 사용자 질문 키워드 | 핵심 한 줄 |
|---|---|---|
| 10-domains/model-adaptive-harness | 모델 교체, 업그레이드, 규칙 제거, NEVER·IMPORTANT, 모델별 지침, effort | 모델을 바꾸면 산문 지시는 다시 잴 가설이다. 한 묶음씩 빼고 같은 eval 로 재측정하되 결정론적 장치는 덜지 않는다 |
| 10-domains/context-engineering | 컨텍스트 부족, compaction, 지시를 잊음, 1M, 캐시 적중률, context rot | 창 크기는 유효 길이가 아니다. 주범은 도구 결과이고 compaction 의 진짜 손실은 규칙이다 |
| 10-domains/tool-engineering | 도구 수, MCP 너무 많음, Tool Search, CLI vs MCP, 도구 설명, 권한 | 도구는 많을수록도 적을수록도 좋지 않다. 축소 이득은 모델 의존이니 비용과 회귀로 판단하고 권한은 구조로 둔다 |
| 10-domains/environment-engineering | AGENTS.md 길이, 린트 메시지, CI, 브라우저 검증, 운영 빌드, 문서 낡음 | 지시를 더 쓰기 전에 환경을 고친다. 저장소는 기록 시스템, 지시 파일은 지도, 린트 오류는 수정 지시 채널, 검증은 출하 형태에서 |
| 10-domains/agent-orchestration | 서브에이전트, 멀티에이전트, 플래너, 리뷰어 에이전트, 워크플로, 병렬 | 기본은 단일 에이전트. 컨텍스트 분리가 실제로 필요할 때만 나누고 쓰기는 한 곳, 통합 지점에 검증 |
| 10-domains/state-engineering | 세션 끊김, 재개, 진행 파일, checkpoint, 중복 실행, 인계 | 상태는 대화 밖에 두고 완료는 검증 결과로만 바꾼다. 진행 상태와 프로세스 상태는 따로 기록한다 |
| 10-domains/autonomous-execution | /goal, 성급한 완료, 무한 루프, 밤샘 실행, 비용 상한, 에스컬레이션 | 조기 종료 실패는 성급한 완료와 무한 루프 두 방향이다. 둘 다 하네스가 막고 완료 기준은 대화 밖에서 검증 가능해야 한다 |
| 10-domains/harness-evaluation | 스킬 효과 측정, A/B, plugin eval, 트리거 eval, LLM 판정자, holdout | 하네스 변경은 재실행 포함 with/without 로 재고 비용과 회귀를 함께 본다. 문서 품질과 실제 동작은 따로 잰다 |
| 10-domains/_README | hub 목록, 영역별 진입, 어디서 시작 | 질문을 영역으로 먼저 분류하고 해당 hub 의 요약·결정 규칙·지도로 들어가는 진입점 |
