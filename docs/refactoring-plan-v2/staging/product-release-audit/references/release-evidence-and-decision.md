# 제품 출시의 증거와 결정
## 1. 동결된 검사 범위
제품/사용자 목표·채널·버전/commit/artifact digest·환경·지원 OS/기기/계정·요구/비범위·허가된 검증 표면. 핵심 journey: 최초 진입→가치→오류/복구→완료/재방문. 실제 artifact와 CI의 commit/환경을 연결. 권한 없는 환경 접근/변경·무단 배포 금지. 테스트 수, health, 서명 또는 attestation 단독으로 제품 품질 판단 금지.
## 2. 제품별 증거
| 제품 | 핵심 표면 |
|---|---|
| 웹/모바일 | 실제 사용자 흐름·상태·모바일/기기·접근성·권한/데이터 |
| 게임/3D/영상 | 플레이/실제 렌더·시청·청취·반응성·미감과 의도 |
| 로컬 AI | 실제 모델/기기·응답 품질·실패·메모리/열·오프라인 |
| SDK | 독립 consumer 설치·공개 계약·버전/upgrade |
| 교육 | 실제 학습/실습·채점·전이 및 접근성 |
운영: 실제 deploy artifact/환경, SLO/관측·경보 담당, 데이터 migration/backup restore, rollback 또는 forward fix, 점진 출시/중단 조건, 비용/용량, 사용자 지원. 데이터 migration이 되돌릴 수 없으면 코드 rollback만으로 복구 보장하지 않는다. 정상 저위험 변경에는 이미 검증된 증거의 freshness/환경/범위를 확인하고 불필요한 전체 재검증을 피한다.
## 3. 증거 및 판정
finding: requirement, surface, version/digest, environment, scenario, expected, observed, artifact ref, reproduction, severity, user impact, status PASS/FAIL/NOT_RUN/NOT_APPLICABLE, owner/next action. 필수 여부와 검증 범위를 평가 전에 확정; N/A는 근거 및 독립 확인. 중복 지적과 취향을 실제 결함과 분리.
- NO_GO: 확인된 차단 결함, 필수 미검증도 함께 기록.
- INSUFFICIENT_EVIDENCE: 확인된 차단 결함은 없으나 필수 증거 부족.
- CONDITIONAL_GO: 필수 게이트 통과, 차단 없음, 남은 위험에 명시적 범위/완화/담당/만료/롤백 조건과 권한자의 승인 필요.
- GO: 확정 범위의 필수 검증 통과, 잔여 위험 공개. 실제 배포 승인과 분리.
단순 스코어 평균 금지. 미검증은 합격이 아니다. 합성 판정 fixture는 상태 기계 검산용이며 실제 제품 감사·승인 아님.
## 4. 원전/검증
[Google SRE Reliable Product Launches](https://sre.google/sre-book/reliable-product-launches/): 위험에 맞는 launch 절차와 checklist 의도. [GitHub artifact attestations](https://docs.github.com/en/actions/concepts/security/artifact-attestations): 빌드 provenance와 artifact 연결. 공식 설명 일부 확인; attestation은 취약점 부재나 정상 동작의 보증 아님. RA-01~07은 기존 계획의 정상/차단/미실행/조건부/권한 부족 사례에 실제 artifact 및 독립 판정 연결. 코드 리뷰보다 실제 사용자 경험 차단을 잘 찾는지 B 기존 조합과 비교.
