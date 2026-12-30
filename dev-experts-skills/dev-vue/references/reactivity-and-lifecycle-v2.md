# Vue: 반응성 연결과 수명
2026-12-31 · 전문 판단
공식 [Reactivity API: Core](https://vuejs.org/api/reactivity-core.html) 검색 발췌 확인. onWatcherCleanup은 Vue 3.5+의 동기 등록 제약을 확인; callback onCleanup과 버전별 의미 구분.
## 값과 반응성
ref/reactive는 추적 경로가 다르고 reactive 객체의 primitive 구조분해는 연결을 끊을 수 있다. toRefs/computed/getter 선택. 단 Vue 3.5+ script setup의 defineProps reactive destructure는 compiler 변환이 적용되는 별도 경우; 모든 구조분해 금지 아님. readonly/props의 깊은 변경과 소유권 주의. computed는 순수 파생, watch는 부수효과.
## 수명
watch source와 flush pre/post/sync의 DOM 시점·batching 비용. async watchEffect는 첫 await 이전 동기 추적 범위에 주의. stale request cleanup과 revision 확인, async 생성 watcher의 자동 해제 조건 확인. list key는 업무 정체성, v-model의 소유자와 수정 draft를 구분. composable의 구독/타이머 cleanup.
## 검증
실제 Vue 버전으로 행 재정렬/삭제, watcher 중복/취소, unmount, SSR hydration 및 렌더 타이밍 검증. Vue Devtools와 browser trace로 계산·DOM 비용 분리. Composition/Options API는 기존 프로젝트 및 팀 계약 기준; 무조건 변환하지 않는다. 실제 Vue runtime 미실행.
