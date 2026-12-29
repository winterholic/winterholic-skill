# AWS: 예산 신호와 실제 비용/복구의 경계
AWS Budgets 공식 문서 S03(5–9,32행)는 비용/사용 추적·알림 및 조치 가능성을 설명하며 사용과 청구/알림 사이의 지연으로 임계 초과가 발생할 수 있다고 명시한다. 비용 경보는 보편적인 hard cap이 아니다.

## 비용 모델
서버리스 호출 요금만 VM과 비교하지 않는다. 실행 시간·메모리·동시성/idle·storage/IO·network·log/metric·backup·관리 인력을 합친 workload별 총비용. 실제 region, pricing, quota, 무료 범위 및 시간대별 사용을 확인. 예산은 owner와 예상치, anomaly, lifecycle/종료 정책을 포함. 자동 예산 조치가 실제 어떤 리소스/권한에 영향을 미치는지 별도 확인; 필수 업무를 자동 차단하는 위험도 고려.
## 복구
AZ/region/account의 장애 도메인과 service dependency, data/control plane, 복제 지연 및 복구 키·권한을 구분. multi-AZ가 논리 오류/계정 장애/데이터 손실을 모두 막지 않는다. managed DB의 실제 backup/restore, 사용자 요청 재개, queue replay 및 데이터 일관성을 RPO/RTO에 포함. 책임공유 범위는 서비스별 확인. 승인된 실험만 수행하며 권한 최소화와 비용 상한을 사전 검토.

## 검증
이번엔 실제 AWS 리소스, 비용 조회, quota, 예산 action 및 failover를 실행하지 않았다. 별도 환경의 비용 추정과 청구 검증, 복구 리허설을 후속 과제로 남긴다. 고정 50%/100% 알림보다 업무별 손실·대응 시점 기준.

## 근거 범위
2026-12-30 KST. docs/refactoring-plan-v2/evidence/deep-infra-20261230/의 실제 접근 범위·실행 결과 참조. 이전 전체 reference 감사 및 독립 A/B/C 미완료.
