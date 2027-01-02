# 분석의 단위와 증거
공식 pandas [merge guide](https://pandas.pydata.org/docs/user_guide/merging.html) 검색 발췌: validate로 결합 키 유일성 검사, many-to-many는 조합 행 증가. 설치 버전의 null join 동작 확인.
## 분석 계약
행의 의미, 모집단/표본·기간·단위·수집 범위, 포함/제외와 데이터 수정 이력. 결측은 미관측/해당 없음/실패/실제 0을 구별. 평균/중앙값/분위수·분모·극단값과 분포. join 전후 행 수와 키 중복/미매칭·합계를 대조. 예: 주문 100,200에 첫 주문 item 두 건을 붙이면 400으로 부풀 수 있다. order grain 합은 300. 금액 DISTINCT로 고치면 동일 금액의 별도 주문이 사라짐.
## 추론
그룹별 구성 변화와 전체 집계의 역전, 계절/선택 편향. 실험·관측 연구 구별; 인과 주장에는 식별 가정. 반복 분석은 고정 input/version/seed와 명시적 변환, 결과 lineage 및 independent holdout. 노트북 재실행·출력만으로 원본의 대표성 증명 불가. fixture는 합성 pandas merge 검증, 실제 사업 데이터 미사용.

## v3 판단 — 적용 조건과 실패 반례
pandas merge는 null key끼리 매칭될 수 있어 SQL과 다르다. 주문 1,2 금액 각 100, 첫 주문 item 두 건과 두 번째 한 건을 join하면 300으로 부풀고 SUM(DISTINCT amount)는 100으로 과소 집계한다. 주문 grain에서 합산하거나 배분 정책 적용. join 키 유일성·미매칭·coverage·필터 위치를 확인하고 validate로 예상 관계 검사. 관찰 연구의 상관/인과를 분리; cohort·시간·선택 편향과 대체 설명 기록.
