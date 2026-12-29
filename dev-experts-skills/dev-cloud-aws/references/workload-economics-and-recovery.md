# 워크로드 경제성과 복구 목표
[AWS availability and recovery objectives](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel-availability-and-recovery-objectives.html)와 [REL13-BP01](https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp01.html)은 업무별 가용성/RTO/RPO 목표의 필요성을 설명한다. 특정 리전/서비스 SLA는 해당 버전의 공식 조건을 별도 확인.
## 선택과 비용
| 후보 | 적합한 조건 | 주의 |
|---|---|---|
| serverless | 간헐 작업·관리 부담 감소 | cold start/timeout/concurrency/로그 및 호출 비용 |
| managed DB | 운영 인력/복구 기능 | 비용·lock-in·실제 engine/확장 제약 |
| VM/container | 지속 부하·특수 실행 환경 | patching/backup/capacity 운영 책임 |
| multi-AZ/region | 장애 비용과 목표가 정당화 | 데이터 복제/일관성·전환·비용 증가 |
비용 = 요청/시간/메모리·저장·IO·전송·관측·backup 및 운영 인력. 실제 리전/가격/무료 범위는 공식 현재 가격 확인. 예산 경보는 지출 하드 캡이 아니다. quota/권한/태그·비용 소유자/cleanup과 실제 승인.
## 복구와 증거
서비스 dependency 및 data/control plane, AZ/region·계정·권한/복구 키의 실패 도메인. 복제와 독립 복원 구분, failover와 데이터 정합/사용자 흐름까지 시간 측정. 운영 변경·자원 생성/삭제 없이 설계/추정만 수행 가능하며 실제 환경 없는 비용/복구 보장 금지.
