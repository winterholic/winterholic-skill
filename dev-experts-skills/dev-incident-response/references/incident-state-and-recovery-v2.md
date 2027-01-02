# 장애 대응: 사용자 영향과 증거를 중심으로 회복
2026-12-31 · 전문 판단
Google SRE [Incident Response](https://sre.google/workbook/incident-response/), [Managing Incidents](https://sre.google/sre-book/managing-incidents/) 검색 발췌 확인. 조직 규모에 맞는 역할/지휘·타임라인·가설·훈련을 적용.
## 상태
detect→triage→mitigate→recover→verify→follow-up. 장애 선언 조건(영향/SLO/안전·데이터 손실 가능성), commander/ops/comms 역할과 권한, 단일 변경 소유자. 사용자 영향·발생/탐지 시각·현재 관측과 가설을 구분. 완화 우선이나 추가 데이터 손실/위험이 있는 조치는 안전 확인과 승인, 필요한 증거 보존.
## 가설과 회복
각 조치에 예상 관측·반증·중단/rollback 조건. 변경 하나씩 관측 가능한 단위, 동시 변경의 인과 혼동 피하기. health 정상과 실제 업무 결과·queue drain·원장 정합성·오류율 회복 구분. 재시작으로 증상이 사라져도 원인 확정 아님. 고객 공지는 확인/미확인 및 안전한 다음 행동.
## 사후
기여 조건·방어 실패·운 좋았던 점·탐지/복구 비용. action owner·기한·검증·재발 지표, blame-free와 책임 회피 구분. wave11은 합성 tabletop 상태와 완료 게이트 검사이며 실제 사고 대응/운영 변경 아님.

## v3 판단 — 복구 시점은 업무 결과로 선언
기존 Google SRE incident response 앵커. 장애 중에는 관측 사실·가설·조치·예상 효과·중단 조건을 분리한다. rollback이 DB migration 이후 불가능하거나 재시작이 volatile 증거/queue 작업을 유실시키면 먼저 안전한 우회·기능 제한·쓰기 중단 등 대안을 검토. 데이터 손상 또는 보안 사고는 증거 보존·접근 통제·격리와 사용자 영향의 우선순위를 지휘자가 조율하며 임의 삭제/복원을 하지 않는다.
health endpoint가 돌아와도 미처리 backlog, 잘못된 데이터, 중복 외부 효과, 특정 tenant의 장애가 남을 수 있다. mitigation(증상 완화), service recovery(사용자 과업), reconciliation(원장/부수효과 대조), follow-up을 별도 상태로 두고 확인 지표·담당·범위를 기록. 비가역 조치 및 권한/비용 경계를 확인한다.
로컬 artifact 복귀와 SQLite 복원은 일부 recovery 계약의 관찰이며 실제 incident tabletop/조직 대응/운영 시스템 복구는 NOT_RUN.
