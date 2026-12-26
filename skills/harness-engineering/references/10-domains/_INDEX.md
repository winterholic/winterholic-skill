# 10-domains — 영역 hub(요약과 지도)

상위 [INDEX](../../INDEX.md)에서 들어온다. 한 줄 형식: 파일 — 핵심 한 줄. `키워드:` 뒤는 grep용 사용자 표현.

- [_README](_README.md) — 하네스 질문을 "어느 영역의 결정인가"로 먼저 분류하고, 그 영역의 요약·결정 규칙·지도를 한 화면에서 보게 하는 진입점 폴더다.
- [agent-orchestration](agent-orchestration.md) — 기본은 단일 에이전트. 컨텍스트 분리가 실제로 필요할 때만 나누고 쓰기는 한 곳, 통합 지점에 검증 키워드: 서브에이전트, 멀티에이전트, 플래너, 리뷰어 에이전트, 워크플로, 병렬
- [autonomous-execution](autonomous-execution.md) — 조기 종료 실패는 성급한 완료와 무한 루프 두 방향이다. 둘 다 하네스가 막고 완료 기준은 대화 밖에서 검증 가능해야 한다 키워드: /goal, 성급한 완료, 무한 루프, 밤샘 실행, 비용 상한, 에스컬레이션
- [context-engineering](context-engineering.md) — 창 크기는 유효 길이가 아니다. 주범은 도구 결과이고 compaction 의 진짜 손실은 규칙이다 키워드: 컨텍스트 부족, compaction, 지시를 잊음, 1M, 캐시 적중률, context rot
- [cost-performance](cost-performance.md) — 비용 절감은 성공률과 한 표에서, 기준은 해결 과업당 비용. 성숙한 하네스 간 차이는 정확도보다 토큰 키워드: 비용, 토큰, 캐시 적중, effort, 모델 라우팅, 병렬 효율
- [environment-engineering](environment-engineering.md) — 지시를 더 쓰기 전에 환경을 고친다. 저장소는 기록 시스템, 지시 파일은 지도, 린트 오류는 수정 지시 채널, 검증은 출하 형태에서 키워드: AGENTS.md 길이, 린트 메시지, CI, 브라우저 검증, 운영 빌드, 문서 낡음
- [harness-evaluation](harness-evaluation.md) — 하네스 변경은 재실행 포함 with/without 로 재고 비용과 회귀를 함께 본다. 문서 품질과 실제 동작은 따로 잰다 키워드: 스킬 효과 측정, A/B, plugin eval, 트리거 eval, LLM 판정자, holdout
- [harness-lifecycle](harness-lifecycle.md) — 하네스는 관리 대상 소프트웨어. 부품마다 담당 가정·재검증 트리거·회귀 테스트·퇴장 조건을 둔다 키워드: 언제 빼나, deprecated, 모델 마이그레이션, 회귀, 기술부채, 낡은 지시
- [harness-portability](harness-portability.md) — 원리는 옮기고 구현은 런타임마다 붙인다. 문제는 도달 경로에서 이중 로드·공급망으로 옮겨 갔다 키워드: AGENTS.md, CLAUDE.md, ~/.agents/skills, Codex, Grok Build, 이식
- [model-adaptive-harness](model-adaptive-harness.md) — 모델을 바꾸면 산문 지시는 다시 잴 가설이다. 한 묶음씩 빼고 같은 eval 로 재측정하되 결정론적 장치는 덜지 않는다 키워드: 모델 교체, 업그레이드, 규칙 제거, NEVER·IMPORTANT, 모델별 지침, effort
- [observability](observability.md) — 로그 노출은 관측이 아니다. 실패 분류 축에 맞춰 모으고 임계·담당자를 붙여 같은 지표로 재측정할 때만 결정으로 이어진다 키워드: OTel, 텔레메트리, trace, 스킬 발동 측정, 로그는 많은데 몰랐다, 대시보드
- [reliability-recovery](reliability-recovery.md) — 실패를 일시·영구·사람 개입으로 먼저 가르고, 재시도는 한 층에서 예산 안에서, 예산이 끝나면 blocked 로 멈춘다 키워드: 재시도, 백오프, 무한 루프, 감독 에이전트, 세션 복구, 중복 실행
- [self-evolving-harness](self-evolving-harness.md) — 후보 생성자는 채점기와 holdout 을 못 보게, 실패 한 건마다 규칙을 더하지 말고, 자기 권한은 검증 없이 못 바꾸게 키워드: 자동 개선, 실패마다 규칙 추가, 메모리 자동, LLM judge, holdout, 롤백
- [state-engineering](state-engineering.md) — 상태는 대화 밖에 두고 완료는 검증 결과로만 바꾼다. 진행 상태와 프로세스 상태는 따로 기록한다 키워드: 세션 끊김, 재개, 진행 파일, checkpoint, 중복 실행, 인계
- [tool-engineering](tool-engineering.md) — 도구는 많을수록도 적을수록도 좋지 않다. 축소 이득은 모델 의존이니 비용과 회귀로 판단하고 권한은 구조로 둔다 키워드: 도구 수, MCP 너무 많음, Tool Search, CLI vs MCP, 도구 설명, 권한
- [trust-security](trust-security.md) — 보안은 능력 조합 제한 설계. 되돌릴 수 없는 일은 deny·sandbox·hook 으로, 자율 확대는 권한 확대가 아니다 키워드: 권한, auto mode, deny rule, prompt injection, 스킬 공급망, 교차 런타임 hook
