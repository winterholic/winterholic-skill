# 기술 전략은 역량과 전환 비용의 배분이다
2026-12-31 · 전문 판단
DORA [delivery metrics](https://dora.dev/guides/dora-metrics/) 및 [history](https://dora.dev/insights/dora-metrics-history/) 검색 발췌 확인: four keys에서 five-metric 모델로 진화. 팀/서비스 맥락이 다른 수치를 섞어 개인 평가하지 않는다. 배포 속도와 실패·회복·재작업을 함께 관측한다.
## Build / Buy / Partner
제품 차별화·규제/데이터 경계·팀 역량·time-to-value·장기 TCO·vendor lock-in·수출/삭제·fallback 및 전환 비용. 가상 24개월 자체 제작 초기 60+월 4×24=156; 외부 도입 초기 10+월 7×24+이관 20=198. 숫자는 가정이며 품질, 일정, 운영 리스크 별도 비교. 비용만 낮다고 선택하지 않는다.
## 기술 부채
결함, 유지 비용, 기능 변경 마찰, 안전 위험과 불확실성 분리. 오래된 코드라는 이유만으로 재작성하지 않는다. 반복 장애·변경시간·결함률의 증거, 작은 개선의 기회비용, migration/rollback 경로. 중요 위험은 기한과 owner 지정.
## 조직 설계
팀 간 의존·대기·인지부하와 제품 소유권. 작은 조직에 플랫폼 팀 강제 금지. 전략 결정은 ADR/성공 조건/되돌리기 조건으로 기록하고 구현은 개발 전문가와 연결. 실제 도구/조직 성과 미검증.

## v3: 기술 조직과 투자 결정의 단위
팀 설계는 인원수만 아니라 제품의 가치 흐름, 책임 경계, 데이터·운영 의무, 필요한 전문성, 다른 팀을 기다리는 시간과 인지부하를 고려. Team Topologies의 네 유형과 협업/서비스 소비/촉진은 구조 가설의 어휘이지 조직도 복제 요구가 아니다. 플랫폼의 고객은 내부 팀이며 셀프서비스·문서·지원 및 실제 변경 리드타임을 확인; 표준화가 복잡한 승인 절차를 추가하면 오히려 흐름 악화. 초기 CTO가 제품 탐색/기술 검증을 직접 하는 것과 확장 단계에서 팀의 의사결정을 모두 독점하는 것을 구분. Span 모델은 인원 수용량의 예시. `org_sizing.py`는 span 1 이하를 거부해 기존 비종료 결함을 제거. 기존 root CTO를 제외한 동일 span의 균형 계층 가정: 40명, span6이면 7+2=9명 추가 관리 노드, root 제외. 7명에서도 같은 모형은 2노드; 실제 한 명/겸임 관리 또는 다른 span이 적합할 수 있다. arbitrary reporting tree의 최소 인원 증명 아님. [실행 사례](../../../docs/refactoring-plan-v3/pilots/operations-decision-contracts/README.md).
Build/buy/partner는 기능의 차별성 외에 시점별 현금과 운영·전환 비용, 데이터 권리/portability, vendor 장애·종료·가격 변화, 실제 품질과 인력의 기회비용을 비교. 기존 소프트웨어의 변경 마찰·장애와 신규 개발의 위험을 기록. 리팩토링은 개선할 구체적인 비용/위험과 검증 방법이 있을 때 가치; 오래됐다는 이유로 재작성하지 않는다. 이전·신규 경로 공존, 데이터 정합·호환·롤백과 중간 단계 위험 포함. 안전/규제 필수 작업은 점수 경쟁으로 밀어내지 않음.
DORA 현행 다섯 지표는 change lead time(commit→production), deployment frequency, failed deployment recovery time(실패한 배포에서 회복), change fail rate(즉각 개입 필요한 배포 비율), deployment rework rate(운영 사고로 발생한 비계획 배포 비율). 실패율과 재작업률의 분자/분모·서비스 경계를 명시하고 일반 장애 MTTR와 실패 배포 복구를 혼용하지 않는다. 제품별 deployment event와 환경, 여러 commit이 묶인 배포, rollback/hotfix 및 관측창. 실패가 없을 때 recovery N/A이지 0으로 최고 성과 처리 금지. 배포 횟수를 올리기 위해 의미 없는 변경을 만들거나 개인의 생산성 순위로 적용하지 않는다. 고객의 가용성/품질과 실제 업무 효과는 별도. 출처 https://dora.dev/guides/dora-metrics/ 및 https://teamtopologies.com/key-concepts 관련 본문 직접 확인(2027-01-02). 실제 조직·배포 원장/TCO/원저작 전체 미검증.
