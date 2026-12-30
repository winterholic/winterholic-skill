# 시스템 설계: 가정에서 용량과 실패 계약으로
2026-12-31 · 전문 판단
Fowler [Microservice Trade-Offs](https://martinfowler.com/articles/microservice-trade-offs.html) 검색 발췌: 모듈 경계와 분산 비용의 가중치는 시스템 맥락에 따라 다르다.
## 부하 모델
DAU가 아닌 실제 peak request rate, 읽기/쓰기 비율·payload·burst·동시 작업·업무별 SLO. 예: 100 RPS 평균 서비스 체류 0.2s이면 안정 상태 평균 in-flight 20; 400 RPS burst에서 처리량 200/s로 10초 지속하면 단순 backlog 2000건. Little 법칙의 정상 상태 조건과 queue/service time 구분. 100 RPS×2KB×86400=17.28GB/day(십진, 압축·복제·인덱스 제외). 요청당 여러 DB/외부 호출의 증폭까지 계산.
## 실패와 비용
각 경계의 deadline, concurrency cap, admission, 재시도·멱등성, 데이터 권위와 허용 stale 범위. 직렬 호출의 지연 예산을 배분하고 병렬 호출의 최댓값/공통 원인 영향을 측정; p95를 무조건 더하거나 평균으로 대체하지 않는다. 캐시/큐/샤딩/복제는 각각 병목에 대응하지만 invalidation·lag·hot partition·운영 복잡도를 만든다.
## 선택
작은 서비스는 단일 배포/DB가 기본 후보. 규제·데이터 격리·독립 팀·성장 시간·복구 목표가 다른 경우 분리 선행이 적합할 수 있음. 예상 규모 배수는 고정 법칙 아님. 비용·확장 lead time·되돌리기·실패 영향·관측 증거를 ADR에 연결한다. 합성 용량 계산과 실제 load/SLO/복구 실측 구분.
