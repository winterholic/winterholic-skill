# 셸 버전과 객체 계약
Windows PowerShell 5.1과 PowerShell 7의 문법/모듈/실행 환경·.NET 및 native process 인자 전달 차이를 구분. [Microsoft about_Character_Encoding](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_character_encoding?view=powershell-7): 파일/콘솔/파이프의 인코딩과 BOM 정책은 버전·cmdlet에 따라 다르다. 한글 경로/파일 및 외부 도구에서 byte와 text를 실제 확인.
## 실행
객체 pipeline의 property와 formatting output은 다르다. terminating/non-terminating error 및 native process exit code를 별도 처리. 성공 출력만으로 실제 작업 완료를 확정하지 않는다. 경로 공백/Unicode·working directory·환경변수/권한, module 지원, 상대 경로/파일 overwrite·dry run을 확인. 민감정보를 command/log에 남기지 않는다.
## 검증
임시 디렉터리의 한글/공백 파일, JSON/CSV encoding 왕복, 정상/실패 exit code, 재실행·오류 보고. 실제 PS 5.1/7 각각에서 실행 전 호환 보장 금지. 운영 시스템 설정·권한 변경/파괴 작업은 승인 없이 하지 않는다.
