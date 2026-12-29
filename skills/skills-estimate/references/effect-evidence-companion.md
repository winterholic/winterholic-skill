# 효과 증거 보조 규약
기존 rubric/score.py를 변경하지 않고 별도로 평가한다.
| 축 | 확인 | 증거 |
|---|---|---|
| S | 정적 구조/참조/출처 | 기존 14항목 및 실제 파일 |
| R | 적절한 trigger/negative/복합 요청·로딩 | 실제 runtime trace·fixture |
| K | 분야별 판단·조건·대안·근거/반례 | 독립 rubric 및 답/결정 |
| O | 실제 산출물 | 실제 실행/렌더/플레이/측정 |
| C | 시간/토큰/오류·재시도 | 비교 실행 로그 |
A no skill/B 기존 또는 인접 전문가 조합/C 새 스킬을 공정 비교. 동일 task/model/runtime/effort/도구/예산, 초기 context 분리, 사전 고정 rubric·holdout. 각 run의 실패/미실행 포함. 독립 evaluator에게 arm/작성자 라벨을 숨기고 관찰 위치·불확실성 기록. 원래 예제의 정답 재생은 전이 증거가 아니다. 안전·데이터 정합·핵심 사용자 목표의 필수 회귀는 평균으로 상쇄하지 않는다.
보고: static score(기존 산식 유지), 각 효과 축 PASS/FAIL/NOT_RUN/NOT_APPLICABLE 및 근거, 조건별 결과/표본 수/비용, 수락 판단과 blocker. 도구가 없어 실제 평가 못하면 연구/정적 평가만 제공; effect score를 추정하지 않는다. 평가를 위해 대상 스킬을 수정하거나 권한 없이 등록하지 않는다.
