# DEV 전문가 92개 — 개별 리팩토링 설계

기준 67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9. 아래는 카탈로그·트리 기반의 스킬별 설계 가설이다. system-design, nextjs, llm-engineering 및 디스패처의 주요 본문은 확인했다. 나머지와 references는 실행 전 원문 감사로 기존 지식·결함을 구분한다. 조사 후보는 아직 검증되지 않았다. 모든 항목에 [공통 품질 계약](01-quality-contract.md)을 적용. P0는 관련 프로젝트·위험·재사용 가치에 근거한 우선 제안, P1은 후속(사용량 실측 아님). 기본 문법/모범 사례를 무조건 삭제하지 말고 초급 지식은 지연 로드하며 고급 판단·검증된 구현·반례를 우선한다.

## dev-algorithms — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-algorithms/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 복잡도와 입력 분포, 자료구조·근사/정확 선택, 메모리·캐시 비용, 증명과 반례.
- 조사·완성물 후보: CLRS, 실제 오픈소스 알고리즘.
- 합격 과제: 경계 입력·랜덤 비교·시간/메모리 측정.

## dev-api-integration — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-api-integration/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 외부 계약 변화·타임아웃 예산·멱등·백프레셔·rate limit·웹훅·복구.
- 조사·완성물 후보: 공식 API 계약·Stripe/GitHub 공개 사례.
- 합격 과제: 중복·지연·부분 실패의 재현 및 데이터 정합.

## dev-auth — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-auth/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 신원/권한/세션 모델, 토큰 수명·회전·복구·테넌트 경계, 방어 설계.
- 조사·완성물 후보: OIDC/OAuth RFC, OWASP ASVS.
- 합격 과제: 권한 매트릭스, 만료·로그아웃·계정 복구의 안전한 통합 테스트.

## dev-backup-dr — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-backup-dr/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 복구 목표별 전략·스냅샷/논리/물리 백업·복원 독립성·검증.
- 조사·완성물 후보: DB/스토리지 공식 및 공개 장애 회고.
- 합격 과제: 격리 환경 실제 복원·정합성·RPO/RTO 측정.

## dev-bot-building — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-bot-building/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 대화 상태·이벤트 중복·권한·rate limit·운영 관측·사용자 경험.
- 조사·완성물 후보: Telegram/Discord 공식.
- 합격 과제: 중복 이벤트·오프라인·권한 오류 시나리오.

## dev-browser-extension — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-browser-extension/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: MV3 수명·권한 최소화·콘텐츠 스크립트/서비스워커·브라우저 차이·배포.
- 조사·완성물 후보: Chrome/Firefox 공식.
- 합격 과제: 브라우저 재시작·업데이트·권한 거부 실제 테스트.

## dev-c-cpp — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-c-cpp/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 객체 수명·UB·메모리 모델·RAII·ABI·SIMD/캐시·빌드·안전 경계.
- 조사·완성물 후보: cppreference, ISO 공개 자료, sanitizers.
- 합격 과제: 동등 구현의 sanitizer·벤치·경계 조건.

## dev-chief-architect — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-chief-architect/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 스택·요구·관측 중심 전문가 라우팅, 중복·경계·위험 수준별 조합, 검증 표면.
- 조사·완성물 후보: DEV 카탈로그, 실제 복합 개발 요청.
- 합격 과제: 직행/복합/반복 장애/비개발의 라우팅 및 비용 비교.

## dev-cicd — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-cicd/SKILL.md) · references 3개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 재현 빌드·캐시 무효화·공급망·품질 게이트·환경 승격·롤백·병렬 비용.
- 조사·완성물 후보: GitHub Actions 공식, SLSA, 공개 CI 사례.
- 합격 과제: 실패·캐시 누락·취소·재실행·롤백 격리 테스트.

## dev-clean-architecture — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-clean-architecture/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 의존 방향·경계의 실질 비용, 수직 슬라이스·모듈러 모놀리스 대 비교.
- 조사·완성물 후보: Martin, Cockburn, 공개 아키텍처 사례.
- 합격 과제: 작은 서비스·복잡 서비스 각각 경계 선택·변경 비용.

## dev-cloud-aws — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-cloud-aws/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 서비스 선택·IAM 최소 권한·가용 영역·비용·운영 한계·복구.
- 조사·완성물 후보: AWS Well-Architected/공식.
- 합격 과제: 예산·장애 조건별 아키텍처와 복구·비용 검증.

## dev-code-review — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-code-review/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 결함 위험 기반 리뷰·의도 추론·오탐·변경 영향·증거 등급.
- 조사·완성물 후보: Google review guide, 공개 PR·회귀 사례.
- 합격 과제: 결함 심은 diff에 precision/recall·근거·심각도.

## dev-computer-vision — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-computer-vision/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 센서/광원·좌표·캘리브레이션·분할/검출·지연·정량 평가.
- 조사·완성물 후보: OpenCV, 공개 데이터셋.
- 합격 과제: 조명/가림/해상도 변화의 정확도·지연.

## dev-concurrency — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-concurrency/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 메모리 모델·락 순서·취소·구조적 동시성·backpressure·race 검증.
- 조사·완성물 후보: 언어별 공식, Go/Java/Python concurrency.
- 합격 과제: 경합·취소·자원 누수·순서의 재현.

## dev-cron-scheduling — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-cron-scheduling/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 시간대·DST·중복·미실행 보충·분산 락·스케줄/데이터 갱신 분리.
- 조사·완성물 후보: cron/APScheduler/K8s CronJob 공식.
- 합격 과제: DST·재시작·중복 실행·누락 보충 fixtures.

## dev-cryptography — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-cryptography/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 위협모델 기반 표준 알고리즘/라이브러리 선택·키 관리·회전·nonce·마이그레이션.
- 조사·완성물 후보: NIST, RFC, libsodium 공식.
- 합격 과제: 공식 테스트 벡터·안전한 키 회전 및 실패 폐쇄.

## dev-cs-fundamentals — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-cs-fundamentals/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: CPU/메모리/OS/파일시스템/네트워크 상호작용, 실측 기반 병목 추론.
- 조사·완성물 후보: OSTEP, CSAPP, 공식 커널 문서.
- 합격 과제: 관측 로그에서 원인 구분 및 실험 설계.

## dev-csharp-dotnet — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-csharp-dotnet/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: GC·async·LINQ 비용·DI lifetime·Span·ASP.NET 계약.
- 조사·완성물 후보: Microsoft Learn, .NET runtime.
- 합격 과제: 부하·할당·취소·수명 경계 테스트.

## dev-css-tailwind — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-css-tailwind/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: CSS 레이아웃·intrinsic sizing·overflow·container query·cascade·시맨틱 토큰·모바일.
- 조사·완성물 후보: MDN, W3C, Tailwind 공식, 고밀도 UI 예시.
- 합격 과제: 동일 레이아웃 여러 viewport·키보드·overflow/CLS 검증.

## dev-data-analysis — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-data-analysis/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 데이터 유형·편향·결측·통계 추론·再現 pipeline·의사결정 한계.
- 조사·완성물 후보: pandas/Polars 공식, 공개 데이터/분석.
- 합격 과제: 재현 가능한 EDA·오류 데이터·不확실성.

## dev-data-engineering — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-data-engineering/SKILL.md) · references 3개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: grain·schema evolution·watermark·백필·idempotent ingest·lineage·품질 계약·저장 소유권.
- 조사·완성물 후보: Beam, Airflow/dbt, 공개 수집 사례.
- 합격 과제: 장기 이력·중복·누락·지연·재수집과 원장 정합.

## dev-data-viz — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-data-viz/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 시각 인코딩·스케일·불확실성·탐색/설명 구분·접근성·인터랙션.
- 조사·완성물 후보: Munzner/Tufte, Vega-Lite, 좋은/왜곡 차트.
- 합격 과제: 같은 데이터 여러 목적의 차트와 오독 테스트.

## dev-database-modeling — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-database-modeling/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 도메인 불변식·키/제약·정규화/역정규화·시계열·변경 이력·마이그레이션.
- 조사·완성물 후보: Date, Kleppmann, DB 공식.
- 합격 과제: 스키마가 동시 쓰기/삭제/변경과 정합성 유지.

## dev-ddd — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-ddd/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 도메인 언어·경계·aggregate·이벤트·컨텍스트 맵, 단순 CRUD 반례.
- 조사·완성물 후보: Evans/Vernon, 공개 사례.
- 합격 과제: 복잡 도메인의 불변식과 작은 서비스 과설계 비교.

## dev-dependency-security — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-dependency-security/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 의존성 provenance·SBOM·취약성 우선순위·패치/롤백·검증.
- 조사·완성물 후보: SLSA, OpenSSF, OSV, 패키지 공식.
- 합격 과제: 격리된 모의 공급망 경보·회귀·잠금파일 검증.

## dev-design-patterns — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-design-patterns/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 설계 변화 축·조합·패턴 도입/제거 비용, 언어 내장 대안.
- 조사·완성물 후보: GoF/Fowler, 실제 코드 변화.
- 합격 과제: 요구 변경 전후의 패턴/단순 구현 비교.

## dev-distributed-systems — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-distributed-systems/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 일관성·복제·순서·합의·장애 모델·idempotency·partial failure.
- 조사·완성물 후보: DDIA, Jepsen 공개 분석, 논문.
- 합격 과제: 네트워크 단절·재시도·순서 변화의 불변식.

## dev-django — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-django/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: ORM·transaction·migration·middleware·async 경계·운영.
- 조사·완성물 후보: Django 공식, 공개 앱.
- 합격 과제: N+1·롤백·동시성·권한 통합 테스트.

## dev-dns-domain-email — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-dns-domain-email/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: DNS 위임/TTL·캐시·인증서·SPF/DKIM/DMARC·전환 롤백.
- 조사·완성물 후보: IETF RFC, DNS/메일 제공자 공식.
- 합격 과제: 테스트 도메인에서 전파·인증·회귀 검증.

## dev-docker — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-docker/SKILL.md) · references 3개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 이미지 재현성·레이어·멀티아키텍처·프로세스/신호·파일/권한·헬스.
- 조사·완성물 후보: Docker/OCI 공식.
- 합격 과제: 멀티아키 빌드·재시작·비정상 종료·이미지 크기.

## dev-electron-desktop — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-electron-desktop/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: main/renderer 경계·IPC 계약·메모리/성능·업데이트·권한·OS 차이.
- 조사·완성물 후보: Electron 공식.
- 합격 과제: 격리 IPC·창 수명·업데이트·실사용 렉 측정.

## dev-error-logging — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-error-logging/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 이벤트 스키마·상관관계·민감정보 차단·sampling·카디널리티·원인 추적.
- 조사·완성물 후보: OpenTelemetry, 공개 장애 회고.
- 합격 과제: 로그로 원인 분리·PII 미노출·비용.

## dev-event-driven — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-event-driven/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 이벤트 의미·outbox·순서·중복·스키마 진화·replay·보상.
- 조사·완성물 후보: CloudEvents, Kafka 공식, 사례.
- 합격 과제: 장애 후 재처리·중복·스키마 변화의 불변식.

## dev-fastapi — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-fastapi/SKILL.md) · references 3개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: ASGI/DI·sync/async 경계·Pydantic·lifespan·transaction·응답 계약.
- 조사·완성물 후보: FastAPI/Starlette/Pydantic 공식.
- 합격 과제: 422·취소·DB 롤백·동시 부하·OpenAPI 계약.

## dev-geo-maps — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-geo-maps/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 좌표계·거리/경로·지오코딩·지도 렌더·정확도·캐시/비용.
- 조사·완성물 후보: OGC, PROJ, 지도 API 공식.
- 합격 과제: 경계·좌표 변환·클러스터·경로 오차.

## dev-git-advanced — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-git-advanced/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 객체/refs·rebase/merge 선택·bisect·worktree·동시 작업·복구.
- 조사·완성물 후보: Pro Git, git 공식.
- 합격 과제: 격리 repo 충돌·bisect·복구와 이력 보존.

## dev-go — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-go/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: goroutine·context·인터페이스·escape/GC·프로파일링·오류 모델.
- 조사·완성물 후보: Go 공식, runtime 문서.
- 합격 과제: 취소·race·alloc·동일 API 벤치.

## dev-hardware — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-hardware/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 워크로드별 CPU/GPU/RAM/스토리지·전력/열·호환·실측·비용.
- 조사·완성물 후보: 벤더 공식, 독립 벤치.
- 합격 과제: 실제 요구별 구성의 병목·호환·비용.

## dev-iac — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-iac/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 상태·drift·모듈 경계·plan/apply·secret 참조·롤백/환경 승격.
- 조사·완성물 후보: Terraform/OpenTofu/Ansible 공식.
- 합격 과제: 격리 환경 drift·plan·상태 복구.

## dev-incident-response — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-incident-response/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 증상/영향/원인 분리·우선 완화·타임라인·SLO·재발 방지.
- 조사·완성물 후보: Google SRE, 공개 postmortem.
- 합격 과제: 모의 장애의 탐지·복구·행동 항목.

## dev-iot-raspberry — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-iot-raspberry/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 센서/전력·네트워크 단절·메시지·장치 수명·안전한 업데이트.
- 조사·완성물 후보: Raspberry Pi/MQTT 공식.
- 합격 과제: 오프라인·재부팅·저전력·데이터 복구.

## dev-java — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-java/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: JVM/GC·메모리 모델·컬렉션·virtual threads·API 계약·프로파일링.
- 조사·완성물 후보: OpenJDK, Effective Java, JFR.
- 합격 과제: 동시성·GC·할당·부하 차이.

## dev-javascript — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-javascript/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 이벤트 루프·microtask·모듈·객체·런타임 차이·메모리.
- 조사·완성물 후보: ECMA/MDN, Node 공식.
- 합격 과제: 순서·메모리·브라우저/Node 차이 재현.

## dev-kotlin — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-kotlin/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: nullability·coroutine·structured concurrency·JVM/Android 경계·흐름.
- 조사·완성물 후보: Kotlin 공식, kotlinx.coroutines.
- 합격 과제: 취소·예외·dispatcher·타입 상호운용.

## dev-kubernetes — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-kubernetes/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 워크로드·스케줄·리소스·probe·네트워크·스토리지·운영 비용.
- 조사·완성물 후보: Kubernetes 공식.
- 합격 과제: 격리 cluster의 rollout·node 장애·resource 제한.

## dev-legacy-code — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-legacy-code/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 특성 테스트·seam·strangler·호환·데이터 migration·risk segmentation.
- 조사·완성물 후보: Feathers, 공개 전환 사례.
- 합격 과제: 기존 동작 보존하면서 변경 가능한 경계 도출.

## dev-linux-ops — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-linux-ops/SKILL.md) · references 3개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 프로세스·systemd·권한·리소스·파일시스템·진단·복구.
- 조사·완성물 후보: Linux/kernel/systemd 공식.
- 합격 과제: 격리 VM 서비스 장애·로그·재시작·부하.

## dev-llm-engineering — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-llm-engineering/SKILL.md) · references 1개 · 주요 본문 확인.
- 지식 보강 및 판단 기준: 평가 설계·RAG/로컬 모델·임베딩·정량화·구조 출력·지연/비용·실패 모드; agentic-architecture와 구현 경계.
- 조사·완성물 후보: 모델/런타임 공식, 공개 eval·RAG 연구.
- 합격 과제: 고정 holdout·추출/검색/생성 분리·장치별 실측.

## dev-load-testing — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-load-testing/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: workload 모델·arrival rate·tail latency·warmup·coordinated omission·용량.
- 조사·완성물 후보: k6/Locust, 공개 부하 방법론.
- 합격 과제: 통제 환경 부하곡선·포화점·오류와 관측.

## dev-math-stats — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-math-stats/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 선형대수·확률·추정·검정·분포·수치안정·가정/반례.
- 조사·완성물 후보: 공개 통계 교재, SciPy.
- 합격 과제: 모의 데이터의 추정·가정 위반·오류 검증.

## dev-media-ffmpeg — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-media-ffmpeg/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 컨테이너/코덱·시간축·색공간·음량·동기·GPU/CPU·품질/크기.
- 조사·완성물 후보: FFmpeg 공식, 공개 미디어 샘플.
- 합격 과제: 영상·음성 싱크·색·재생 호환·품질 비교.

## dev-messaging-queue — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-messaging-queue/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 전달 계약·순서·partition·retry/DLQ·consumer lag·backpressure.
- 조사·완성물 후보: Kafka/RabbitMQ 공식.
- 합격 과제: 중복·consumer 장애·재처리·정합성.

## dev-ml-basics — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-ml-basics/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 특징·누수·검증 분할·baseline·캘리브레이션·drift·모델 선택.
- 조사·완성물 후보: scikit-learn, 공개 ML 자료.
- 합격 과제: 불균형/시간 데이터 baseline 대비 holdout 및 누수 검사.

## dev-mobile-flutter — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-mobile-flutter/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 렌더 파이프라인·상태·레이아웃·플랫폼 채널·앱 수명·성능.
- 조사·완성물 후보: Flutter 공식.
- 합격 과제: 저사양·키보드·회전·접근성·프레임.

## dev-mobile-react-native — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-mobile-react-native/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 브리지/새 아키텍처·native 경계·리스트·상태·플랫폼 동작.
- 조사·완성물 후보: React Native/Expo 공식.
- 합격 과제: 실기기 스크롤·키보드·권한·프레임·메모리.

## dev-mongodb — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-mongodb/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 문서 경계·인덱스·집계·일관성·트랜잭션·샤딩 tradeoff.
- 조사·완성물 후보: MongoDB 공식.
- 합격 과제: 쿼리플랜·동시 쓰기·마이그레이션.

## dev-monitoring — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-monitoring/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: SLI/SLO·신호 선택·alert fatigue·cardinality·trace·비용.
- 조사·완성물 후보: Prometheus/OTel, Google SRE.
- 합격 과제: 모의 장애 탐지·오탐·관측 비용.

## dev-msa — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-msa/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 모듈러 모놀리스 vs 서비스 경계·조직/데이터 소유권·운영 복잡도·이관.
- 조사·완성물 후보: Newman, DDIA, 공개 monolith/MSA 회고.
- 합격 과제: 규모별 분리/유지 대안과 장애·비용 시나리오.

## dev-nestjs — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-nestjs/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 모듈 경계·DI 수명·validation·guard/interceptor·queue·운영.
- 조사·완성물 후보: NestJS 공식.
- 합격 과제: 권한·검증·transaction·모듈 격리.

## dev-networking — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-networking/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 계층별 지연·DNS/TCP/TLS/HTTP·NAT·라우팅·VPN 진단.
- 조사·완성물 후보: RFC, 공식 네트워크 도구.
- 합격 과제: 격리 환경 DNS/연결/지연의 원인 구분.

## dev-nextjs — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-nextjs/SKILL.md) · references 3개 · 주요 본문 확인.
- 지식 보강 및 판단 기준: RSC/CSR 경계·캐싱·렌더/streaming·서버 액션·배포·버전별 변화; 기존 upstream 중복 제거.
- 조사·완성물 후보: Next/React 공식, next-best-practices·imported/nextjs.
- 합격 과제: 동일 제품 렌더·hydration·cache invalidation·bundle·접근성.

## dev-nginx — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-nginx/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 프록시·타임아웃·헤더·캐시·TLS·배포·로그·회귀.
- 조사·완성물 후보: NGINX 공식.
- 합격 과제: 테스트 호스트 헤더/대용량/오류/롤백.

## dev-notification — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-notification/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 채널별 보장·중복·스케줄·동의·빈도·전송 추적·사용자 경험.
- 조사·완성물 후보: 메일/푸시 공식, 공개 notification 사례.
- 합격 과제: 중복·실패·수신거부·시간대.

## dev-opensource-license — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-opensource-license/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 라이선스 의무·배포 형태·의존성 조합·NOTICE·특허·불확실성.
- 조사·완성물 후보: SPDX, OSI, 원문 라이선스.
- 합격 과제: 모의 의존성 BOM에서 의무·모호한 조합 식별.

## dev-payments — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-payments/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 결제 상태기계·멱등·정산·환불·분쟁·통화/반올림·보안.
- 조사·완성물 후보: PG/Stripe 공식, PCI 공식.
- 합격 과제: sandbox 중복결제·부분환불·웹훅 순서·원장 일치.

## dev-performance — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-performance/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 병목 관측·프로파일·tail·비용·알고리즘·회귀와 체감.
- 조사·완성물 후보: Brendan Gregg, 런타임 공식.
- 합격 과제: 실제 workload 전후 p50/p95/CPU/memory.

## dev-postgres — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-postgres/SKILL.md) · references 3개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: MVCC·잠금·인덱스/통계·쿼리플랜·vacuum·복제·안전한 migration.
- 조사·완성물 후보: PostgreSQL 공식, 공개 query 사례.
- 합격 과제: EXPLAIN·동시 쓰기·장기 transaction·정합성.

## dev-privacy-compliance — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-privacy-compliance/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 데이터 인벤토리·최소화·보유/파기·동의·권리·국가별 적용.
- 조사·완성물 후보: 개인정보위/KISA, GDPR 공식.
- 합격 과제: 가상 데이터 흐름에서 보유·권한·삭제·법률 검토 지점.

## dev-python — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-python/SKILL.md) · references 5개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 타입·async·GC/메모리·packaging·profiling·테스트·라이브러리 경계.
- 조사·완성물 후보: Python/PEP, Fluent Python.
- 합격 과제: 동일 작업 속도/메모리·취소·타입 테스트.

## dev-react — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-react/SKILL.md) · references 3개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 상태/렌더 멘탈모델·동시성·컴포넌트 책임·서버/클라·a11y·프로파일.
- 조사·완성물 후보: react.dev, 공개 UI 사례.
- 합격 과제: 렌더 수·상태 복구·키보드·화면 품질.

## dev-realtime — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-realtime/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 전달 계약·재연결·순서·backpressure·SSE/WebSocket 선택·상태 회복.
- 조사·완성물 후보: RFC, 브라우저/프레임워크 공식.
- 합격 과제: 연결 끊김·이벤트 누락·복구·부하.

## dev-redis — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-redis/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 자료구조·TTL·eviction·캐시 일관성·락 한계·복제/장애.
- 조사·완성물 후보: Redis 공식.
- 합격 과제: 동시 갱신·캐시 stampede·만료·복구.

## dev-refactoring — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-refactoring/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 변경 안전성·작은 seam·대안·측정·회귀·비즈니스 동작 보존.
- 조사·완성물 후보: Fowler/Feathers, 공개 PR.
- 합격 과제: 동작 보존 fixture와 복잡도/변경 비용.

## dev-regex — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-regex/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 엔진·유니코드·경계·성능·파서 대안·입력 검증.
- 조사·완성물 후보: 언어별 공식·Unicode.
- 합격 과제: 국제문자·엣지·시간 상한·대체 구현.

## dev-rest-api-design — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-rest-api-design/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 리소스/행위·HTTP 의미·버전·페이지·오류·멱등·호환·OpenAPI.
- 조사·완성물 후보: HTTP RFC, OpenAPI, 공개 API.
- 합격 과제: 클라이언트 호환·실패 응답·동시성·계약.

## dev-rust — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-rust/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 소유권·라이프타임·trait·async·unsafe 경계·에러·성능.
- 조사·완성물 후보: Rust Book/Reference, Tokio.
- 합격 과제: 컴파일·경계·동시성·alloc 벤치.

## dev-search — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-search/SKILL.md) · references 1개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 색인·한국어 형태소·BM25/벡터/하이브리드·relevance·freshness·비용.
- 조사·완성물 후보: Lucene/Elastic/OpenSearch 공식.
- 합격 과제: gold query set nDCG/recall·색인 갱신·latency.

## dev-seo-analytics — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-seo-analytics/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 이벤트·크롤링/렌더·canonical·구조화 데이터·측정·동의.
- 조사·완성물 후보: Google Search Central, analytics 공식.
- 합격 과제: 인덱싱/이벤트 검증 및 개인정보.

## dev-spring-jpa — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-spring-jpa/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 영속성·flush·fetch·transaction·락·bulk·쿼리·migration.
- 조사·완성물 후보: Hibernate/Spring Data 공식.
- 합격 과제: N+1·동시성·롤백·쿼리 수.

## dev-spring — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-spring/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: DI/AOP·transaction·MVC/reactive·보안·운영·버전 경계.
- 조사·완성물 후보: Spring 공식, 공개 사례.
- 합격 과제: 프록시/롤백·권한·부하·통합 테스트.

## dev-sql — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-sql/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 관계 대수·NULL·조인 grain·window·실행계획·동시성과 방언.
- 조사·완성물 후보: DB 공식, SQL Antipatterns.
- 합격 과제: 정답 fixture·NULL/중복·쿼리플랜.

## dev-storage-nas — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-storage-nas/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: RAID/ZFS·scrub·스냅샷·SMB/NFS·권한·장애/백업 구분.
- 조사·완성물 후보: OpenZFS/Samba 공식.
- 합격 과제: 격리 스토리지의 복원·권한·throughput.

## dev-system-design — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-system-design/SKILL.md) · references 2개 · 주요 본문 확인.
- 지식 보강 및 판단 기준: 요구→용량→아키텍처·장애·비용·관측·진화; 과설계와 운영 제약.
- 조사·완성물 후보: DDIA, SRE, 공개 설계/회고.
- 합격 과제: 동일 서비스 1x/10x 규모·SLO·비용·복구 비교.

## dev-tdd — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-tdd/SKILL.md) · references 3개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 행위 테스트·테스트 설계·경계 선택·mutation·레거시/탐색 예외.
- 조사·완성물 후보: Beck, 공개 TDD 사례.
- 합격 과제: 실제 결함 탐지·리팩터링 비용·테스트 취약성.

## dev-tech-writing — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-tech-writing/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 독자별 문서·정확성·실행 가능한 예시·ADR/RFC/runbook·갱신.
- 조사·완성물 후보: Diátaxis, 공개 문서/RFC.
- 합격 과제: 다른 작업자가 문서만으로 재현·의사결정.

## dev-testing — P0

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-testing/SKILL.md) · references 3개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 위험 기반 층위·fixture·property/mutation·계약·flaky·테스트 효율.
- 조사·완성물 후보: 프레임워크 공식, 공개 테스트 사례.
- 합격 과제: 심은 결함 탐지·오탐·실행 비용.

## dev-typescript — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-typescript/SKILL.md) · references 3개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 타입 모델·추론·제네릭·narrowing·runtime validation·빌드 성능.
- 조사·완성물 후보: TypeScript 공식, Effective TypeScript.
- 합격 과제: 타입 경계·runtime fixture·컴파일 속도.

## dev-virtualization — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-virtualization/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: VM/container 격리·리소스·네트워크·스토리지·스냅샷·복구.
- 조사·완성물 후보: Proxmox/KVM/Hypervisor 공식.
- 합격 과제: 격리 VM 장애·restore·자원 경합.

## dev-vue — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-vue/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 반응성·컴포지션·상태·SSR·컴포넌트·성능·a11y.
- 조사·완성물 후보: vuejs.org, Nuxt 공식.
- 합격 과제: 렌더·상태·SSR·반응형/키보드.

## dev-web-scraping — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-web-scraping/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 허용된 공개 데이터 수집·페이지 구조·정책·rate limit·schema/누락·재수집.
- 조사·완성물 후보: 사이트 공식 API/약관, Playwright 공식.
- 합격 과제: 허가된 fixture 페이지 변경·중복·누락·중단 처리.

## dev-web-security — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-web-security/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 위협모델·안전한 기본값·검증/권한·격리·감사·방어 회귀.
- 조사·완성물 후보: OWASP ASVS/cheat sheets, 공식 프레임워크.
- 합격 과제: 격리된 테스트 앱의 안전성·권한·입력·회귀 검증.

## dev-windows-powershell — P1

- 현행: [SKILL.md](https://github.com/winterholic/winterholic-skill/blob/67e2bf36d01933e0eacade9a0e40cf14f9b2dfb9/dev-experts-skills/dev-windows-powershell/SKILL.md) · references 2개 · 카탈로그/트리, 심층 감사 대기.
- 지식 보강 및 판단 기준: 경로/인코딩·객체 파이프라인·프로세스·환경·권한·에러·호환.
- 조사·완성물 후보: Microsoft Learn.
- 합격 과제: Windows 실제 경로·UTF8·실패코드·재실행.

