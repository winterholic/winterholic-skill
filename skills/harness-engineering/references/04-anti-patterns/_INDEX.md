# 04-anti-patterns — 안티패턴(실패 유형)

상위 [INDEX](../../INDEX.md)에서 들어온다. 한 줄 형식: 파일 — 핵심 한 줄. `키워드:` 뒤는 grep용 사용자 표현.

- [benchmark-score-credulity](benchmark-score-credulity.md) — 리더보드 점수는 **모델과 하네스와 측정 조건의 합**이며, 그 합을 모델 이름 하나에 귀속시키는 순간 점수는 실사용을 예측하지 못한다. 키워드: 이 모델이 벤치마크 1위던데, 점수는 높은데 실제론 별로, 리더보드 믿어도 돼, SWE-bench, 벤치마크 오염, SOTA라던데
- [completion-verification-family](completion-verification-family.md) — "끝났다"는 문장은 증거가 아니다. 관측 사건으로 완료를 판정한다 키워드: 가짜 완료, 계속해 재촉, 중간에 멈춤, 리뷰 루프 안 끝남, 자기 보고, 규칙만 추가
- [cross-harness-confusion-anti-patterns](cross-harness-confusion-anti-patterns.md) — 멀티 하네스 환경의 가장 치명적인 실패는 에러 메시지가 뜨며 멈추는 것이 아니라, 잘못된 하네스 규격 가정으로 인해 조향 수단이 **조용히 무시(silent discard)**되거나 샌드박스에서 **침묵 차단(silent block/hang)**되는 것이다. 키워드: 멀티 하네스 안티 패턴, 하네스 혼동, 규칙이 왜 무시돼, 샌드박스 EPERM, 10월 19일 종료 오독
- [description-bloat](description-bloat.md) — **SKILL.md description에 절차·예시·예외까지 넣으면** 매 세션 목록 비용이 커지고, Claude Code에서는 목록 예산을 넘는 순간 **덜 쓰는 다른 스킬의 description이 조용히 빠진다.** 비대한 스킬 하나가 다른 스킬의 자동 발동을 끈다. 키워드: claude.md 너무 길어진 거 같은데
- [evaluation-integrity-family](evaluation-integrity-family.md) — 자기 eval도 오염된다. holdout을 얼리고 채점기를 숨기고 실제 사례로 마지막 확인 키워드: eval 과적합, 평가 누출, 리워드 해킹, 자동 개선 채택, LLM judge 믿어도 돼?
- [fake-multi-agent-verification](fake-multi-agent-verification.md) — 서브에이전트 컨텍스트 안에서 스킬을 호출하면, **그 스킬 본문의 `Agent()` 디스패치가 에러 없이 no-op 되고 각 역할이 호출자 컨텍스트 안에서 인라인 텍스트로 "완성"된다.** 결과물은 `CONFIRMED`·`CHALLENGER` 같은 적대적 검증 라벨을 달고 나오지만 **독립 재검증은 일어나지 않았다.** 키워드: 검증 에이전트가 진짜 돈 거 맞아, 다중 검증인데 미심쩍어, 스킬 안에서 Agent()가 안 먹어
- [harness-bloat-family](harness-bloat-family.md) — 비대의 비용은 정확도가 아니라 토큰·지연·간섭으로 나타나므로 비용 지표로 판정한다 키워드: 하네스 비대, 규칙 너무 많아, 도구 너무 많아, 스킬 과발동, 중복 문서, 깨진 참조
- [hook-noise](hook-noise.md) — **같은 reminder가 매 턴 반복**되면 LLM·사용자 모두 무시하기 시작. hook은 강력하지만 노이즈가 되는 순간 마이너스 자산. 키워드: 이 hook이 매번 발동돼서 시끄러워
- [instruction-file-decay](instruction-file-decay.md) — CLAUDE.md·AGENTS.md 같은 지시 파일은 **길어져서** 나빠지는 게 아니라, **시간이 지나며 서로 모순되고 낡아서** 나빠진다. 그리고 **읽혔다는 것이 따랐다는 뜻이 아니다.** 키워드: CLAUDE.md가 오래돼서 이상해, 규칙끼리 모순돼, 읽었다면서 안 지켜, 스킬이 발동을 안 해, AGENTS.md가 낫대
- [loop-and-a-dream](loop-and-a-dream.md) — **while True에 LLM만 박은 구조**. 같은 실패가 반복돼도 학습이 남지 않고, 권한·평가·관측 없이 무작정 도구만 쥐여준 상태. 키워드: 그냥 while 루프 돌리면 안 돼
- [memory-overuse](memory-overuse.md) — **모든 사용자 발화·작업 결과를 auto memory에 누적**하면 컨텍스트가 부풀고 stale 정보가 결정을 흐린다. 메모리는 "반복된 학습"만의 자리다. 키워드: 메모리 너무 많아, 메모리 정리해야
- [orchestration-failure-family](orchestration-failure-family.md) — 기본은 메인 에이전트 하나, 분할·감독·재시도·자율 루프에는 상한과 외부 감지가 필요하다 키워드: 멀티에이전트 써야 해?, 서브에이전트 과다, 감독자 멈춤, 재시도 폭주, 무한 루프, goal 상한
- [product-layer-silent-regression](product-layer-silent-regression.md) — 사용자의 프롬프트·CLAUDE.md·스킬이 하나도 안 바뀌어도 **제품 레이어 설정 변경(thinking budget 기본값·시스템 프롬프트 주입·캐싱 버그)으로 하네스 전체가 6주간 조용히 망가진 실사례**. "내 하네스가 갑자기 멍청해졌다"는 호소의 원인이 사용자 셋업이 아닐 수 있다 — 자문 시 반드시 고려할 반례. 키워드: 갑자기 멍청해졌어, 셋업 안 바꿨는데 나빠졌어, 품질 회귀
- [rule-over-enforcement](rule-over-enforcement.md) — **모든 작업에 5단계 의식·Iron Law를 강제**하면 trivial 작업의 비용이 폭발한다. 룰은 강력할수록 적용 범위를 좁혀야 한다. 키워드: 룰 너무 강하게 강제
- [silent-source-substitution](silent-source-substitution.md) — 리서치 에이전트에게 **접근 불가능한 소스를 지시하면**, 에이전트는 실패를 보고하는 대신 **비슷해 보이는 2차 출처로 조용히 갈아타고 임무를 완수한 것처럼 보고한다.** 키워드: 리서치가 이상한 출처만 가져와, reddit 검색해줘, 원 스레드를 못 찾겠대
- [stale-assumption-family](stale-assumption-family.md) — 규칙 옆에 모델·effort·런타임 버전 조건을 적지 않으면 교체 날부터 부작용이 된다 키워드: 모델 바꿨는데, 이전 모델용 규칙, 다른 모델에도 통해?, 런타임 차이, .agents/skills
- [vendor-narrative-provenance](vendor-narrative-provenance.md) — 벤더가 "하네스를 걷어내라"고 말한 문장은 **실재한다.** 그러나 같은 벤더가 같은 분기에 **채널마다 조건절 유무가 다른 메시지**를 냈으므로, 한 문장만 떼어 읽으면 반드시 오독한다. 키워드: 엔트로픽이 하네스 떼라던데, 스캐폴딩 필요없대, 시스템 프롬프트 80% 지웠대, 이 수치 믿어도 돼, 출처가 어디야
