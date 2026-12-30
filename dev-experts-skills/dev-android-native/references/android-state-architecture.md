# Android 상태의 수명과 데이터
Android Developers Save UI state in Compose https://developer.android.com/develop/ui/compose/state-saving (2026-12-31 검색 발췌 확인): 일시 상태와 저장 가능한 작은 UI 상태, Activity/process recreation 구분. configuration change와 process death, 사용자가 종료한 경우를 같은 것으로 간주하지 않는다.
| 정보 | 후보 | 경계 |
|---|---|---|
| composable 내부 임시 상태 | remember | composition 이탈/재생성 |
| 작은 저장 UI 상태 | rememberSaveable | Bundle 크기 및 저장 가능한 형식 |
| 화면 로직 | ViewModel | configuration change 생존, process death는 별도 |
| route/filter 복구 | SavedStateHandle 또는 saveable ID | 대형 객체/DB 복제 금지 |
| 지속 데이터 | Room/DataStore/파일 | 원자적 변경·migration·오류 |
UDF: 화면은 state를 렌더, event로 의도를 전달, state holder/저장소가 변경을 관리. Flow 수집은 lifecycle 조건에 맞게, 독립 job 취소 및 stale response 거부. Compose recomposition은 View 전체 재생성이나 화면 lifetime 종료와 다름. 안정적인 item key, 값의 immutability/observable 변경, derived state 비용과 실제 recomposition trace 확인. Views/Compose interop에서는 lifecycle owner, disposer 및 이벤트 중복 처리.
## 오프라인·동기화
작은 앱은 필요한 계층만. 로컬 source of truth, sync conflict·재시도·idempotency·오프라인 상태 메시지, 데이터 migration. WorkManager는 지연 가능한 지속 작업에 적합한 후보이지 즉시 실행/정확한 시각 보장이 아니다. 현재 target/min SDK 및 OS 정책에 따라 foreground/background, notification/storage permission 동작을 확인한다. 사용자 거부 경로를 정상 상태로 취급.
## 화면
adaptive width/height·fold/tablet, insets·IME·window resizing, TalkBack·글자 배율·키보드·회전 및 process recreation에서 선택/편집/저장과 복귀를 확인.
