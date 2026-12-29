# 클린 아키텍처: 기술이 아니라 정책의 변경을 격리한다

Cockburn 2005 Ports & Adapters 원문(S02, Intent/Motivation, 23–41행)의 핵심은 UI/DB 밖에서도 애플리케이션을 구동하고 독립 검증할 수 있게 하는 것이다. 레이어 이름과 수, 모든 클래스의 인터페이스가 본체가 아니다. S02는 원문 사이트로 redirect된 도구 제공 텍스트이며 전문은 열람하지 않았다.

## 경계 깊이 선택
가상의 예약 요금 계산: HTTP와 배치의 형식은 다르지만 가격 단위, 할인·반올림, 오류 의미가 같다면 하나의 업무 정책을 두 진입점에서 호출한다. HTTP status와 CSV 파싱 실패는 adapter 책임이다. 가격 계산이 DB를 직접 조회하지 않고 필요한 값만 받으면 작은 순수 함수로도 충분하다.
| 변화 압력 | 유효한 선택 | 비용/반례 |
|---|---|---|
| 한 CRUD 진입점, 단순 규칙 | framework model + 명시적 transaction | 중복 DTO와 repository가 이득 없이 늘 수 있음 |
| 여러 진입점·동일 정책 | 공유 application function + thin adapter | 호출 계약·매핑의 책임이 필요 |
| 외부 공급원/결과 오류가 자주 바뀜 | 목적 언어의 port + adapter | provider 의미를 숨기면 오히려 디버깅 어려움 |
| 내부/외부 지원 API를 각각 공개 | 명확한 contract boundary | 버전·변환·호환성 비용 |
port의 이름은 getReservation 같은 목적을 드러내고, provider-specific timeout·오류·partial response를 필요한 업무 상태로 번역한다. catch-all 예외 하나로 합치지 않는다. 모든 인프라 설정을 내부 정책으로 끌어오지도 않는다.

## 검증
실제 변경 과제(새 진입점, 공급원 변경, 정책 변경)에서 수정 위치, 독립 테스트, 오류 계약과 읽기 비용을 비교한다. architecture_evolution.py의 두 adapter는 같은 정책과 결과를 호출하는 작은 예제다. 실제 HTTP 프레임워크·DB 교체·의존성 그래프 분석 및 성능은 미검증. 테스트가 쉽다는 이유만으로 의미 없는 계층을 보존하지 않는다.

## 근거 범위
2026-12-30 KST. 실제 확인된 부분만 원전 사실로 사용한다. 출처 ID·위치·접근 수준은 docs/refactoring-plan-v2/evidence/deep-evolution-20261230/source-registry.tsv. 예제는 독자 합성. 전체 기존 reference, 실제 대상 시스템, 독립 A/B/C 미검증.
