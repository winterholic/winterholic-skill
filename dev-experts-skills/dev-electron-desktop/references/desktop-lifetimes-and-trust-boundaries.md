# 데스크톱 프로세스와 권한 경계
[Electron security](https://www.electronjs.org/docs/latest/tutorial/security/)와 [context isolation](https://www.electronjs.org/docs/latest/tutorial/context-isolation/)의 프로세스 격리·지원 API 원칙. 렌더러의 표시 상태와 앱의 권한 있는 기능을 구분하고 필요한 좁은 계약만 노출. 임의 실행·파일 전체 접근을 편의상 노출하지 않는다. 공식 안전 기본값 및 최신 지원 버전을 사용.
## 수명과 품질
창 생성/닫기/앱 종료/재열기, 다중 창, 작업의 취소·진행과 실제 소유자, main/renderer/worker 역할. 무거운 CPU 작업이 입력을 막는지 측정. 저장 위치·업데이트 artifact/서명/OS·architecture 및 사용자 데이터 migration/복구. 웹 미리보기 성공을 설치 앱 성공으로 간주하지 않는다.
## 검증
허가된 자체 앱의 정상 기능·권한 거부·창 재생성·offline/취소·update migration, 설치 artifact 및 실제 OS별 접근성/성능. 민감정보/타사 앱 탐색·보안 경계 우회 금지. 실제 Electron 실행 전 platform 품질 미검증.
