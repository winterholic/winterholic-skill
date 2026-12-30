# Electron: 데스크톱의 프로세스와 자원 계약
2026-12-31 · 전문 판단
공식 [IPC](https://www.electronjs.org/docs/latest/tutorial/ipc), [Performance](https://www.electronjs.org/docs/latest/tutorial/performance) 검색 발췌 확인.
## 책임과 수명
main은 앱/창/OS 기능, renderer는 UI, preload는 최소화된 명시 계약. 창 생성/닫기·재생성·앱 종료, macOS/Windows 차이 및 background 작업 owner. IPC 호출의 입력/출력 schema, 대상 창 권한·오류/취소/timeout·구독 해제. 넓은 범용 명령/파일 권한을 노출하지 않는다. 신뢰되지 않은 콘텐츠와 권한 있는 로컬 기능의 경계를 유지.
## 성능
main event loop가 막히면 여러 창이 영향. 동기 IPC를 피하고 무거운 작업은 worker/utility process 후보. 대용량 transfer/복사·queue 제한 및 취소, renderer 재시작 시 상태 복원. window 수·프로세스별 heap/RSS·CPU·시작시간/응답성 측정. 업데이트·서명·호환성 및 실패 복구는 OS별 공식 절차.
## 검증
자체 앱의 다중 창, 닫기/재열기, IPC 거부/실패·cleanup, offline update 및 OS 실기기 smoke. browser DOM 검증은 Electron 프로세스/배포 검증 아님. Electron 미실행.
