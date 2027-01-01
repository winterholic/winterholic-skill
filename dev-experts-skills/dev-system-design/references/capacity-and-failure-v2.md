# 시스템 설계: 가정에서 용량과 실패 계약으로
2026-12-31 · 전문 판단
Fowler [Microservice Trade-Offs](https://martinfowler.com/articles/microservice-trade-offs.html) 검색 발췌: 모듈 경계와 분산 비용의 가중치는 시스템 맥락에 따라 다르다.
## 부하 모델
DAU가 아닌 실제 peak request rate, 읽기/쓰기 비율·payload·burst·동시 작업·업무별 SLO. 예: 100 RPS 평균 서비스 체류 0.2s이면 안정 상태 평균 in-flight 20; 400 RPS burst에서 처리량 200/s로 10초 지속하면 단순 backlog 2000건. Little 법칙의 정상 상태 조건과 queue/service time 구분. 100 RPS×2KB×86400=17.28GB/day(십진, 압축·복제·인덱스 제외). 요청당 여러 DB/외부 호출의 증폭까지 계산.
## 실패와 비용
각 경계의 deadline, concurrency cap, admission, 재시도·멱등성, 데이터 권위와 허용 stale 범위. 직렬 호출의 지연 예산을 배분하고 병렬 호출의 최댓값/공통 원인 영향을 측정; p95를 무조건 더하거나 평균으로 대체하지 않는다. 캐시/큐/샤딩/복제는 각각 병목에 대응하지만 invalidation·lag·hot partition·운영 복잡도를 만든다.
## 선택
작은 서비스는 단일 배포/DB가 기본 후보. 규제·데이터 격리·독립 팀·성장 시간·복구 목표가 다른 경우 분리 선행이 적합할 수 있음. 예상 규모 배수는 고정 법칙 아님. 비용·확장 lead time·되돌리기·실패 영향·관측 증거를 ADR에 연결한다. 합성 용량 계산과 실제 load/SLO/복구 실측 구분.

## v3: 부하의 단위와 SLO
요청 수만으로 비용을 나타내지 않는다. 요청 클래스별 도착률 λ_i, CPU time·DB query/lock/IO·응답 bytes·fanout·외부 호출 및 동시 자원을 분리. hot key·tail payload·batch/백필·cold cache·장애 시 재분배의 부하와 평시 평균을 비교. Little 법칙 L=λW는 안정된 관측 범위의 평균 관계이지 p95 또는 병목 처리량 공식이 아니다. 직렬 지연의 percentile을 기계적으로 합산할 수 없으며 병렬 fanout의 최대 응답 시간은 상관/공통 장애 영향을 받는다. SLI는 무엇을 분모로 삼는지(유효한 요청·완료·정확성/신선도), 기간과 사용자 기대를 정한다. 99.9% 시간 기반 가용성의 연간 8.76h는 365일 가정의 환산일 뿐 request success SLO나 계획 작업 허용시간과 동일하지 않다. p95만으로 deadline miss/오류·부분 결과·이상 구간을 숨기지 않는다.
capacity에는 정상뿐 아니라 peak 및 장애/배포로 줄어든 서비스 자원, 증가 추세와 실제 확장 lead time. 10배 선설계는 휴리스틱이며 비용이 큰 경우 조기 분리/용량 예약과 점진 개선을 비교. 병목이 CPU, DB lock, I/O, downstream quota, memory, queue 중 무엇인지 실제 trace·profile·부하에서 확인. 평균 QPS나 DB 종류만으로 샤딩/캐시/큐를 확정하지 않는다.
## v3: queue와 admission, 재시도
유입 λ가 지속 처리 μ보다 크면 무한 큐는 단순히 대기/메모리·만료를 늘린다. 큐는 burst를 완충하거나 비동기 작업의 계약을 제공하지만 처리량을 창조하지 않는다. backlog drain은 평시 신규 유입도 고려: 2000건, 서비스 200/s, 계속 유입 100/s이면 이상적 순감소 100/s→20초. batch/비용·실패·재시도·분포 제외한 가정. queue bound, max age/deadline, 우선순위/공정성, producer backpressure, reject/defer 및 client-visible 복구 계약. Google SRE는 과부하 시 자원 비용·요청 중요도·client-side throttling을 구분; 실제 사례의 K 값/우선순위 수는 우리 시스템의 보편 기본값이 아님. 유입량과 처리완료, drop, in-flight, queue oldest age, timeout/retry의 전체 비용을 관측.
각 호출 계층이 3 attempts를 수행하고 실패할 때마다 아래 계층을 전부 호출한다면 5계층의 최악 leaf attempts=3^5=243. 재시도 한 계층에 집중하면 같은 가정에서 3회. 모든 환경에서 실제로 243회가 발생하는 뜻 아님. 요청 deadline 전파, 남은 예산, 재시도 가능한 오류/멱등성·backoff+jitter/서버 retry-after 및 global retry budget, 과부하 시 빠른 거절과 재시도 억제를 함께 설계. 무한 반복이나 SLA 없는 queued success를 피한다. client cancellation이 downstream 작업을 실제로 중단하는지도 별도 확인.
## v3: 실제 개발 과제와 반례
[W3-C 실물](../../../docs/refactoring-plan-v3/pilots/distributed-sdk-contracts/README.md)의 이산 모델: tick당 400건×10 후 100건×10, service 200, capacity 600, arrivals-first 순서. 실제 Python 검증에서 총 5000=1600 rejected+3400 served+0 backlog. 유입을 그대로 무한 적재하는 대신 제한과 거절을 명시하는 사례. 처리 지연/공정성/실제 처리량을 측정한 것이 아니며 arrival/service tick 순서를 바꾸면 결과도 달라질 수 있다. retry 243/3은 수학적 가정의 assert만 실행했다. 실제 load test에는 open-loop arrival, burst/soak, 장애/복구, p50/95/99, offered/accepted/completed/error, 자원/queue age 및 timeout·retry까지 보고. closed-loop client의 대기 증가가 부하를 낮추거나 coordinated omission으로 tail을 가리는 조건도 확인. 운영 SLO/복구 인증 아님.
원전: https://sre.google/sre-book/handling-overload/ (resource/criticality/adaptive throttling 관련 절), https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/ (Builder Center redirect, retries·jitter 관련 본문), 2027-01-01 확인. 전체 책/기존 시스템 사례 재감사 및 실제 부하 미완료.
