# 모델은 일반화와 의사결정 비용으로 평가한다
scikit-learn [Common pitfalls](https://scikit-learn.org/stable/common_pitfalls) 검색 발췌: 전처리 fit은 train에만, Pipeline은 fold별 전처리와 누출 방지에 도움. Pipeline 자체가 잘못된 split/feature leakage를 모두 막지는 않는다.
## 검증 설계
prediction time에 알 수 있는 feature만 사용. 시간 순서/동일 사람·계정/장치·문서 가족 등의 의존성에 따라 temporal/group split, validation과 최종 holdout 분리. 단순 baseline, threshold 선택은 validation에서 하고 holdout 한 번. 예: 1000건 중 positive 10; 모두 negative면 accuracy 99%이지만 recall 0. confusion matrix, PR-AUC/ROC-AUC, calibration, 비용/coverage 및 subgroup.
## 배포
threshold는 false positive/negative 비용 및 실제 prevalence에 맞춤. 추론 latency/메모리, drift와 라벨 지연, rollback, 인간 검토/abstain. 실험 결과를 업무 성과로 과장 금지. fixture는 합성 split/pipeline과 불균형 반례; 실제 일반화 및 운영 drift는 미검증.

## v3 판단 — 적용 조건과 실패 반례
[scikit-learn common pitfalls](https://scikit-learn.org/stable/common_pitfalls). 동일 사용자/문서가 random split 양쪽에 들어가면 독립 검증이 아니다. 예측 시점 이후 확정되는 변수와 전체 기간 집계는 pipeline에 넣어도 leakage. group/time split, train-only fit, validation threshold, 독립 holdout 분리. positive 10/1000에서 all-negative accuracy=.99 recall=0; 오류 비용·prevalence 변화·calibration·subgroup 평가. label delay와 운영 drift 별도.
