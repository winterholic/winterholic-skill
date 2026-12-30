# Wave 11 executable ops fixture
Run: python docs/refactoring-plan-v2/fixtures/wave11/check.py
Standard library, POSIX signal fixture and IANA timezone data. Only temporary local files, subprocess and socketpair. Observed Python 3.13.5 / SQLite 3.46.1 on 2026-12-31: 8 unittest methods passed in 2.024s. Executed git blob: fe616293e4b610add7e884c37f3058502b09379b.
- Real SQLite backup API, independent restored file, integrity_check and expected rows; incorrect file digest rejected.
- Real local subprocess SIGTERM and cleanup marker.
- Real local stream socket partial reads and EOF (not TCP network latency).
- Local artifact hash gate, atomic pointer replacement and rollback (not power-loss durability or deployment).
- Real zoneinfo DST nonexistent/ambiguous local time.
- Synthetic error-budget/no-data arithmetic, probe/healthy-pod eviction decision model, recovery/coverage gate.
Scope: no actual Docker/Kubernetes/systemd/nginx/Terraform/Ansible/AWS/Proxmox/ZFS/DNS/mail or scheduler service run, no actual incident, no external network, no operating configuration change. DMARC alignment, full probe/restart/eviction behavior, RPO/RTO performance and production backup restore NOT_RUN. Independent A/B/C and holdout NOT_RUN.
