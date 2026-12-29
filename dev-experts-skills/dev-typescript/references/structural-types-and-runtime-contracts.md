# 구조적 타입과 런타임 계약
TypeScript는 구조적 호환성을 사용한다. 동일 구조를 가진 값은 의도상 다른 의미라도 대입될 수 있다. 브랜드 타입은 단위/ID 혼동을 막는 후보이나 생성 경계에서 실제 검증해야 한다. 타입 assertion은 runtime 검사 아님. unknown→검증→도메인 타입, discriminated union→exhaustive handling, 실패/미정/empty를 의미별 모델링. [Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing). type guard의 잘못된 구현은 컴파일러가 증명하지 않는다.
## 선택
| 문제 | 후보 | 주의 |
|---|---|---|
| 입력 계약 | runtime schema/직접 parser | 실제 유효 값/범위, 추가 필드 정책 |
| 상태 | 구별 union | 가능한 전이와 오류 모델 |
| 외부 JS/legacy | unknown/정확한 declaration/제한적 any | 전염 방지, migration 비용 |
| generic | input/output 관계를 보존 | 불필요 conditional/mapped type 복잡도 |
strictNullChecks, exactOptionalPropertyTypes, noUncheckedIndexedAccess는 서로 다른 계약; 실제 tsconfig와 라이브러리 declaration·module resolution·빌드 환경을 고정. undefined와 property absence 및 JSON serialization 차이. satisfies는 검사를 수행하지만 runtime 값에 효과 없음.
## 검증
tsc --noEmit 등 compile-time positive/negative fixture와 실제 JSON decode 실행을 별도. 기존 consumer의 source/API contract와 emitted JS·package export를 확인. 타입 오류 0은 업무 데이터 검증이나 runtime 성공 증거가 아니다.
