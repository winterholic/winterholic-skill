# 장애 대응: 사용자 영향과 증거를 중심으로 회복
2026-12-31 · 전문 판단
Google SRE [Incident Response](https://sre.google/workbook/incident-response/), [Managing Incidents](https://sre.google/sre-book/managing-incidents/) 검색 발췌 확인. 조직 규모에 맞는 역할/지휘·타임라인·가설·훈련을 적용.
## 상태
detect→triage→mitigate→recover→verify→follow-up. 장애 선언 조건(영향/SLO/안전·데이터 손실 가능성), commander/ops/comms 역할과 권한, 단일 변경 소유자. 사용자 영향·발생/탐지 시각·현재 관측과 가설을 구분. 완화 우선이나 추가 데이터 손실/위험이 있는 조치는 안전 확인과 승인, 필요한 증거 보존.
## 가설과 회복
각 조치에 예상 관측·반증·중단/rollback 조건. 변경 하나씩 관측 가능한 단위, 동시 변경의 인과 혼동 피하기. health 정상과 실제 업무 결과·queue drain·원장 정합성·오류율 회복 구분. 재시작으로 증상이 사라져도 원인 확정 아님. 고객 공지는 확인/미확인 및 안전한 다음 행동.
## 사후
기여 조건·방어 실패·운 좋았던 점·탐지/복구 비용. action owner·기한·검증·재발 지표, blame-free와 책임 회피 구분. wave11은 합성 tabletop 상태와 완료 게이트 검사이며 실제 사고 대응/운영 변경 아님.
