# workflows-skills — 개별 리팩토링 설계 (5개)

기준 67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9. [공통 품질 계약](01-quality-contract.md) 적용. 본문이 앞선 조사에서 확인된 주요 글로벌/워크플로우 스킬 외에는 트리·역할 기반의 계획 가설이다. 실행 시 원문과 실제 설치본·참조·스크립트·라이선스를 감사하고, 이미 충분한 지식은 보존한다. 절차형은 전문 지식을 무조건 추가하지 말고, 실제 작업 효율과 오류 방지 효과를 기준으로 유지/축소/확장한다.

## lite-research — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/workflows-skills/lite-research/SKILL.md) · references 1개.
- 유형: 경량 조사.
- 개편 가설: 출처 계층·반증·상충 자료·최신성, 단일 에이전트/경량 분담의 비용 비교, 과잉 조사 억제.
- 조사·완성물 후보: 기존 실측, 공개 사실/기술/코드 조사 사례.
- 합격 과제: 같은 질문의 단일/분담 답변 정확·출처·시간/토큰.

## senior-detail-reviewer — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/workflows-skills/senior-detail-reviewer/SKILL.md) · references 0개.
- 유형: 검증.
- 개편 가설: 리뷰 지적 단위의 재현·영향·근거·오탐/수정/보류, 검증 독립성, 범위/권한, 우선순위.
- 조사·완성물 후보: 결함/오탐 섞인 리뷰 보고서, 재현 로그.
- 합격 과제: 오탐이 수정되지 않고 실제 결함 검증, 판정 precision/recall.

## senior-loop-developer — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/workflows-skills/senior-loop-developer/SKILL.md) · references 0개.
- 유형: 실행.
- 개편 가설: 판정→수정→회귀→독립 검증의 지속 작업·상태 복구·위험별 위임, 진행도/완료 조건·중단/재개·효율적인 묶음.
- 조사·완성물 후보: 실제 다중 지적 PR 및 중단/충돌 사례.
- 합격 과제: 지적 전체 추적, 수정/보류 이유, 회귀와 재개, 불필요한 승인/작은 호출 감소.

## senior-review — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/workflows-skills/senior-review/SKILL.md) · references 1개.
- 유형: 검증.
- 개편 가설: peer PR/pre-submit/WIP/audit별 위험 중심 깊이, 시각/제품/운영 증거, 루프 종료와 오탐 감소·독립성.
- 조사·완성물 후보: 공개 PR, 심은 버그·정상 코드·오탐 사례.
- 합격 과제: 결함 유형별 precision/recall·중복/심각도, 기존 대비 비용.

## spar — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/workflows-skills/spar/SKILL.md) · references 1개.
- 유형: 대화/판단.
- 개편 가설: 의견/가설/반례/실험과 사실의 분리, 질문 수·토론 깊이·다중 에이전트 효용, 사용자 의견에 무비판 동의 금지.
- 조사·완성물 후보: 실제 anonymized 설계 토론과 미해결 버그.
- 합격 과제: 찬성/반론의 질·대안·결정 조건, 시간·토큰·사용자 왕복.

