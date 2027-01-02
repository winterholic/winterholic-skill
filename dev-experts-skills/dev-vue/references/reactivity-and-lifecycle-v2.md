# Vue: 반응성 연결과 수명
2026-12-31 · 전문 판단
공식 [Reactivity API: Core](https://vuejs.org/api/reactivity-core.html) 검색 발췌 확인. onWatcherCleanup은 Vue 3.5+의 동기 등록 제약을 확인; callback onCleanup과 버전별 의미 구분.
## 값과 반응성
ref/reactive는 추적 경로가 다르고 reactive 객체의 primitive 구조분해는 연결을 끊을 수 있다. toRefs/computed/getter 선택. 단 Vue 3.5+ script setup의 defineProps reactive destructure는 compiler 변환이 적용되는 별도 경우; 모든 구조분해 금지 아님. readonly/props의 깊은 변경과 소유권 주의. computed는 순수 파생, watch는 부수효과.
## 수명
watch source와 flush pre/post/sync의 DOM 시점·batching 비용. async watchEffect는 첫 await 이전 동기 추적 범위에 주의. stale request cleanup과 revision 확인, async 생성 watcher의 자동 해제 조건 확인. list key는 업무 정체성, v-model의 소유자와 수정 draft를 구분. composable의 구독/타이머 cleanup.
## 검증
실제 Vue 버전으로 행 재정렬/삭제, watcher 중복/취소, unmount, SSR hydration 및 렌더 타이밍 검증. Vue Devtools와 browser trace로 계산·DOM 비용 분리. Composition/Options API는 기존 프로젝트 및 팀 계약 기준; 무조건 변환하지 않는다. 실제 Vue runtime 미실행.

## v3 판단 — 비동기 의도와 결과의 소유권
[Vue Watchers](https://vuejs.org/guide/essentials/watchers.html). 요청 취소는 자원 절약이지 최신 결과의 보증이 아니다. 응답뿐 아니라 error/loading/finally도 현재 query 또는 요청 generation에 한해서 반영한다. 사용자가 A→B로 바꿨을 때 A의 느린 오류가 B 결과 위에 나타나거나 A의 finally가 B의 loading을 끄는 반례를 테스트. cleanup은 await 전에 등록하고, Vue 3.5+의 onWatcherCleanup은 동기 실행 구간에서 호출해야 한다. AbortController와 stale guard는 목적이 다르므로 필요하면 함께 사용한다.
watchEffect는 첫 await 이전에 동기 접근한 반응형 의존성을 추적한다. 명시 source가 더 명확하면 watch를 선택. DOM 측정은 flush:post/nextTick 등의 실제 갱신 시점과 분리; flush:sync는 batching을 우회하므로 남용하지 않는다. setup 중 동기 생성한 watcher는 일반적으로 unmount와 연결되지만 비동기 생성 watcher는 소유권과 stop 책임을 확인한다. 공용 JS race 모델은 generation 검증만 하며 Vue runtime/mount는 별도.

## W7 정합성 교정
[Vue reactivity API](https://vuejs.org/api/reactivity-core.html) onWatcherCleanup은 Vue 3.5+ 동기 실행 중 등록(첫 await 이전). callback 인자인 onCleanup과 버전/제약 구분. stale result를 적용하지 않는 generation guard와 네트워크 abort를 분리하고 watcher scope 종료도 고려. 실제 Node deferred promise 순서 테스트에서 늦은 이전 결과가 최신 결과를 덮지 않는 모델만 검증; Vue runtime 미실행.
