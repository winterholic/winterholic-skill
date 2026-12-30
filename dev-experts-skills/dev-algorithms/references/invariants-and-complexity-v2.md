# 알고리즘: 입력 계약·불변식·비용
기존 CLRS/알고리즘 원전 앵커 유지(전문 재열람 없음).
## 선택
입력 크기/분포·메모리·읽기/쓰기 비율·안정 순서·근사 허용. hash lookup은 기대 비용이며 worst case/메모리·정렬 필요 여부; sorted array와 binary search는 조회 O(log n), 삽입 비용 O(n). heap은 top-k에 적합, 전체 정렬의 단순성도 고려. 숨은 복사·문자열 연결·DB/network 호출을 비용에 포함.
## 정확성
pre/postcondition, loop invariant, 종료, duplicate/empty/negative/extreme. binary lower_bound는 반열린 [lo,hi), 답이 포함된 구간을 줄이고 반환 위치의 이전 값은 target 미만, 이후 첫 값은 target 이상. 구현 언어 overflow 확인. 그래프는 방향/가중치/음수/연결성에 따라 탐색 선택.
## 검증
작은 입력 exhaustive oracle와 고정 seed randomized differential, edge/property test, 실제 규모에서 시간/메모리 측정. fixture는 Python 표준 bisect와 자체 lower_bound의 결과 비교; 실제 성능 측정 아님.
