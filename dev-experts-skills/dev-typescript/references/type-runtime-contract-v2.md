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
정상 및 의도된 컴파일 실패 fixture, strict project tsc --noEmit, 런타임 잘못된 입력/새 상태 확인. TS transpile-only 실행과 typecheck 구분. wave8 JS 검사는 런타임 경계의 일부만 다루며 2027-01-01에는 TypeScript 5.8.3 실제 strict compile와 Node 실행을 추가했다.

## v3: 정적 증명과 실행 증거의 경계
TypeScript는 structural typing과 제어 흐름 내로잉으로 프로그램의 허용 동작을 제한하지만 soundness를 완전 보장하지 않는다. 개발자가 작성한 predicate의 반환 조건은 컴파일러가 의미적으로 검증하지 않으므로 항상 true인 isPayload도 그 타입으로 좁혀진다. assertion, any, 선언 파일, 잘못된 overload, mutation·외부 응답은 모두 경계를 무너뜨릴 수 있다. satisfies는 표현식의 assignability를 검사하고 일반적으로 추론의 유용한 정보를 유지하는 수단; JSON의 값/타입/범위·정규화는 parser가 해야 한다. 외부 값의 형태·필수/누락/nullable·숫자/날짜·단위·허용 enum 및 오류 정책을 설계하고, 성공 시 내부 모델로 변환. 불필요한 키 허용/제거/거부·버전 호환·변환 후 값의 유효성도 명시. 날짜 문자열을 new Date로 변환하는 것만으로 유효한 날짜가 보장되지 않는다.
exactOptionalPropertyTypes는 property가 존재하지 않는 경우와 존재하지만 값이 undefined인 경우를 구분하는 대입 계약을 강화. 읽기 결과는 여전히 undefined가 가능. PATCH의 미지정/명시 null(삭제 등)/정상 값의 의미와 직렬화에서 undefined가 생략되는 동작을 구분. noUncheckedIndexedAccess는 일반 index 접근에서 누락 가능성을 드러내지만 모든 배열 경계·mutation·런타임 검증의 대체가 아니다. 둘 다 strict와 별도 설정. discriminated union은 배타 상태에 유용하며 background refresh처럼 이전 data와 loading의 공존이 유효한 경우 별도 상태축/명시적인 변형으로 모델링. readonly는 깊은 freeze가 아니며 aliasing을 막지 않는다. @ts-expect-error는 다음 줄의 오류 유무만 보며 특정 진단 코드가 맞는지는 별도 검증.
## v3: 도구와 모듈 경계
파일이 script로 처리되면 최상위 이름이 전역 선언과 충돌할 수 있음. moduleDetection·package 설정·moduleResolution·target·lib와 실행 host의 차이를 확인. export {}는 모듈을 명시하는 한 방법. tsc 성공, emit/transpile 성공, 실제 Node/browser 로딩, 기능 실행은 각각 다른 검증. target lowering이 표준 라이브러리/polyfill 가용성을 보장하지 않는다. 테스트 목적의 의도된 오류 fixture와 실제 운영 억제를 구분; 타입 검사 exit code와 실행 결과 모두 검증한다.
## 실제 재현
[typescript_contracts.ts](../../../docs/refactoring-plan-v3/pilots/language-runtime-contracts/typescript_contracts.ts): TypeScript 5.8.3 --strict --exactOptionalPropertyTypes --noUncheckedIndexedAccess --target es2022 --module commonjs compile 및 Node 22.16.0 실행 PASS. 초기 TS2451 lib.dom name 충돌은 export {} 추가 후 통과. 거짓 predicate가 잘못된 값을 좁히는 현상, parser의 잘못된 값 거부/정상 0 수락, absent vs present undefined 및 index 누락을 확인. expect-error는 두 flag의 의도된 negative control. 실제 zod/프레임워크/TS 6·7·마이그레이션/대규모 빌드 성능 미실행. 공식 https://www.typescriptlang.org/tsconfig/exactOptionalPropertyTypes.html 관련 본문 2027-01-01 확인; handbook narrowing 관련 기존 발췌 유지.
