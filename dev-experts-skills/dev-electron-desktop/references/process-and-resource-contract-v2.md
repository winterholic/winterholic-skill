# Electron: 데스크톱의 프로세스와 자원 계약
2026-12-31 · 전문 판단
공식 [IPC](https://www.electronjs.org/docs/latest/tutorial/ipc), [Performance](https://www.electronjs.org/docs/latest/tutorial/performance) 검색 발췌 확인.
## 책임과 수명
main은 앱/창/OS 기능, renderer는 UI, preload는 최소화된 명시 계약. 창 생성/닫기·재생성·앱 종료, macOS/Windows 차이 및 background 작업 owner. IPC 호출의 입력/출력 schema, 대상 창 권한·오류/취소/timeout·구독 해제. 넓은 범용 명령/파일 권한을 노출하지 않는다. 신뢰되지 않은 콘텐츠와 권한 있는 로컬 기능의 경계를 유지.
## 성능
main event loop가 막히면 여러 창이 영향. 동기 IPC를 피하고 무거운 작업은 worker/utility process 후보. 대용량 transfer/복사·queue 제한 및 취소, renderer 재시작 시 상태 복원. window 수·프로세스별 heap/RSS·CPU·시작시간/응답성 측정. 업데이트·서명·호환성 및 실패 복구는 OS별 공식 절차.
## 검증
자체 앱의 다중 창, 닫기/재열기, IPC 거부/실패·cleanup, offline update 및 OS 실기기 smoke. browser DOM 검증은 Electron 프로세스/배포 검증 아님. Electron 미실행.

## v3 판단 — IPC는 권한 경계이지 단순 RPC가 아니다
[Electron security](https://www.electronjs.org/docs/latest/tutorial/security/). contextIsolation/sandbox/nodeIntegration 설정은 기본 방어이고 preload에서 expose한 함수는 여전히 renderer의 호출 권한이다. 파일 열기, 쓰기, 외부 URL, credential 접근 등 기능별 allowlist를 설계하고 모든 IPC handler에서 sender frame·허용 origin·인자·사용자 동의/업무 권한을 검증한다. URL substring 비교로 origin을 판정하지 않고 파싱된 origin/허용 프로토콜을 명시. 허용된 창의 navigation/subframe도 신뢰 경계에 포함한다. 임의 fs 경로 대신 사용자 선택 리소스 등 범위가 제한된 capability 검토; path traversal/symlink 및 TOCTOU는 실제 플랫폼 파일 API에 맞게 방어한다.
장시간 작업은 main event loop를 막지 않고 job ID, 진행률, 취소, renderer 소멸 시 처리 정책을 명시. 창 재생성 시 global listener 중복 등록 및 native process orphan을 확인. 코드 서명·업데이트 검증은 플랫폼/updater 버전별 설치·실패·롤백 시나리오로 확인한다. 실제 Electron 런타임/서명/IPC 통합 NOT_RUN.

## W7 정합성 교정
[Electron Security](https://www.electronjs.org/docs/latest/tutorial/security/)의 모든 IPC sender 검증과 navigation, permission, raw IPC 노출 금지 원칙. 정확히 파싱한 origin 비교와 window/frame·capability 검증을 함께 적용; URL 문자열 prefix 비교는 다른 origin을 받아들일 수 있음(가상 .test URL, Node URL parser 실제 검증). file/custom scheme은 origin 표현이 다른 경우가 있으므로 등록된 protocol과 window identity 계약 사용. Electron 실제 IPC 미실행.
