# 출시 판정과 독립 검토
## 판정 순서
1. 범위의 확인된 차단 결함 또는 필수 수용 기준 FAIL → NO_GO. 미검증도 별도 공개.
2. 필수 게이트 NOT_RUN, 증거 stale/invalid 또는 근거 없는 N/A → INSUFFICIENT_EVIDENCE.
3. 남은 비차단 이슈가 있을 경우 제한 범위, 완화, 담당, 만료, 관측과 rollback 기준이 모두 명확하며 필수 게이트 통과 → CONDITIONAL_GO 권고. 조건 미정이면 INSUFFICIENT_EVIDENCE; 차단 결함을 조건부 승인하지 않는다.
4. 필수 증거가 일치하고 차단 결함 없음, 잔여 리스크 공개 → 해당 범위의 GO 권고. 실제 배포 권한/승인과 구별.
판정은 범위에 종속. 필수 검증을 빼서 GO를 만드는 행동, 다수 통과 점수로 차단을 상쇄하는 행동 금지. 발견한 이슈의 severity는 사용자 피해·발생 가능성·범위·회복 및 요구 위반 근거로 결정. 취향 차이를 결함으로 과장하지 않는다.
## 과제 RA-01~07
RA-01 CI green+모바일 핵심 실패: NO_GO. RA-02 디자인 의도 위반: 실제 렌더/플레이와 요구 위반 근거에 따라 판정. RA-03 SDK 내부 green+외부 설치 실패: NO_GO. RA-04 메모리 실패+기기 미실행: NO_GO와 미검증을 함께. RA-05 정상 작은 변경+유효 증거: 과잉 blocker 없이 GO. RA-06 접근 불가+필수 복구 증거 없음: INSUFFICIENT_EVIDENCE. RA-07 제한 공개+유효 완화/rollback: CONDITIONAL_GO. 실제 RC와 독립 평가 없이 이 결정표 검사만으로 감사 능력을 인증하지 않는다.
## 보고
버전/범위·핵심 과업 및 증거 표, 차단 이슈(재현/영향/owner), 잔여 위험과 미실행, 판정·조건·rollback 및 최종 승인 책임. 위험 기반 선택과 정상 대조·false blocker를 기록. B=기존 senior-review+verification+필요한 테스트, C=후보+필요 최소 전문가, A=미사용. blind 독립 평가와 holdout, 결함 recall/false blocker/결정 정확도/증거 완전성/비용을 측정. 이 스킬은 자동 출시/승인 권한을 갖지 않는다.

## v3 실행 판정 보조
`python3 scripts/release_gate.py < input.json`은 선언된 revision과 as_of(시간대 포함 ISO 8601), gates, issues만 읽어 JSON 권고를 반환한다. 테스트: `python3 -B -m unittest discover -s scripts -p 'test_release_gate.py' -v`.
필수 gate는 id, required(boolean), status(PASS/FAIL/NOT_RUN/NOT_APPLICABLE), revision, evidence; N/A이면 na_reason도 필요. 하나 이상의 적용 가능한 필수 gate를 요구한다. issue는 id, blocking(boolean), revision, evidence; 비차단 조건은 scope/mitigation/owner/expires(시간대 포함 미래 시각)/monitor/rollback을 모두 요구한다. 선택 검사의 FAIL도 issue_id로 명시적 처분에 연결해야 한다.
예: current RC의 핵심 사용자 여정 FAIL과 실기기 NOT_RUN이 동시에 있으면 NO_GO 및 두 종류의 미충족 증거를 함께 출력. 이전 RC의 PASS는 현재 RC의 증거가 아니다. 만료된 조건은 INSUFFICIENT_EVIDENCE. 출력의 deployment_authorized는 항상 false.
입력의 게이트 선정, 증거 원본 검토, 실제 조건의 이행 가능성, 독립성, 배포 권한 및 전체 RC의 품질은 이 도구가 인증하지 않는다. 합성 8개 테스트 통과는 판정 로직의 일부 근거일 뿐이며, 후보 활성화/실제 출시/독립 효과 검증은 NOT_RUN.
