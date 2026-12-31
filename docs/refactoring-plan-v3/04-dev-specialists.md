# 04 — DEV 92: 개발 지식 심층화와 실제 기술 검증
기존 [04 계획](../refactoring-plan-v2/04-dev-experts.md), [24 스킬별 workpacks](../refactoring-plan-v2/24-dev-workpacks.md)의 92개 세부 작업을 재사용한다. 다음은 v3 추가 깊이 및 실물 조건. 기술 분야별로 API 사용법을 넘어 메커니즘·버전·선택·실패·비용을 학습할 수 있어야 한다. 공식 문서/언어 사양·구현 코드·기술 저서·실제 engineering blog/postmortem·비판적 자료를 교차 확인한다. 소스 변경/실제 외부 시스템 테스트는 허가된 자체 fixture에서만.

## A. 언어·런타임 및 백엔드
| 스킬 | 심층 전문 축 | 재현/검증 |
|---|---|---|
| dev-python | CPython 객체/참조·GC·GIL/free-threaded, async/cancellation·typing·프로파일 | interpreter별 CPU/I/O·자원 해제·비동기 취소·memory profile |
| dev-typescript | inference, conditional/mapped/variance, public types, runtime schema, compiler cost | strict compile와 negative type tests·실제 라이브러리 consumer |
| dev-javascript | event loop/realm·GC·엔진 최적화, async·module boundary | Node/browser 버전별 event order·메모리·프로파일 |
| dev-java | JVM/JIT/GC·JMM·virtual threads·API 계약 | 실제 JDK/GC 로그·JMH/경합·thread lifecycle |
| dev-go | scheduler/GMP·GC/escape·channel·context·race | Go test/race/pprof, 실제 취소/메모리 |
| dev-rust | ownership/lifetime·trait·async/pin·메모리·unsafe 경계 | cargo test/compile-fail·벤치, 공식 안전 계약 |
| dev-sql | relational semantics·NULL·window·join·plan·isolation | 실제 쿼리/데이터 skew·EXPLAIN 및 제약 |
| dev-c-cpp | object lifetime·ABI·RAII·memory model·cache·compiler | 컴파일러별 sanitizer/테스트·벤치 |
| dev-csharp-dotnet | CLR·GC·Span/async·DI scope·runtime | .NET test/diagnostics·GC/consumer |
| dev-kotlin | coroutine semantics·structured concurrency·JVM/Native 차이 | coroutine test/취소·실제 컴파일 |
| dev-fastapi | ASGI/Starlette·dependency/lifespan·serialization·DB transaction·worker/pool | 실제 FastAPI+DB/streaming/cancel·prod-like load |
| dev-django | ORM/queryset·middleware·transaction·migration·async | 실제 Django+DB·query counts·rollback |
| dev-spring | container/Bean lifecycle·proxy/weaving·transaction propagation·reactive/context·AOP | 실제 Spring context+DB, self-invocation·rollback·pool 경계 |
| dev-spring-jpa | persistence context/dirty checking·flush·fetch plans·locking·Hibernate internals | 지원 Hibernate/DB별 N+1/flush/pagination/동시성 |
| dev-nestjs | DI/module lifecycle·request pipeline·adapter·scope·error | 실제 Nest build/HTTP test·scope/부하 |
| dev-concurrency | 메모리 모델·경합·교착·backpressure·취소·ownership | 해당 언어의 실제 경합/순서/자원 회귀 |
원전 후보: 언어 사양·런타임/컴파일러 공식 구현/문서, Effective Java 등 관련 장, Martin Kleppmann·Gregg 등. 기존 최신성 표기와 지원 버전의 차이를 검사. C++/Rust 등 실제 컴파일하지 않은 결과를 Python 예제로 대체 금지.

## B. 아키텍처·데이터·분산 16종
| 스킬 | 연구/실물 |
|---|---|
| dev-system-design | workload/SLO·queueing·capacity·실제 대규모 설계와 장애 사례; 성능 모델 vs 부하 |
| dev-ddd | Evans/Vernon·aggregate/invariant·context mapping·조직/비용; CRUD/복잡 도메인 대조 |
| dev-clean-architecture | dependency rule·vertical slice·모듈/테스트 비용; 여러 규모 동일 변경 |
| dev-msa | 경계·독립 배포·데이터 권위·조직/운영 비용; modular monolith vs services |
| dev-design-patterns | 패턴의 원래 문제·대안·언어별 흡수·과잉 추상화; 실제 refactor |
| dev-distributed-systems | consistency·failure detector·consensus·시간/분할·실제 복구; 허가된 로컬 복수 노드 |
| dev-event-driven | outbox/inbox·schema evolution·재생·순서/중복·관측; 실제 broker/DB |
| dev-rest-api-design | HTTP semantics·cache/conditional·error/compatibility·pagination; 실제 consumer |
| dev-api-integration | deadline·retry·idempotency·webhook·reconciliation; 모의 provider와 장애 |
| dev-postgres | MVCC·lock·planner/statistics·index/vacuum·replication/PITR; 실제 PG 다중 연결/plan |
| dev-redis | 데이터 구조·atomicity·eviction/persistence·cluster/replication; 실제 Redis 메모리/실패 |
| dev-database-modeling | 관계/문서·불변식·정규화·migration·시간 모델; 동일 workload 대안 |
| dev-mongodb | document modeling·atomicity·aggregation/index·sharding; 실제 Mongo |
| dev-search | analyzer/한국어·ranking·index/reindex·query relevance; 실제 검색 데이터 |
| dev-messaging-queue | Kafka/RabbitMQ 차이·delivery·consumer lifecycle·lag·replay; 실제 broker fixture |
| dev-data-engineering | 데이터 grain·freshness/coverage·CDC·revision·late data·lineage; 재수집/백필 |
실제 운영 사례의 출처와 조건, 실패한 아키텍처의 이유를 분리. DDD/MSA/clean architecture를 무조건 도입하지 않는다. 실제 framework/DB/분산 런타임에서 실행이 불가능하면 BLOCKED; SQLite는 축소 계약 예제일 뿐 PG/분산 검증 아님.

## C. 프론트·클라이언트 8종 및 품질 8종
| 스킬 | 연구/실물 |
|---|---|
| dev-react | render/commit/reconciliation·identity·effects·scheduler·SSR·profiling; 실제 React app |
| dev-nextjs | RSC/boundaries·routing/cache/streaming·server action·deploy semantics; 실제 prod build |
| dev-css-tailwind | cascade·intrinsic sizing·layout/render·responsive·token/source detection; 실제 화면 |
| dev-vue | reactivity·scheduler·composition·SSR/hydration; 실제 Vue build |
| dev-mobile-flutter | rendering pipeline·state/isolates·frame lifecycle; 실제 release-like device |
| dev-mobile-react-native | native bridge/new arch·list/performance·lifecycle; 실제 device |
| dev-electron-desktop | process/IPC·memory·packaging/update·OS integration; 실제 desktop |
| dev-browser-extension | MV3 lifecycle·permissions·UI/worker persistence; 자체 extension 환경 |
| dev-testing | oracle·test design·property/contract/integration·flakiness; 결함 심은 실제 fixture |
| dev-tdd | feedback loop·characterization·legacy/visual 대안; 기존 코드 보존 |
| dev-performance | profiling/latency distributions·CPU/memory/I/O·benchmark bias; 실측 |
| dev-load-testing | open/closed models·coordinated omission·SLO·failure; 허가된 자체 load |
| dev-code-review | severity/impact·false positives·intent·evidence; 실제 diff 비교 |
| dev-refactoring | behavior preservation·seams·변화 비용·rollback; 실제 코드 전후 |
| dev-legacy-code | characterization·dependency isolation·단계적 이동; 기존 계약과 버그 구분 |
| dev-error-logging | structured logs/trace·sampling·개인정보·운영 질문; 실제 관측·재현 |
순수 DOM fixture를 React/Next/Vue 회귀라고 부르지 않는다. CSS/렌더 품질은 BIZ 디자인과 역할을 분리하되 실물에서 기능+미감을 함께 확인한다.

## D. 인프라·운영 15종
| 스킬 | 연구/실물 |
|---|---|
| dev-docker | image/cache/layers·runtime/process/volume·resource; 실제 build/run |
| dev-linux-ops | kernel/process/cgroup/systemd·I/O·logs; 안전한 local sandbox |
| dev-cicd | artifact provenance·cold/warm cache·promotion/rollback; 격리 pipeline |
| dev-nginx | proxy/timeout·buffer/stream·connection; local routing tests |
| dev-monitoring | SLI/SLO·burn rate·cardinality·alert quality; 모의 시계열/incident |
| dev-networking | TCP/IP·DNS/TLS·flow/congestion·diagnosis; 자기 환경 관측 |
| dev-backup-dr | RPO/RTO·restore dependencies·PITR·복구 훈련; 실제 복원 |
| dev-kubernetes | scheduler/probe·resource/PDB·rollout·failure; local cluster |
| dev-cloud-aws | 서비스 선택·failure domain·비용·IAM; 공식 모델/허가된 실험 |
| dev-iac | state/locking·drift·migration·rollback; 격리 plan/apply |
| dev-virtualization | VM/LXC·I/O/memory·snapshot vs backup; 지원 환경 |
| dev-storage-nas | RAID/ZFS·scrub/resilver·SMB/NFS·failure; 안전한 가상 저장소 |
| dev-dns-domain-email | TTL/negative cache·SPF/DKIM/DMARC·전파; local/공식 자료 |
| dev-incident-response | 장애 타임라인·impact·mitigation·검증·postmortem; 실제 공개 사고 |
| dev-cron-scheduling | DST·missed runs·idempotency·expected observation; virtual clock |
실제 운영/클라우드에 권한 없는 변경, 비용 유발, 위험한 부하 금지. 제공된 공개 사례·독자 격리 실험 우선. 장애 대응은 지식과 실제 복구 측정 모두 필요.

## E. AI·데이터·CS·도구 16종
| 스킬 | 연구/실물 |
|---|---|
| dev-data-analysis | 데이터 품질·grain·통계·재현/편향; 실제/공개 dataset |
| dev-ml-basics | objective/data splits·calibration·error slices·distribution shift; 실제 model training/eval |
| dev-computer-vision | geometry·sampling·light/occlusion·metrics; 적법 이미지/실제 CV |
| dev-media-ffmpeg | codec/container·timestamp·filter graph·color/audio; 실제 render/ffprobe |
| dev-math-stats | 가정·분포·추정·검정·불확실성; 수치 simulation |
| dev-llm-engineering | retrieval/embedding·prompt/tool·eval·model selection·cost/failure; 실제 과업 결과 |
| dev-algorithms | invariant·복잡도·분포·상수 비용; property/bench |
| dev-cs-fundamentals | OS/memory/filesystem·CPU/I/O; 실제 trace/benchmark |
| dev-git-advanced | object/refs·merge/rebase/bisect·복구; temporary repo |
| dev-regex | semantics·engine differences·성능; 제한된 입력과 안전한 검사 |
| dev-data-viz | visual encoding·uncertainty·scale/perception; 실제 차트 비평 |
| dev-geo-maps | CRS·거리/면적·tile/projection·오차; 실제 geospatial fixture |
| dev-tech-writing | 독자/과업·Diátaxis·ADR·API docs; 실제 독립 소비자 |
| dev-opensource-license | license scopes/obligations·dependency provenance; 공식 원문/법적 한계 |
| dev-hardware | 호환·열/전력/성능·워크로드; 공식 사양/측정 |
| dev-windows-powershell | pipeline/object·process quoting·error/lifetime; 실제 PowerShell |
ML/LLM 검증은 합성 predicate만으로 합격 금지. 성능은 실제 환경/입력/버전/반복/분산 기록.

## F. 특수 도메인 및 라우터 13종
| 스킬 | 연구/실물 |
|---|---|
| dev-payments | 승인/정산/환불·중복/원장·reconciliation; mock/provider sandbox |
| dev-notification | event/permission·delivery/duplicate·사용자 경험; 자체 모의 송신 |
| dev-web-security | 방어 설계·trust boundary·권한·안전한 보안 검증; 자체 승인 환경 |
| dev-auth | session/identity/OIDC·account lifecycle·tenant isolation; 공식 계약/자체 fixture |
| dev-cryptography | 표준 primitive 선택·키 관리·회전·안전한 라이브러리; 공식 test vectors |
| dev-privacy-compliance | 데이터 목적·최소화·보존/삭제·관할·권리; 법적 경계 |
| dev-dependency-security | provenance/SBOM·lock/업데이트·취약점 대응; 공급망 검증 |
| dev-web-scraping | 공개/허가 데이터·정책·정규화·시점/재시도·rate limits; 모의 source |
| dev-bot-building | conversation state·event ordering·동의/권한; 자체 bot fixture |
| dev-seo-analytics | canonical/redirect·event/measurement·공식 정책; 공개/자체 페이지 |
| dev-realtime | WebSocket/SSE·reconnect/backpressure·ordering; 실제 local network |
| dev-iot-raspberry | device lifecycle·전력/환경·안전·상태; 실기기 또는 명시한 simulator |
| dev-chief-architect | 역할 조합·우선순위·기술/비용 충돌·후보 격리; 실제 모델 routing |
보안은 방어적 지식·정당한 자체 환경에 국한하며 타인 시스템 공격·권한 우회·자동 공격 워크플로우를 연구 산출물로 만들지 않는다.
