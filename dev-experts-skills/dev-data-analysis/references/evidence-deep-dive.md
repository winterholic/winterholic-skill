# 데이터 분석: join과 분모의 계약을 결과에 남긴다
pandas merge API S06 68–70행은 양쪽 null key끼리 매칭되는 점이 SQL의 일반적인 join과 다르다고 경고한다. merging guide S06b 검색 발췌는 validate로 key uniqueness를 검사하는 기능을 설명한다.
## 분석 설계
left grain이 주문이라면 right의 1:N 관계를 추가할 때 row 수와 금액을 독립 검산. 주문 2건 각 100, 오른쪽 key 1의 두 행과 key 2의 한 행을 merge하면 300이 된다. expected cardinality를 validate로 검토하되 실제 업무 관계가 1:N이면 right pre-aggregation이나 별도 grain을 설계한다. NULL key의 정책을 missing/unknown/not applicable로 구분하고 불필요한 매칭을 하지 않는다. group 평균을 전체 평균으로 쓰려면 그룹 크기와 분석 목표를 고려. missing 제외 전후 분모와 선택 편향, 결측 메커니즘·민감도 기록. dropna가 항상 틀리거나 항상 안전한 것은 아니다.
버전별 dtype, nullable 값, timezone, copy semantics를 설치 환경에서 확인. source file identity/row/key/변환과 결과를 재현. 수치 재현은 원인 해석과 별도다.
## 실물
pandas 2.2.3: merge 합계 300, one_to_one 검증 예외, NULL key 1건 매칭. 문서의 버전과 실제 실행 버전을 구분. 원천 데이터 및 제품 의사결정 검증 미실행.

근거와 범위: `docs/refactoring-plan-v2/evidence/deep-science-20261230/`. 기존 전체 reference 검증과 독립 평가 미완료.

## 2차 실행 검증 (2026-12-30)
pandas 실물 데이터프레임에서 조인 fanout 300(원래 합 200), one_to_one 검증의 실패, 결측과 0의 구별을 확인했다. 실제 업무의 grain·누락 정책·조인 의도·분모를 먼저 고정하고 기대 결과 및 반례를 검증한다. [실제 실행 근거와 제한](../../../docs/refactoring-plan-v2/evidence/phase2-dev-science-infra-20261230/audit.md). 스킬 효과 및 독립 A/B/C 검증은 미실시.

## P-D 학습 실물 파일럿 (2026-12-30)
그룹별 합계·숫자 관측 수·평균을 실제 스프레드시트 수식과 Python 산술로 대조했다. 그룹 데이터 전체가 결측이면 합계 0과 평균 미관측을 구분한다. 알려진 0은 분모에 포함하고 누락은 제외한다. 합성 데이터 및 입력 변화 검증이며 실제 결측 메커니즘 또는 분석 성과 입증은 아니다. [실행 근거 및 한계](../../../docs/refactoring-plan-v2/evidence/phase3-pilot-d-learning-20261230/audit.md). 독립 A/B/C 및 최종 수락 미실행.
