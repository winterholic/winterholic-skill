# 메시지 큐: backlog의 시간과 처리 보장의 경계

Kafka 공식 최신 design 경로는 redirect 및 도구 요약만 확인되어 delivery semantics 관련 본문 근거를 이번 pass에서 확정하지 않았다(S04). 보장 세부는 설치 버전의 producer/consumer/broker 및 sink 문서로 재검증한다.

## 운영 가능한 계약
도착률 100/s, 소비율 150/s, backlog 6000이라면 이상적인 순감소는 50/s이고 drain은 120초. arrival/service rate가 계속 변하면 이 산식은 예측의 출발점일 뿐이다. lag 수치만 낮아도 oldest message age가 업무 deadline을 넘을 수 있다. partition/key skew, retry 부하, consumer rebalance, downstream saturation, poison event의 반복 비용을 측정.
work queue는 처리·ack·재시도, event log는 retention·offset·replay 관점이 다르다. DB queue는 transaction 경계가 가까울 때 유용하지만 polling/lock/vacuum·청소·독립 장애 도메인을 따져야 한다. 도구 선택에 고정 worker 수 임계를 쓰지 않는다.
ack 전에 업무 commit 성공 후 process 종료되면 재전달될 수 있다. 처리 ID와 동일 payload의 중복/충돌, durable receipt, 완료 이후 ack의 정확한 경계, consumer offset과 외부 저장을 비교. 특정 broker의 exactly-once 범위가 존재하더라도 다른 저장소·외부 작업까지 보장한다고 확대하지 않는다.
DLQ의 알림 심각도는 업무 위험·age·rate·recovery SLA에 맞춘다. 자동 redrive 전에 원인과 replay semantics, 외부 effect, ordering을 확인한다.

## 검증
data_runtime_contracts.py의 backlog 산술·중복 ledger는 순수 모델. 실제 broker, partition/rebalance, ack failure, worker 장애, 데이터 재처리 및 sustained load는 NOT_RUN.

## 근거 범위
2026-12-30 KST. 실제 반환된 원전 부분, 미검증 항목과 실행 증거는 docs/refactoring-plan-v2/evidence/deep-data-20261230/에 기록. 전체 기존 참고문헌 및 독립 A/B/C 미검증.
