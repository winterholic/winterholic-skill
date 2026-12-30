# 코드 리뷰: 실제 결함과 선호를 분리
2026-12-31 · 전문 판단
Google [Review standard](https://google.github.io/eng-practices/review/reviewer/standard.html), [What to look for](https://google.github.io/eng-practices/review/reviewer/looking-for) 검색 발췌 확인. code health 개선과 합리적으로 동등한 대안 수용, 비필수 nit 표시.
## 위험과 증거
변경 의도와 public contract, 데이터/권한/실패/동시성·운영 및 역호환. diff 외 호출부/설정/테스트/배포 경계 확인. finding은 위치, 조건, 실제 영향, 근거, 최소 개선과 검증. 재현/실행 증거, 코드에서 논리적으로 도출, 가설/추가 확인을 구분. 영향×가능성×복구 비용으로 severity; 새 결함과 기존 결함·범위 외 개선 분리.
## 사례
목록의 index key만 보고 무조건 blocker로 분류하지 않는다. 실제 재정렬 가능하고 입력 state가 잘못된 대상에 연결되면 재현 가능한 correctness finding. 정적 목록의 동등한 대안은 nit 또는 생략. 테스트 통과는 검증 범위 내에서만 근거.
## 검증
의도된 결함을 넣은 자체 diff/fixture로 precision/recall 및 false positive 확인; 같은 fixture를 만든 모델의 자체 채점만으로 독립 성능 증명 금지. 리뷰 시간은 품질과 tradeoff. 실제 PR·독립 리뷰 평가 미실행.
