# 이미지·실행·지속 데이터 계약
## build와 runtime
build context/lockfile/base image/architecture, multi-stage build, build cache와 실제 재현성 구분. [Docker build best practices](https://docs.docker.com/build/building/best-practices/)의 digest pinning은 동일 base 선택을 돕지만 보안 업데이트·dependency·빌드 시간 차이까지 고정하지 않는다. 의존 업데이트/재빌드 정책 포함. final image digest·SBOM/provenance·실제 실행 version을 연결. 이미지/로그/빌드 기록의 비밀 유출 방지.
## 수명과 용량
한 컨테이너 한 서비스 책임은 배포/장애 격리의 출발점이지 프로세스 개수 절대 제한 아님. PID 1의 종료 신호/child reaping, graceful drain, health와 readiness, restart의 의미. memory cgroup limit/CPU quota/host IO, JVM/Python worker·pool 자원의 합계를 확인. named volume/bind mount/외부 DB·temporary data의 writer/backup/restore. 실제 볼륨 위치와 컨테이너 교체 시 persistence 확인; 운영 volume 삭제 금지.
## 검증
격리 환경에서 cold build/재빌드·실제 image 실행/종료·data reopen·권한/architecture·failed startup·health 및 resource limits. compose 설정의 정적 유효성과 실제 app readiness는 다르다. 기존 데이터의 schema/버전 호환과 rollback. Docker daemon이나 실제 image 없이 실행 성공 주장 금지.
