# React Native: 렌더 경계와 장치 제약
2026-12-31 · 전문 판단
공식 [Performance Overview](https://reactnative.dev/docs/performance), [FlatList](https://reactnative.dev/docs/flatlist) 검색 발췌 확인. JS/UI thread 비용 분리, 가상화의 render window와 blank/메모리 tradeoff.
## 실행
JS state/render, native layout/animation, 이미지 decode·bridge/JSI 호출의 실제 비용을 profile. New Architecture의 세부 지원은 RN/Expo/native module 버전 확인. Expo는 운영 단순화 후보, custom native 기능/SDK/기업 정책에 따라 development build 또는 bare 선택. JS bundle 업데이트와 native binary 호환 범위 확인.
## 목록
FlatList는 viewport 밖 항목 상태의 생존 보장 없음. item ID, 외부 상태/selection, immutable prop 및 필요한 extraData. getItemLayout은 크기가 정말 예측 가능할 때. windowSize/batch tuning은 blank frame·메모리·touch latency 비교. 작은 목록에 가상화를 강제하지 않는다.
## 장치
앱 background/foreground·네트워크 전환·권한 거부·deep link·키보드/safe area·접근성 font scale. OS의 프로세스 종료 이후 중요한 draft 복원. 오프라인/재전송의 업무 상태 계약, 낙관 UI 오류 복구. release/profile 모드와 대표 저사양/고주사율 장치 검증. RN/Expo 실제 build/실기기 미실행.
