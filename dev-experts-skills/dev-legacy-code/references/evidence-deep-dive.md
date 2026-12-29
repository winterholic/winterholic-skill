# 레거시: 관찰된 행동, 정답, 전환 중 위험을 구분한다

Fowler Legacy Seam(S06, 74–104행)은 Feathers의 seam 개념을 바탕으로 의존성 교체·관측·이관을 설명하며 외부 배송비 함수를 주입하는 사례를 제시한다. 원전의 코드 복제 대신 별도 합성 요금 사례로 적용한다.

## 의미 있는 특성화
현재 시스템이 내놓은 결과는 관측값이지 정답이 아니다. 테스트 표에 OBSERVED, INTENDED, KNOWN_BUG, UNKNOWN을 분리한다. 예를 들어 회원 할인 결과가 예상과 다르면 정책의 근거·반올림 단위·기존 소비자 계약을 확인. 미검증 오류를 golden file에 영구 고정하지 않는다. 반대로 승인 없이 의미를 수정하지 않는다.
seam의 enabling point(동작 선택 지점)를 명확히 한다. 계산 함수의 의존성은 함수 인자, 네트워크/DB는 adapter 또는 fake, 규모가 큰 흐름은 기능 경계에서 전환. 테스트 전용 분기가 운영 동작을 바꾸지 않는지 확인한다.

## 전환 도중 실패
shadow 결과 비교는 읽기 전용·순수 연산을 우선한다. 기존 시스템과 새 시스템이 각자 예약, 알림, 결제를 수행하면 효과가 두 번 생길 수 있다. 한쪽만 authoritative writer, 다른 쪽은 비교 결과만 수집하고 PII/secret을 로그에서 제외. rollback은 code switch만이 아니라 전환 후 추가된 데이터의 호환 및 정합과 함께 설계.
죽은 코드 판정은 호출 추적의 기간과 드문 배치/feature flag/외부 API 사용을 고려. 관측 부재만으로 삭제하지 않는다. 작은 폐쇄 시스템의 재작성, 전환 자체가 불가능한 플랫폼 종료 등은 별도 비용 비교가 필요하다.
architecture_evolution.py는 정해진 oracle 및 순수 shadow 후 한 번의 local effect를 확인한다. 운영 트래픽, 실제 legacy repository나 데이터 migration은 실행하지 않았다.

## 근거 범위
2026-12-30 KST. 실제 확인된 부분만 원전 사실로 사용한다. 출처 ID·위치·접근 수준은 docs/refactoring-plan-v2/evidence/deep-evolution-20261230/source-registry.tsv. 예제는 독자 합성. 전체 기존 reference, 실제 대상 시스템, 독립 A/B/C 미검증.
