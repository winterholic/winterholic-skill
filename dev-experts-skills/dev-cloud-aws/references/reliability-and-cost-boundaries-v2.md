# AWS: 복구 목표와 비용을 함께 설계
2026-12-31 · 전문 판단
공식 [Availability and recovery objectives](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel-availability-and-recovery-objectives.html), [Reliability pillar](https://docs.aws.amazon.com/wellarchitected/latest/framework/reliability.html) 검색 발췌 확인. 가용성 목표와 RPO/RTO를 업무 영향에 맞춰 결정.
## 서비스 선택
관리형 서비스는 운영 책임 일부를 이전하지만 데이터 모델/권한/백업/설정의 책임까지 사라지지 않는다. EC2/컨테이너/서버리스의 workload, startup, 지속 시간, 네트워크, 운영 역량 비교. 단일 AZ/다중 AZ/리전의 실패 범위와 실제 의존 서비스의 가용성. 높은 가용성이 곧 DR 아님. 데이터 플레인과 control plane 의존 구분.
## 비용
사용 시간·요청·저장·복제·전송·관측 비용과 peak/sustained 부하. 가상 예: 월 1000시간×0.05 + 저장 100GB×0.10 = 60(가상 통화, 실제 AWS 가격 아님), 전송/로그/백업 별도. 예산 알림은 지출 자동 중단 보장이 아니며 quota도 업무별 제한으로 확인. 실제 리전/요금/계약/서비스 기능은 사용 시점 공식 문서 확인.
## 검증
least privilege와 운영 책임, IaC/승격, 의존 실패·복원·scale·rollback, 실제 청구서와 사용량 대조. 이번 실제 AWS 계정/리소스/장애·가격 검증 미실행.

## v3 판단 — 가용성과 재해 복구, 비용 상한을 별도로 본다
AWS Well-Architected reliability의 기존 앵커를 적용. Multi-AZ는 특정 AZ 장애 내성을 개선하는 선택이지 실수 삭제·계정 침해·리전 장애·데이터 손상을 모두 해결하지 않는다. 업무별 RTO/RPO, control plane 접근 실패, DNS/인증/키 등 공통 의존, 복원 시 필요한 설정·권한을 검토한다. managed 서비스에서도 backup retention·restore와 애플리케이션 수준 일관성은 책임 계약에 남는다.
budget 알림은 일반적인 하드 비용 상한이 아니다. 사용량 보고 지연, 오토스케일, 로그/전송/복제 비용과 종료되지 않은 실험 자원을 분리. 서비스별 quota/실험 리소스 수명·비용 알림·승인된 중단 정책으로 실제 blast radius를 제한한다. OIDC 역할 trust policy는 repo/환경 등의 대상 조건과 최소 권한 검토.
실제 AWS 계정 접근·가격·장애 주입·배포 없음. 로컬 DB 복원 시험은 복구 목표를 분해하는 예시이며 AWS 검증으로 계산하지 않는다.
