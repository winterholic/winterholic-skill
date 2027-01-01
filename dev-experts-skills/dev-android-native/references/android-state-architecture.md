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

## v3: 수명과 복원의 경계
Activity recreation과 process recreation, destination 제거, 사용자의 task 제거/force stop은 서로 다른 사건이다. ViewModel은 해당 owner의 수명과 configuration change에서 유지되지만 process memory가 소멸하면 새로 만들어진다. SavedStateHandle/rememberSaveable은 OS가 저장·복원하는 작은 UI 상태에 적합; process kill 모든 경로에서 영구 저장을 약속하지 않는다. route ID/검색어/스크롤 anchor와 실제 DB row/이미지/모델을 구분. saved ID가 삭제되거나 권한이 바뀌면 현재 저장소로 다시 확인하고 fallback. 저장 state의 복원과 화면 UI state의 재계산/로드·오류를 분리한다. Compose state saving 공식 문서 검색 발췌의 권고: 화면 상태 전체를 Bundle에 넣지 않고 작은 UI 요소 상태를 저장해 data layer에서 다시 구성. Bundle transaction size는 개별 값뿐 아니라 공유 transaction의 영향을 받으며 한도를 정상 저장 설계의 목표로 삼지 않는다.
remember는 composition lifetime, rememberSaveable은 saveable registry의 지원 조건, ViewModel은 owner. stable Lazy list key를 사용하고 mutable object/list의 in-place 변경을 관찰 가능한 상태 변경으로 오인하지 않는다. stable/immutable annotation이 사실과 다르면 UI 갱신이 누락될 수 있고 recomposition 횟수만으로 비용을 판단하지 않는다. StateFlow는 최신 상태를 표현하고 equality conflation이 있을 수 있으므로 모든 업무 event의 durable queue가 아니다. one-time event를 화면이 수집할 때만 전달하는 것이 필요한지, 업무 결과를 지속 상태로 관측해야 하는지 결정. 권한/로그인/오프라인/요청 미확정은 각각의 상태.
## v3: 코루틴과 생명주기
viewModelScope의 owner 종료, lifecycleScope의 destruction, repeatOnLifecycle의 STARTED 등 활성 조건, LaunchedEffect의 composition/key 수명을 구분. Android 공식 API는 repeatOnLifecycle에서 조건 이탈 시 block 취소, 다시 진입 시 이전 실행 종료 뒤 재실행하는 계약을 설명한다. onCreate/onViewCreated 등에서 한 번 설치하고 Fragment View는 viewLifecycleOwner에 맞춘다. 여러 Flow를 동시에 collect하려면 각 collect가 suspend하기 때문에 필요한 child coroutine 분리. Compose의 collectAsStateWithLifecycle은 기본 STARTED 조건으로 collection을 관리; upstream 공유 정책(WhileSubscribed 등) 및 실제 IO 종료는 별개다. LaunchedEffect는 반드시 사용자가 보고 있음을 뜻하지 않음(예: 인접 pager page). 화면 analytics/permission prompt의 실제 visibility와 composition 조건을 구별.
Kotlin suspend는 nonblocking이나 background dispatcher를 자동 보장하지 않는다. CPU/IO에 맞게 dispatcher 및 main-safe repository를 설계하고, structured concurrency에서 child failure/cancellation 전파 및 supervisor의 의미 확인. CancellationException을 일반 오류로 삼켜 작업을 계속하지 않는다. finally에서 자원 해제하되 suspending cleanup이 필요한 경우 제한된 NonCancellable scope를 검토. 기존 blocking native call은 cancel 후에도 계속 실행할 수 있으므로 실제 완료와 resource permit 수명을 분리. 검색의 revision 검사는 동일한 state owner/dispatcher에서 check+commit이 원자적이어야 함; concurrent writer에는 Mutex/atomic state update 등 실제 계약 필요.
## v3: 오프라인 데이터와 지속 작업
Room/파일/DataStore의 선택은 query/transaction/schema와 크기·복구 요구에 따라. 로컬 authority와 서버 version·conflict/outbox/미확정 결과를 명시하고 process 종료에도 보존해야 하는 intent는 durable store. WorkManager의 scheduling constraints와 unique work/retry는 업무 멱등성을 자동 보장하지 않는다. 권한 거절·네트워크 종료/재개·background 제한 및 OS version에 맞춰 사용자에게 현재 상태와 안전한 재시도 제공.
## 실제 실행
[W3-E 개발용 실물](../../../docs/refactoring-plan-v3/pilots/native-model-contracts/README.md): Kotlin/JVM 1.9.0 + kotlinx.coroutines의 runBlocking fixture에서 저장 ID의 순서 변경/삭제에 따른 복원, cancelAndJoin 후 finally, revision 비교로 늦은 결과 거부. 동일 dispatcher 사례이며 multithread correctness, 실제 ViewModel/SavedStateHandle/Bundle/Compose/Activity/process lifecycle을 검증하지 않음.
원전 2027-01-01: https://developer.android.com/develop/ui/compose/state-saving (공식 검색 발췌, direct open 실패), https://developer.android.com/reference/androidx/lifecycle/RepeatOnLifecycleKt 및 https://developer.android.com/topic/libraries/architecture/coroutines (관련 검색 발췌). 실제 Android SDK/모든 버전별 API 계약 미검증.
