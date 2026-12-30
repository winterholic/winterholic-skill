# 사용률과 포화: 같은 기능에서만 성능 개선이라고 말한다

Brendan Gregg USE(S05, Summary/Does Low Utilization Mean No Saturation?)는 자원별 이용률·대기/포화·오류를 함께 점검하며 장기 평균이 짧은 포화를 가릴 수 있음을 설명한다. 모든 병목을 한 방법으로 찾는 것은 아니다. CPU 평균이 낮아도 특정 코어·락·worker pool·I/O·GPU가 포화될 수 있다.

## 진단의 분기
| 관찰 | 후보 | 비교 증거 |
|---|---|---|
| CPU 평균 낮고 응답 느림 | queue·I/O·락·짧은 spike | wall/off-CPU trace, per-core, queue |
| CPU 높고 throughput 증가 | 정상 활용 또는 포화 | 처리율·대기·오류·headroom |
| 메모리 증가 | cache/retention/leak | 반복 작업 후 안정화, allocation·footprint |
| p99 상승 | 특정 요청군, fanout, 재시도 | 동일 분모의 slice·시간 구간·trace |
| 성공 latency 감소 | 실제 개선 또는 빠른 실패 | 성공률·업무 정합·출력 품질 |

같은 workload 및 성공 계약의 p50/p95/p99와 실패율을 비교. 열린 도착률과 닫힌 동시 사용자 부하의 의미를 구분한다. 느린 요청 동안 새로운 부하가 만들어지지 않는 측정은 지연을 과소평가할 수 있다. 샘플 수·타임아웃/실패·기간·실제 부하를 명시.
core_contracts.py는 합성 두 요청의 빠른 실패와 핵심 slice 회귀를 검출한다. 실제 latency benchmark나 유의성 검정은 아니다. 시각적·대화적·업무적 품질 parity를 별도의 평가로 보존한다.

## 근거 범위
2026-12-30 KST. 공식 문서 및 관련 글의 실제 확인한 부분만 반영. 출처 ID·범위: docs/refactoring-plan-v2/evidence/deep-core-20261230/source-registry.tsv. 기존 모든 참고문헌·독립 A/B/C·운영 성능은 미검증. 자체 예제와 원문 사실을 구별한다.

## 2차 실행 검증 (2026-12-30)
동일 데이터/결과에 대해 20회 교대 측정한 raw 샘플을 보존했다. 10개 쿼리 묶음의 중앙값 40.835ms 대 0.395ms는 강제 스캔/인덱스 비교의 한 사례. 전체 시스템 속도나 스킬 효과의 개선율로 사용하지 않는다. [실제 실행 근거 및 제한](../../../docs/refactoring-plan-v2/evidence/phase2-dev-runtime-20261230/audit.md). 독립 A/B/C 및 최종 수락은 미완료.
