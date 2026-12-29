# 행동 동등성과 변경의 설계
[Fowler의 preparatory refactoring](https://martinfowler.com/articles/preparatory-refactoring-example.html)과 [Workflows](https://martinfowler.com/articles/workflowsOfRefactoring/fallback.html)는 행동 보존 변경과 기능 추가의 구분, 장기 전환의 abstraction 사용을 설명한다. 작은 변환은 안전을 위한 내부 작업 단위이지 사용자에게 매번 승인/PR을 요구하는 규칙이 아니다.
## 기준선
정상/오류·데이터/공개 API·순서·동시성·성능/접근성·화면 의미 중 보존할 계약을 선택. 기존 테스트가 없다면 특성화·작은 fixture·독립 기대값부터 확보. 측정 불가 영역은 명시. 현재 버그를 자동으로 보존하거나 고치는 대신 관찰과 의도된 변경을 분리한다.
## 변경 전략
지역적인 rename/extract/inline은 변경 위험이 작을 때. branch by abstraction은 동일 계약 뒤에서 기존/새 구현 비교가 가능할 때, 데이터 변환·외부 부수효과의 중복 실행을 피한다. API/DB migration은 구버전 혼재와 복구 비용을 명시. 전면 재작성은 플랫폼 폐기·복잡도/전환 비용과 기존 암묵 지식을 비교해 별도 판단.
## 실제 검증
합성 기존 계산기 vs 새 순수 함수의 정상/경계/오류 결과 일치. 의도적으로 바뀐 rounding이 탐지되는지 확인. 리팩터링 코드가 테스트를 통과해도 유지보수성 향상은 변경 과제의 실제 시간/수정 면적·독립 리뷰로 평가. 큰 작업 묶음에 내부 checkpoint 및 최종 통합 검증을 둔다.
