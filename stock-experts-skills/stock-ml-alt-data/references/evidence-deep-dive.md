# stock-ml-alt-data — 정량·시장 구조 심화

2026-12-30. 기존 학파·책임·시장상품 게이트·발동 조건 유지. 모든 수치는 합성 교육 사례로 실제 거래/수익 증거가 아니다.

### 데이터 계약과 누수
event_time(대상 사건), published_at, available_at(의사결정자가 실제 사용 가능), revision_id, ingestion time을 분리한다. 가상 특징값의 event day=1, available day=4이면 day3 결정에는 사용 불가. 수정값은 처음 공개된 값으로 소급 교체하지 않는다. 결측 대체·표준화·특징 선택·모형 조정은 학습 구간 내부에서만 수행한다.
레이블이 [시작, 종료]의 미래 구간을 포함하면 시간 순서 분할만으로 충분하지 않다. 가상 학습 샘플 day1~5의 라벨 종료 day7, 평가 시작 day6 → 겹침 제거. day1~5/라벨 종료 day5, 평가 day6 → 비중첩. 경계 포함 여부를 명시. 고정 gap은 레이블 길이가 가변적일 때 겹침을 모두 제거하지 못할 수 있다. 별도의 봉인 평가셋, 탐색 이력·모형 버전·기초 단순 모형·비용을 보존.
### 대안 데이터
합법적 접근·라이선스·개인정보·공급원 변경, 표본 커버리지 및 결측 편향을 검증. 예측 정확도와 실행 가능한 순손익은 다른 평가이며 분류 성능만으로 경제적 효용 확정 금지. TimeSeriesSplit 설명만 확인했으며 실제 CPCV, PBO, DSR, 학습 실행이나 공급원 검증은 하지 않았다.

## 근거와 검증 범위
https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html — SEARCH_EXCERPT_ONLY: 시간 순서 분할 및 train/test 사이 gap. 공개 검색 발췌 범위 확인. 원문 전체·연구 재현 및 현행 시장 전체 규칙 검증 아님.
[합성 계약](../../../docs/refactoring-plan-v2/staging/examples/stock_quant_market_contracts.cjs), [공통 연구 과제](../../../docs/refactoring-plan-v2/staging/examples/stock-research-lab.md). 실제 시장 데이터·독립 전문가·A/B/C 미검증.

## 2차 모의 원장 실행 검증 (2026-12-30)
정렬되지 않은 데이터·시점 이후 수정·같은 revision의 다른 값·신규 기간의 0값을 실제 함수로 검증했다. 특징 생성 및 훈련·레이블 중첩, 벤더의 실제 가용 시각과 수정 이력은 독립 검증 필요. [실행 결과와 한계](../../../docs/refactoring-plan-v2/evidence/phase2-stock-replay-20261230/audit.md). 실데이터 및 독립 A/B/C는 미검증.
