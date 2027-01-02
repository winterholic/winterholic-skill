# Docker: 이미지와 실행 상태는 서로 다른 계약
2026-12-31 · 전문 판단
Docker 공식 [Build cache invalidation](https://docs.docker.com/build/cache/invalidation/) 검색 발췌 확인: 명령/입력에 따른 layer cache, RUN의 외부 데이터 갱신은 cache invalidation을 자동 보장하지 않는다.
## 이미지
의존 lockfile, base digest, target platform, build arguments와 빌드 도구 버전을 기록. digest 고정은 재현성에 유리하지만 보안 수정의 자동 반영을 의미하지 않으므로 의도적 갱신/검증 필요. multi-stage로 빌드 산출물과 런타임 의존을 분리, build secret은 이미지/로그/cache export에 남기지 않도록 검증. cache hit와 결과 정확성을 구분. multiarch는 실제 대상에서 smoke.
## 실행
PID 1의 signal/child reap, exec form과 shell wrapper 차이, 종료 시 신규 작업 수락 중지→in-flight 완료 또는 durable 재시도→리소스 close. 프로세스 하나는 좋은 기본이지 worker 묶음/init/sidecar 요구를 무조건 금지하는 규칙 아님. healthcheck 결과와 orchestrator의 재시작/트래픽 동작은 별개. resource limit와 worker·DB pool 예산, writable layer와 volume·bind mount 권위/백업 구분.
## 검증
정상 startup, TERM 종료와 강제 종료의 업무 효과, restart·volume 보존, 이미지 provenance/size 및 실제 버전. wave11은 로컬 subprocess의 TERM cleanup만 검증; 실제 Docker build/stop/Compose/volume 미실행.

## v3 판단 — 이미지·프로세스·데이터의 서로 다른 수명
[Docker build secrets](https://docs.docker.com/build/building/secrets/). tag가 버전을 표현하더라도 registry에서 다시 가리킬 수 있다. 운영 promotion은 실제 테스트한 manifest/platform digest와 build inputs를 기록하며 base digest 고정 시 보안 갱신을 의도적으로 수행한다. BuildKit secret mount는 빌드 인자에 비밀을 저장하는 위험을 줄이나 RUN이 비밀을 파일/로그로 복사하면 여전히 유출될 수 있다. runtime 환경변수 역시 inspect/로그 등 접근 경계를 검토.
프로세스: shell entrypoint는 마지막 app을 exec하지 않으면 신호 전달이 달라질 수 있다. PID 1의 signal handling·child reaping, 필요한 init, stop grace, 신규 요청 차단과 in-flight 작업의 commit/재시도 정책을 구분한다. healthcheck 실패만으로 모든 runtime이 재시작한다는 가정 금지. 재시작은 업무 실패의 원인을 해결하지 않는다.
데이터: writable layer와 named/bind volume의 수명, UID/GID와 접근 권한, volume backup/restore를 별개로 검증. 정리 대상은 명시적으로 식별하고 보유 중인 볼륨·다른 프로젝트의 이미지/캐시를 무차별 삭제하지 않는다. 로컬 SIGTERM 및 artifact digest probe는 통과했으나 Docker build/PID1/Compose 실제 환경은 NOT_RUN.
