# skills-estimate — 맥락별 판단 심화

2026-12-30. 기존 발동·책임·사용자 권한·하네스 규칙을 유지하는 선택 참고 자료.

### 평가축을 합치지 않는 이유
정적 구조 S, 발동과 필요한 자료 로딩 R, 전문 판단 K, 산출 O, 비용 C의 관측값은 서로 대체할 수 없다. 예: 잘 정리된 스킬이 실제 SDK 호환성을 깨뜨리면 정적 95점이 출시 적합성의 증거가 아니다. 짧은 스킬이 어려운 과업을 더 정확하게 해결할 수도 있다.
평가자는 사전 정의된 rubric의 anchor와 실제 출력 위치를 기록한다. 가상 8개 과제 중 A 4/8, B 5/8, C 6/8 성공, C의 추가 시간 40%라면 전체 표본과 실패 유형·paired difference를 함께 제시. 6/8만 보고 우위를 확정하지 않는다. 필수 데이터 정합 실패 1건은 평균으로 상쇄하지 않는다.
저자/arm 이름을 가린 독립 평가, 공개 정답과 별도 holdout, 누락·실패·중도 중단 기록. 정적 점수 산식은 유지하고 효과 미실행은 NOT_RUN. 실제 모델 실행 없이 효과 점수나 합격 판정을 만들지 않는다. 자기 평가와 반복 튜닝에 사용한 데이터는 독립 확인과 다르다.

## 근거 범위
https://github.com/agentskills/agentskills — SEARCH_EXCERPT_ONLY: 공통 포맷과 선택적 로딩; 효과 평가의 근거는 별도. 검색에 실제 반환된 관련 발췌만 참조. 원전 전체 검토 및 효과 실험 아님.
[합성 계약](../../../docs/refactoring-plan-v2/staging/examples/global_contracts_a.cjs), [비교 HTML 원본](../../../docs/refactoring-plan-v2/staging/examples/global-studies/study.html). 실제 모델·브라우저·독립 평가 미실시.
