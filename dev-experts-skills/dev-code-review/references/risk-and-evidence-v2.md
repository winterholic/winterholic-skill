# 코드 리뷰: 실제 결함과 선호를 분리
2026-12-31 · 전문 판단
Google [Review standard](https://google.github.io/eng-practices/review/reviewer/standard.html), [What to look for](https://google.github.io/eng-practices/review/reviewer/looking-for) 검색 발췌 확인. code health 개선과 합리적으로 동등한 대안 수용, 비필수 nit 표시.
## 위험과 증거
변경 의도와 public contract, 데이터/권한/실패/동시성·운영 및 역호환. diff 외 호출부/설정/테스트/배포 경계 확인. finding은 위치, 조건, 실제 영향, 근거, 최소 개선과 검증. 재현/실행 증거, 코드에서 논리적으로 도출, 가설/추가 확인을 구분. 영향×가능성×복구 비용으로 severity; 새 결함과 기존 결함·범위 외 개선 분리.
## 사례
목록의 index key만 보고 무조건 blocker로 분류하지 않는다. 실제 재정렬 가능하고 입력 state가 잘못된 대상에 연결되면 재현 가능한 correctness finding. 정적 목록의 동등한 대안은 nit 또는 생략. 테스트 통과는 검증 범위 내에서만 근거.
## 검증
의도된 결함을 넣은 자체 diff/fixture로 precision/recall 및 false positive 확인; 같은 fixture를 만든 모델의 자체 채점만으로 독립 성능 증명 금지. 리뷰 시간은 품질과 tradeoff. 실제 PR·독립 리뷰 평가 미실행.

## v3 판단 — 코멘트의 위험과 증거 강도
diff의 줄 수보다 신뢰 경계, 업무 불변식, 데이터 migration, 동시성, 공개 API/권한 및 비가역 효과를 먼저 추적. 코드가 바뀐 곳과 실제 caller/consumer가 달라서 회귀가 숨을 수 있다. 호출 경로·설정/feature flag·배포 순서를 확인하고 변경으로 새로 생겼거나 악화되는 결함인지 기존 부채인지 구분한다.
리뷰 코멘트는 위치 + 재현 조건 + 실제 영향 + 가능한 수정 방향. 확인된 결함, 근거 있는 위험 가설, 설계 질문을 구분한다. 예: 조건부 update의 비교 연산이 <로 바뀌면 stock과 주문량이 같을 때 주문이 거절됨; 작은 입력으로 재현 가능한 정확성 결함. 반면 단순 스타일 차이는 머지 blocker가 아니다. 리뷰어가 테스트를 실행하지 않았다면 실행으로 주장하지 않는다.
공용 probe에서 경계 mutant와 stale async state를 실제 재현. 독립 PR 리뷰/실제 조직의 lead time 비교는 NOT_RUN.
