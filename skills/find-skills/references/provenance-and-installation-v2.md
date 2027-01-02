# 발견과 설치는 별개
[Agent Skills overview](https://agentskills.io/home) 공개 발췌: 필요에 따라 지시/자료를 읽는 패키지. 설치 수는 관심 지표이지 신뢰/적합성/보안 검증이 아님. 먼저 기존 활성 스킬 중 중복 확인, 후보의 원본 저장소·commit/tag·라이선스·지원 host·의존성·실행 코드/권한·업데이트 방식 검토. 후보 상태가 검증 대기이면 일반 자동 로드 금지. 원격 스크립트나 알 수 없는 패키지의 실행/설치/업데이트는 사용자의 명시 요청 및 권한 확인 후. 조회만 요청하면 후보 비교와 근거/미확인 항목만 제공. 실제 설치 없음.

현재 공개판의 서브/외부 스냅샷은 저장소 `docs/skill-adapters-v2/README.md`와 `source-review.json`에서 확인한다. 이 자료가 로컬 설치본에 없다면 접근 가능한 저장소의 해당 문서를 확인하거나 독립 공식 자료로 진행. 권리 미확인/제한 원본 및 보존 전용 upstream을 자동 설치하지 않는다. 이 안내는 실제 installer filter의 검증을 대신하지 않는다.

## v3 판단 — 실제 계약과 반례
발견 후보, 검토 완료, 설치 승인, 설치 실행, host 인식, 실제 과업 통과를 별도 상태로 둔다. 이름이 같은 패키지라도 owner/commit/license/설치 경로가 다르면 다른 후보. README 설명과 실제 SKILL.md·참조/스크립트·외부 네트워크/파일 쓰기 권한을 대조하고 모르는 원격 명령을 자동 실행하지 않는다. [Agent Skills overview](https://agentskills.io/home)는 패키지 구조와 progressive disclosure를 설명하나 품질/안전 인증은 아니다. 업데이트도 버전 차이와 사용자 승인 범위를 확인. 설치와 host 실행은 NOT_RUN.
