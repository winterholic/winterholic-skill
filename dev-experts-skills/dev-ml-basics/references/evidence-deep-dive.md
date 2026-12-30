# ML: 평가에서 예측 시점에 사용할 수 있는 정보만 남긴다
scikit-learn 1.7/1.10 문서 검색 발췌 S04는 전처리 fit을 학습 데이터에 한정하고 평가에서는 동일 변환을 적용하며 pipeline이 누출 방지에 도움이 된다고 설명한다. pipeline 자체가 데이터 분할의 의미를 결정하지 않는다.
## 비교 설계
새 환자/장치/고객 예측은 group-disjoint, 미래 예측은 temporal/as-of split, 같은 사용자 미래 관측은 해당 배포 조건에 맞춘 설계. 필요하면 시간 격차와 group 조건을 동시에 검토. 예측 후에만 알 수 있는 feature, 전체 데이터 집계, 중복·파생 샘플의 split 간 혼재를 금지. hyperparameter/threshold 선택과 최종 holdout을 분리. baseline은 규칙, 단순 모델, 현재 운영 절차; 모델이 꼭 필요한지 먼저 비교한다.
드문 사건의 accuracy는 baseline prevalence와 오류 비용을 포함하지 않으면 오해 가능. precision/recall·PR curve, calibration, subgroup과 latency/비용을 함께 보고; threshold는 오류별 실제 손실과 수동 검토 용량으로 선택. 데이터 drift는 품질 저하의 가설이고 실제 label 지연과 결과를 검토.
## 실물
설치 scikit-learn 1.8.0 StandardScaler train=[0,2]로 fit 후 holdout 100의 변환값 99, GroupKFold 3개 fold에서 group 교집합 없음. 모델 학습 성능이나 운영 일반화, 배포 품질을 입증하지 않음.

근거와 범위: `docs/refactoring-plan-v2/evidence/deep-science-20261230/`. 기존 전체 reference 검증과 독립 평가 미완료.
