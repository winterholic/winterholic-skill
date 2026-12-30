# TypeScript는 런타임 계약을 보완한다
2026-12-31 · 전문 판단
[TypeScript Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html) 공식 발췌 확인: 제어 흐름 분석, discriminated union과 never exhaustive check. 타입은 emit 후 보통 제거되며 as는 값 변환·검증이 아니다.
## 모델
선택적 필드가 많은 객체보다 허용 상태의 discriminated union. loading/success/error와 성공 데이터의 존재를 연결. default switch에서 never로 새 상태 누락을 검출. undefined/누락/null의 의미를 계약으로 분리. exactOptionalPropertyTypes 및 noUncheckedIndexedAccess의 활성 여부 확인. 객체의 readonly는 깊은 불변/런타임 동결을 보장하지 않는다.
## 경계
JSON.parse/외부 메시지의 결과를 unknown 경계로 취급하고 실제 schema·범위 확인. 숫자는 NaN/Infinity·정밀도, 날짜는 timezone, ID는 문자열 정책 검토. type guard의 반환 타입도 구현이 틀리면 거짓 보증. 런타임 검증 라이브러리 선택은 번들·오류·지원 버전·schema drift를 고려.
## 설계 선택
제네릭은 입력/출력의 관계를 보존할 때; union/overload는 상이한 계약을 표현할 때. 조건부/재귀 타입으로 복잡도를 늘리기 전에 소비 코드와 진단 품질 비교. satisfies는 표현의 assignability 검사를 돕지만 실행 검증 아님. 공용 API는 source/behavioral compatibility 별도.
## 검증
정상 및 의도된 컴파일 실패 fixture, strict project tsc --noEmit, 런타임 잘못된 입력/새 상태 확인. TS transpile-only 실행과 typecheck 구분. wave8 JS 검사는 런타임 경계의 일부만 다루며 TypeScript compiler 결과는 별도.
