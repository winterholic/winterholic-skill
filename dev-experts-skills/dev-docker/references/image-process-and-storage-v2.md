# Docker: 이미지와 실행 상태는 서로 다른 계약
2026-12-31 · 전문 판단
Docker 공식 [Build cache invalidation](https://docs.docker.com/build/cache/invalidation/) 검색 발췌 확인: 명령/입력에 따른 layer cache, RUN의 외부 데이터 갱신은 cache invalidation을 자동 보장하지 않는다.
## 이미지
의존 lockfile, base digest, target platform, build arguments와 빌드 도구 버전을 기록. digest 고정은 재현성에 유리하지만 보안 수정의 자동 반영을 의미하지 않으므로 의도적 갱신/검증 필요. multi-stage로 빌드 산출물과 런타임 의존을 분리, build secret은 이미지/로그/cache export에 남기지 않도록 검증. cache hit와 결과 정확성을 구분. multiarch는 실제 대상에서 smoke.
## 실행
PID 1의 signal/child reap, exec form과 shell wrapper 차이, 종료 시 신규 작업 수락 중지→in-flight 완료 또는 durable 재시도→리소스 close. 프로세스 하나는 좋은 기본이지 worker 묶음/init/sidecar 요구를 무조건 금지하는 규칙 아님. healthcheck 결과와 orchestrator의 재시작/트래픽 동작은 별개. resource limit와 worker·DB pool 예산, writable layer와 volume·bind mount 권위/백업 구분.
## 검증
정상 startup, TERM 종료와 강제 종료의 업무 효과, restart·volume 보존, 이미지 provenance/size 및 실제 버전. wave11은 로컬 subprocess의 TERM cleanup만 검증; 실제 Docker build/stop/Compose/volume 미실행.
