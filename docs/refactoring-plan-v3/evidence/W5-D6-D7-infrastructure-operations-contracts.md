# W5-D6 / W5-D7 infrastructure and operations decision contracts
2027-01-02 KST · base 3f2ddd43b9695f42f4a0769b43b346c2e205e499
Reviewed primary SKILL.md anti-pattern sections and existing v2 references for 15 skills. Corrected contradictory main-body advice and added concrete decision conditions/near-misses to existing reference paths. Legacy scripts/evidence, full v2 workpack and full cross-document audit remain pending. No harness/router/install changes.
## D6
Docker: digest vs mutable tag, secret mount limits, process/storage lifecycle. Linux: signal, open-unlinked file and service evidence. CI/CD: SHA pin, privilege boundary, same artifact promotion/rollback. nginx: actual URI forwarding and idle vs total deadlines. Kubernetes: readiness/PDB/termination boundaries. AWS: AZ vs DR and budget vs cost ceiling. IaC: reviewed plan, sensitive plan/state, lock and prevent_destroy limitations. Virtualization/NAS: resource accounting, failure domains, topology and restore.
## D7
Monitoring: SLI denominator/burn/no-data; networking: partial frame and EOF; backup: consistent recoverable point vs schedule; DNS/email: alignment vs delivery, RFC 9989; incident response: reversible mitigation and reconciliation; scheduling: DST, coalescing and coverage.
## Sources
Retrieved official documentation excerpts: Docker build secrets, GitHub Actions secure use, nginx proxy module, Kubernetes termination/probes/disruptions, Terraform plan/locking/lifecycle, systemd.timer, Google SRE alerting, RFC 9989. Existing AWS, Proxmox, OpenZFS, RFC 9293 and incident response anchors retained, not independently reread in full. This is targeted source verification, not full research closure.
## Executed
Linux, Python 3.13.5, SQLite 3.46.1, nginx 1.26.3. Eight tests passed (1.813 s). Test file git blob 23c218676e9b57a400dab4602df6b41bc10d9944. Real loopback nginx config and URI forwarding, local process SIGTERM and open/unlinked file, local artifact replacement/digest, SQLite independent backup and business aggregate, local stream EOF, burn arithmetic and zoneinfo. See [fixture](../pilots/w5-infrastructure-operations-contracts/README.md).
## Not run
Actual Docker/Compose, Kubernetes cluster, systemd manager/timer, GitHub runner or registry deployment, Terraform/Ansible, AWS, hypervisor/NAS, DNS/SMTP, Prometheus/Alertmanager, production incident or cross-system disaster recovery. No real user infrastructure was modified. Full source/workpack audit, actual installation and independent A/B/C/holdout remain open. All 15 remain AUDIT_IN_PROGRESS; no claim of acceptance.
