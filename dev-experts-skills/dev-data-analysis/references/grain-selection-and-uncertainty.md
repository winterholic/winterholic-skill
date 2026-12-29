# 분석의 grain과 선택 편향
## 질문과 데이터
대상 모집단/기간/단위, event vs user vs order, 분자/분모, 중복·revision·missingness·timezone·currency를 정의. 관측된 행이 전체 모집단을 대표하는지 확인. 0, 결측, 적용 대상 아님을 구분. 집계/조인 전후 row count와 key uniqueness, 합계 보존. 평균의 평균은 그룹 크기 가중에 따라 전체 평균과 달라진다.
## 해석
분포·outlier·층별 변화와 전체 변화의 차이. survivorship, selection, measurement bias; correlation과 causal inference의 구분. 표본 크기/신뢰구간과 실질 효과, 민감도. 단일 지표에서 원인을 추정하지 않는다. 데이터 변환은 pandas 등 실제 버전/타입의 의미 확인, 원본 보존과 재현 가능한 쿼리/코드.
## 실제 예제
작은 두 그룹의 합계/가중 평균, duplicate join 및 missing 분모를 독립 계산으로 대조. 수치의 정확성과 의미를 분리하고 상충 결과를 숨기지 않는다. 실제 원천 데이터/표본설계 없이 인과나 대표성 입증 금지.
