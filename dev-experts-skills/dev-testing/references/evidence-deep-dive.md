# 테스트 엔지니어링: 코드가 실행됐다는 것과 결함을 발견했다는 것은 다르다

Ham Vocke의 Practical Test Pyramid(S08, 103–105행)는 테스트를 다양한 granularity로 구성하는 비유와 실무 예제를 제시한다. 이번에는 소개·목차만 확인했다. coverage.py 공식 Branch coverage(S09, 7–31행)는 모든 줄이 실행되어도 가능한 제어 흐름의 일부가 실행되지 않을 수 있음을 설명한다. branch coverage도 올바른 단언이나 요구사항의 완전성을 증명하지 않는다.

## 실패 모델에 맞는 증거
| 계약 | 검증 | 그 검증이 놓치는 것 |
|---|---|---|
| 가격·반올림·오류 | 독립 oracle, 경계값·정상값 | 실제 API·DB |
| 여러 진입점 | adapter의 입력/출력 계약 | 실제 프레임워크·네트워크 |
| transaction | 실제 DB에 commit/rollback·제약 테스트 | 다른 DB 엔진의 격리 |
| 메시지 전달 | duplicate/crash window와 실제 broker integration | 외부 side effect |
| 사용자 전체 과업 | 실제 E2E와 실패/복구 | 모든 interleaving과 사용자의 인상 |

테스트 비용·신뢰도·디버깅 정보를 고려해서 가장 가까운 계층에서 검증하되 위험이 큰 boundary는 integration이 필요하다. 프로젝트별 커버리지 gate는 있을 수 있지만 고정 80%를 보편 기준으로 삼지 않는다. 높은 커버리지에 기대지 말고 critical invariant와 누락 분기를 검사한다. 합성 예제로 의도적인 rounding 오류가 기존 oracle에서 탐지되는지 확인. 이것은 mutation testing 도구를 실행했다는 뜻이 아니다. 테스트에서 fake가 실제 supplier와 호환되는지 따로 비교.
결과 보고: 대상 버전·명령·환경·pass/fail/skip·fixture 범위·재현 가능한 raw result. 독립 A/B/C와 실제 유지보수 비용, E2E를 별도 평가한다.

## 근거 범위
2026-12-30 KST. 실제 확인된 부분만 원전 사실로 사용한다. 출처 ID·위치·접근 수준은 docs/refactoring-plan-v2/evidence/deep-evolution-20261230/source-registry.tsv. 예제는 독자 합성. 전체 기존 reference, 실제 대상 시스템, 독립 A/B/C 미검증.
