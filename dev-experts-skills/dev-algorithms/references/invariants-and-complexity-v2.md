# 알고리즘: 입력 계약·불변식·비용
기존 CLRS/알고리즘 원전 앵커 유지(전문 재열람 없음).
## 선택
입력 크기/분포·메모리·읽기/쓰기 비율·안정 순서·근사 허용. hash lookup은 기대 비용이며 worst case/메모리·정렬 필요 여부; sorted array와 binary search는 조회 O(log n), 삽입 비용 O(n). heap은 top-k에 적합, 전체 정렬의 단순성도 고려. 숨은 복사·문자열 연결·DB/network 호출을 비용에 포함.
## 정확성
pre/postcondition, loop invariant, 종료, duplicate/empty/negative/extreme. binary lower_bound는 반열린 [lo,hi), 답이 포함된 구간을 줄이고 반환 위치의 이전 값은 target 미만, 이후 첫 값은 target 이상. 구현 언어 overflow 확인. 그래프는 방향/가중치/음수/연결성에 따라 탐색 선택.
## 검증
작은 입력 exhaustive oracle와 고정 seed randomized differential, edge/property test, 실제 규모에서 시간/메모리 측정. fixture는 Python 표준 bisect와 자체 lower_bound의 결과 비교; 실제 성능 측정 아님.

## v3 판단 보강 — 정렬된 배열의 실제 비용과 경계
[Python bisect 공식 문서](https://docs.python.org/3/library/bisect.html). lower_bound는 equality를 찾아 임의 중복 원소를 반환하는 연산이 아니라 삽입 경계를 정의한다. 같은 키 여러 개의 정책(first/last/range)을 먼저 결정한다. 정렬에 사용한 비교 기준과 검색 기준이 동일해야 한다. 정렬 리스트의 검색은 O(log n)이지만 삽입은 원소 이동 때문에 O(n). read-heavy snapshot에서는 정렬 배열이 단순하고 캐시 친화적일 수 있으나 write-heavy index는 트리/DB index 등 다른 구조가 적합할 수 있다. comparator/key 계산 비용 및 순서의 일관성, 동시 변경 여부도 계약이다.
실행 근거: v3 pilots/w5-language-contracts/test_contracts.py는 길이 0~5, 값 -2~2의 정렬 조합과 target -3~3 전체에서 bisect_left와 결과 및 분할 조건을 비교했다. 252개 배열 × 7 = 1,764개 입력/타깃 조합이다. 실제 대형 워크로드 성능은 미검증.
