# handoff — 맥락별 판단 심화

2026-12-30. 기존 발동·책임·사용자 권한·하네스 규칙을 유지하는 선택 참고 자료.

### 다음 작업의 첫 유효 행동을 보장
인계는 현재 목표·기준 SHA·변경 표면·이미 결정한 이유·불변식·실제 증거·미검증·차단 사유·다음 작업의 입력/완료 기준을 기록한다. 대화 전체와 도구 로그를 복제하지 않고 원본 위치를 가리킨다.
가상 작업: 브랜치 A에서 저장 API 코드 수정, 단위 8/8, 운영 반영 없음, 실제 오류 재현 경로 저장. “저장 버그 완료” 대신 “구현/단위 확인, 실제 브라우저 재현과 배포 미실시”를 인계. 다음 세션의 기준 브랜치가 이동했으면 최신 diff와 WIP를 확인하고 무조건 예전 상태로 되돌리지 않는다.
다음 세션에게 새 승인이나 이미 정한 질문을 반복하지 않도록 명시된 범위를 기록한다. 토큰·인증 정보와 불필요한 개인 경로 제외. 일반/누적 task-handoff의 기존 저장 규칙 유지. 실제 새 세션 재개 성공은 미검증.

## 근거 범위
https://www.anthropic.com/research/building-effective-agents — CANDIDATE_NOT_VERIFIED: 에이전트 상태 보존 관련 후속 원전 확인 후보. 이번 회차 해당 주장에 대한 원전 검증 없음. 원전 전체 검토 및 효과 실험 아님.
[합성 계약](../../../docs/refactoring-plan-v2/staging/examples/global_contracts_a.cjs), [비교 HTML 원본](../../../docs/refactoring-plan-v2/staging/examples/global-studies/study.html). 실제 모델·브라우저·독립 평가 미실시.
