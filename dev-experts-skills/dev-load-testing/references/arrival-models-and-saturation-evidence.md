# 부하의 도착 모델과 포화 증거
## 모델
closed workload는 제한된 사용자 수가 응답 후 다음 행동을 한다. 실제 사용자 행동이 이렇다면 적합할 수 있다. 일정 외부 arrival가 중요한 시스템에서 closed 모델은 느린 응답으로 새 요청이 감소해 포화를 숨길 수 있음. open model은 iteration 도착을 응답 시간과 분리하되 생성기 worker/CPU/socket/네트워크 제한으로 실제 scheduled arrivals를 놓칠 수 있다. [k6 Open and closed models](https://grafana.com/docs/k6/latest/using-k6/scenarios/concepts/open-vs-closed/). 예정/시작/완료/실패/drop과 대기시간을 구분.
## 설계
실제 사용자 작업 믹스, 데이터 크기/분포, cache cold/warm, burst/steady/soak, session/think time, background jobs/외부 API quota. 시스템과 generator의 환경/버전/CPU/메모리/네트워크, 오직 허가된 테스트 대상. ramp-up·plateau·종료/중단 조건, SLO 및 guardrail 사전 설정. p50/p95/p99와 표본 수/정의, error/timeout/drop 및 throughput. 평균도 용량 계산에 유용하며 tail만으로 모든 것을 평가하지 않는다.
## 판정
arrival 증가에 latency/queue/CPU/DB lock·connection·GC·I/O·GPU 및 downstream 비용의 상관을 관찰. knee/saturation, recovery, backlog drain. 성능은 기능/데이터 정합/응답 품질과 함께. 적은 표본의 p99 및 generator overload를 보고. 같은 입력·측정 정의에서 실제 재현. synthetic arithmetic은 k6 실행이나 운영 성능 증거가 아니다.
