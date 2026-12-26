# 06-case-studies — 사용자 셋업 사례

상위 [INDEX](../../INDEX.md)에서 들어온다. 한 줄 형식: 파일 — 핵심 한 줄. `키워드:` 뒤는 grep용 사용자 표현.

- [handoff-evolution](handoff-evolution.md) — **"파일만 있으면 안 됨, 다음 세션이 그 파일을 읽도록 강제해야 함"** — handoff 스킬은 본 파일 작성 도구지만, **CLAUDE.md `## Handoff` 섹션**이 짝이 되어야 비로소 작동한다. Skill + CLAUDE.md 1줄의 결합 사례.
- [ttakkari-harness-audit-2026-11](ttakkari-harness-audit-2026-11.md) — **문구를 다듬기 전에 입력을 재라.** 접수→기획 위임 94건을 열어 보니 문제는 분량이 아니라 **요청과 무관한 최근 대화가 기계적으로 붙는 구조**였고, 완료 계약은 이미 지켜지지만 **"부분"이 다시 "부분"을 부르는 루프**가 비용을 키우고 있었다. 둘 다 산문이 아니라 코드 지점(입력 필터·finish-hook)에서 고쳤다. 키워드: 따까리 하네스 점검, 접수 위임 입력 오염, 부분 완료 루프, 남은 일 대기·환경·범위
- [user-harness-failure-patterns-2026](user-harness-failure-patterns-2026.md) — 1인 운영 하네스의 실패 11유형. 효과는 문구가 아니라 상태 머신·관측 이벤트 완료·자원 네임스페이스에서 났다 키워드: 조기 종료, 계속 재촉, 감독 중단, 인증 만료, 가짜 완료, 규칙 과잉

## 역사 자료·대체됨

현재 판단에는 위 활성 문서를 쓴다. 아래는 시점 기록이나 대체된 문서다.

- [caveman-evolution](caveman-evolution.md) `[historical]` — **"발화 의도 → 발동 강도"를 6단계로 매핑하고 SKIP 룰로 false positive를 잡는** 정교한 트리거 설계. 본 사용자 셋업에서 가장 높은 점수(91.4/A+).
- [systematic-debugging-evolution](systematic-debugging-evolution.md) `[historical]` — **"5턴 우왕좌왕 → 1턴 root cause"** 를 만든 디버깅 절차 스킬. verification과 자매 신설로 같은 절차 거쳐 B+ → A. **도메인 특화 fallback**(Phase 1 진행 질의)이 결정적.
- [verification-evolution](verification-evolution.md) `[historical]` — **"완성도 자체평가는 후한 편향이 강하다"** — Generator/Evaluator 분리해 골격(56/D)을 4회 반복으로 89/A까지 끌어올린 사례. 본 스킬 신설 표준 절차의 원형.
