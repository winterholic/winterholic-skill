# TypeScript 정적 계약과 런타임의 간극

공식 Type Compatibility(S09, 167–171행)는 구조적 호환성과 타입 시스템의 의도된 비건전성(soundness 한계)을 설명한다. strict mode도 JSON의 실제 shape를 검사하지 않는다. type assertion과 user-defined guard는 실행 근거가 필요하다. 브랜드 타입은 서로 같은 구조의 ID/단위를 정적으로 분리하지만 생성 boundary가 유효성을 보장해야 한다.

## 실제 변경의 위험
optional property의 부재, 명시적 undefined, null, 배열 index 부재는 계약이 다르다. exactOptionalPropertyTypes/noUncheckedIndexedAccess 등 설정이 선택에 영향을 미친다. API 응답은 unknown에서 검증하여 union으로 변환하고 소비자의 exhaustive branch가 상태 추가를 인지하게 한다. library의 declaration과 emitted JS가 일치하는지, package exports 및 module resolution에서 실제 소비자가 import 가능한지 별도 확인. 복잡한 generic은 관계를 표현할 때 도입하고 값 validation을 대신하지 않는다.

## 검증
runtime-types.ts를 strict + exactOptionalPropertyTypes + noUncheckedIndexedAccess로 compile하고 기대 오류가 발생하는 @ts-expect-error 케이스 및 unknown parser의 실제 JS 결과를 검사. 최신 TS compiler release나 모든 module/binary 호환성을 검증한 것이 아니다.

## 근거 범위
2026-12-30. 실제 열람 범위 및 실행 여부는 docs/refactoring-plan-v2/evidence/deep-stack-20261230/ 참조. 기존 전체 참고자료·독립 A/B/C 미검증.
