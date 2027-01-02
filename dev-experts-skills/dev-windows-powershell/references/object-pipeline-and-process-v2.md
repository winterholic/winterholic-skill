# PowerShell: 객체와 외부 프로세스의 경계
Microsoft [about_Parsing](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_parsing?view=powershell-7.6), [about_Automatic_Variables](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_automatic_variables?view=powershell-5.1) 검색 발췌 확인. native argument 처리와 exit code는 버전/호출 방식에 따라 확인.
## 실행 모델
cmdlet은 객체 pipeline, native process는 인수/텍스트 스트림·종료 코드 계약. expression/argument mode, 경로 공백/Unicode, 배열 인수와 문자열 연결 차이. PowerShell 5.1/7.x 및 OS별 native argument passing 차이. 외부 명령 결과를 즉시 확인하고 LASTEXITCODE와 예외/비종결 error record를 혼동하지 않는다.
## 파일·운영
encoding/BOM·newline·path literal/wildcard, JSON depth/serialization, 권한·현재 directory·환경 변수. 멱등한 변경과 dry-run 지원 범위; WhatIf가 모든 외부 명령까지 보호하는 것은 아니다. destructive 작업의 범위/대상은 명시하고 임시 폴더에서 검증. 자격 증명을 코드/로그에 남기지 않음.
## 검증
동일 script의 대상 OS/PowerShell 버전, 경로 공백·한글·native nonzero/비종결 오류, 실제 결과 및 rollback. 이번 환경 pwsh 미설치: 실행 미검증.

## v3 판단 — 적용 조건과 실패 반례
[Microsoft automatic variables](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_automatic_variables?view=powershell-5.1). native exit code는 즉시 LASTEXITCODE로 확인하고 PowerShell non-terminating error/terminating exception과 구분. $?는 마지막 명령 기준이라 후속 로그 후 검사하면 다른 결과일 수 있다. 7.x native error preference/argument handling은 버전별 확인. LiteralPath 지원 cmdlet은 입력 경로 wildcard를 피하고 encoding/BOM·JSON depth를 검증. WhatIf는 지원 cmdlet의 ShouldProcess 계약이지 임의 exe의 안전 보장 아님. Windows/pwsh 미실행.
