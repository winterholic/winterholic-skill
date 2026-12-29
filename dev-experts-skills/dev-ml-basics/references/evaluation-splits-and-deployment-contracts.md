# 평가 분리와 운영 계약
[scikit-learn common pitfalls](https://scikit-learn.org/stable/common_pitfalls)와 [cross validation](https://scikit-learn.org/stable/modules/cross_validation.html): 전처리/특징 선택은 학습 fold에서만 fit하고 검증에는 같은 transform을 사용. 독립 test는 선택 과정에서 보호. 데이터 단위가 사용자/기기/시간인 경우 random row split이 실제 배포 조건을 모사하지 못할 수 있다. group/time split과 as-of availability 확인.
## 모델 선택
규칙·단순 통계 baseline, 목표 오류 비용/latency, feature availability, 학습/운영 분포 차이. classification accuracy와 precision/recall/PR, threshold/calibration, regression absolute/squared error 및 subgroup. 불균형이나 드문 사건의 분모 명시. threshold 선택과 최종 holdout을 분리. 높은 점수라도 이용 가능한 특징의 비용/권리·실패 모드가 부적절하면 선택하지 않는다.
## 운영 검증
모델·전처리·schema·version의 일치, 결측/unknown category/범위, drift와 label 지연, fallback·rollback·비용. 합성 시점/그룹 분리와 누출 없는 preprocessing 검증은 해당 계약만 확인. 실제 모델 학습/독립 데이터 없이 성능 향상 주장 금지.
