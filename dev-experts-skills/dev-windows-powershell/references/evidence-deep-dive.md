# windows-powershell — 전문 판단 심화 (2026-12-30)

핵심 질문: 콘솔에서 되는 작업이 다른 실행 환경에서 깨지는 이유는?

기존 역할/trigger는 유지한다. 기존 도메인 reference와 함께 읽되 해당 의사결정에 필요할 때만 로드한다.

## 프로세스·인코딩·결과 계약
Windows PowerShell 5.1에서는 Out-File 및 출력 redirection과 Set-Content의 기본 인코딩이 같지 않다. BOM 없는 파일을 읽는 방법도 cmdlet과 버전에 따라 달라진다. 파일 append가 기존 인코딩을 자동으로 일치시킨다고 가정하지 말 것.
- 실행 환경을 PSVersion, edition, OS, process architecture, 작업 계정, CWD, locale, 실제 native executable 경로로 기록한다. PS 7과 5.1 문법·모듈 지원을 분리. 작업 스케줄러나 CI에서 실제 호출된 executable이 무엇인지 확인.
- 객체 pipeline은 typed property 중심으로 처리하고 format cmdlet의 표시 객체를 JSON/CSV 데이터로 간주하지 않는다. native exit code, cmdlet non-terminating error, terminating exception을 서로 다르게 관측. 출력 문장에 '완료'가 있어도 목적지 artifact와 exit 상태를 확인한다.
- 합성 예시: 한글 문자열을 UTF-8로 기록한 파일에 UTF-16LE bytes를 추가하면 같은 파일에 두 인코딩이 섞인다. 파일 생성 시 encoding 계약을 정하고 writer/reader 왕복의 실제 byte, BOM 및 예상 문자열을 비교. 콘솔 출력이 깨지는 것과 디스크 손상을 분리한다.
- 검증: 자체 임시 폴더 한글/공백 경로, 빈/기존 파일 append, CSV quote/newline, native 성공·실패, 재실행. 5.1/7 각각의 실기기와 scheduler/CI 실행 전 호환성 보장 금지. 실행 정책·권한 변경으로 문제를 숨기지 않는다.

## 근거와 검증 범위
- 원전: https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_character_encoding?view=powershell-5.1 (Windows PowerShell 5.1 encoding defaults; append; BOM). 2026-12-30 열람한 관련 부분만 근거로 사용; 전체 원전·모든 버전·기존 역사 사례 재검증 아님.
- 위 예시와 의사결정은 자체 합성 및 설계 제안이며 외부 실측 결과가 아니다. target runtime, 실물 과업, 독립 A/B/C 평가는 미실행.
