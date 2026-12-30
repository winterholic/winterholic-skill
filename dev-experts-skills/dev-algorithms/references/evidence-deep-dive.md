# 알고리즘: 탐색·갱신·출력의 복잡도를 나누어 계산한다
Python bisect 공식 문서 Performance Notes(S01, 검색 발췌)는 삽입 위치 탐색이 로그 시간이더라도 배열 삽입은 선형임을 설명한다. API 하나의 복잡도를 전체 workload로 확대하지 않는다.
## 선택 모델
정렬된 n개에 q회 질의, u회 삽입을 한다면 정렬 구축 비용 + q log n + u n(배열 이동의 최악 비용)을 비교한다. 순서 조회가 필요 없으면 hash, 빈번한 갱신과 순서 질의가 함께 필요하면 tree 계열, 변경이 적으면 sorted array를 검토. 스트리밍 top-k는 bounded heap의 O(n log k) 후보와 전체 정렬의 O(n log n)을 비교하되 결과 순서·tie 정책과 메모리 제약을 명시한다. 실제 라이브러리는 k/n 비율에 따라 전략을 바꿀 수 있다.
그래프 최단 경로에서 BFS는 동일 가중치, Dijkstra는 음수 가중치 없는 조건, 음수 간선이 있으면 다른 모델을 검토. DP의 상태가 미래 결정을 충분히 표현하는지 검토한다. Greedy는 교환 논증 또는 독립 oracle로 적합 조건을 확인한다. 2배 크기에 4배 시간이 나온 단일 측정만으로 O(n²)라고 확정하지 않는다. cache·allocation·입력 분포와 반복 측정 및 이론적 연산 수를 함께 본다.
## 실물
81개의 길이 4, 값 0~2 배열에 대해 heapq.nlargest의 결과를 전체 정렬 oracle과 대조, 중복 값에서 bisect의 left/right 경계도 확인. 작은 범위의 정확성이지 전체 입력 증명이나 성능 benchmark가 아니다.

근거와 범위: `docs/refactoring-plan-v2/evidence/deep-science-20261230/`. 기존 전체 reference 검증과 독립 평가 미완료.
