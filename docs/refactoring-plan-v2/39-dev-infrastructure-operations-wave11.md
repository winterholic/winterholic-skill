# Wave 11 — 인프라·운영·스케줄
2026-12-31 · 기준 178d3ae11440bf3731fcf6b47623c861b9f93748
- 470f076: docker, linux-ops, cicd, nginx, monitoring, networking, backup-dr, kubernetes.
- af0c04c: cloud-aws, iac, virtualization, storage-nas, dns-domain-email, incident-response, cron-scheduling.
- 이번: 로컬 실행 fixture/기록 및 DNS fixture 미실행 명시.
## 개정 내용
15개 SKILL frontmatter 보존, 판단 reference 신규 연결. 이미지/프로세스/볼륨, supervisor와 자원 관측, artifact 승격·실제 배포 gate, proxy timeout/streaming, SLI/burn rate, TCP stream, 백업 복구 능력, probe/PDB, AWS 실패 영역/비용, IaC state, 게스트 용량, ZFS scrub/resilver, DNS negative cache/DMARC alignment, 장애 상태/회복, DST·실행과 데이터 범위. 절대적 운영 규칙은 맥락과 적용 범위를 붙여 교정.
## 출처
Docker cache invalidation, systemd.service/timer, GitHub environments/concurrency, nginx proxy module, Google SRE alerting/incident, RFC 9293/9520/9989/9990, Kubernetes probes/disruptions, AWS reliability/recovery objectives, Terraform state/locking/backends, OpenZFS scrub 공식 검색 발췌 확인. 각 reference에 링크. Proxmox는 기존 앵커 유지, 전문 재검증하지 않음. 기존 reference 전체·버전 라벨·보안 권고 전수 감사 미수행. 
## 검증
[fixtures/wave11](fixtures/wave11/README.md): 실제 8/8 unittest 실행. SQLite 백업/복구, POSIX signal, socketpair, local artifact activation/rollback, zoneinfo DST 및 3개 합성 판단. 격리된 로컬 표본이며 실제 운영 Docker/K8s/systemd/nginx/IaC/AWS/VM/ZFS/DNS/스케줄러/모니터링, 실제 RPO/RTO·장애 대응 및 독립 A/B/C/holdout/설치 검증 NOT_RUN. 실서버나 운영 환경 변경 없음.
## 상태
기존 BIZ 52/52, DEV 63/92, 전체 115/254 초도 개정. 신규 후보 12/12 구현 유지(수락 미완료). 다음 DEV 잔여 데이터 분석/AI, 도구/CS, 특수 도메인·품질/보안 방어 지식과 라우터. 최종 품질 인증과 구별.
