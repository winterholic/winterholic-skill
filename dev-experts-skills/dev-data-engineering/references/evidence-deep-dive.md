# 데이터 엔지니어링: 완전성, 관측 시점과 전달 증거

Apache Beam Basics S05(409–425행)는 event time과 processing time, watermark가 추정이라는 점 및 late data trigger를 설명한다. 이 개념은 batch pipeline에서도 수집 실행 성공과 실제 데이터 coverage를 혼동하지 않도록 적용할 수 있다.

## 다섯 개의 서로 다른 진척
| 항목 | 관측 | 잘못된 대체 |
|---|---|---|
| 실행 성공 | worker run ID, 상태, 오류 | 데이터 완전성 |
| 기대 범위 | 원천 발행 달력, entity 유효기간, 이용 가능 시작/종료 | 모든 날짜 동일 기대 |
| 실제 관측 | 저장된 고유 key, 누락·revision·시점 | fetch row count |
| 전송 성공 | 목적지 receipt와 실제 commit | HTTP 200만 확인 |
| 최신성 | 원천 available_at, 현재 revision, 지연 상태 | 수집 시간만 갱신 |

예: expected day 1–4, 실제 1,2,4의 경우 마지막 관측일은 최신이어도 day3이 누락이다. day2 revision1은 day2 공개 20, revision2는 day5 공개 22라면 day3 시점 분석에서는 20을 선택해야 한다. 원천이 revision의 순서나 available_at을 제공하지 않으면 추정으로 채우지 않고 한계를 기록. 휴장/미발표/적용 대상 아님과 실제 gap을 분리한다.
backfill은 source별 시간 범위·chunk, retry budget, checkpoint와 실시간 수집 경쟁, 수신의 key/version/hash, 정합 검사를 관리. 같은 key·revision에 다른 payload는 overwrite가 아니라 conflict 검토. 원천 최신 snapshot의 완전성 검증 없이는 partition replacement로 기존 기록을 삭제하지 않는다.
수집기와 영구 원장 소유자는 제품에 맞춰 분리할 수 있다. 수집기 stateless 요구를 무시하고 raw를 장기 중복 저장하지 않는다. 필요한 staging buffer의 보존 시간, receipt 재조회, 목적지 원본·정규화·감사와 권한 계약을 정의한다.

## 실물
SQLite의 gap 집합과 as-of/current revision, Python receipt model의 duplicate/conflict를 실행. 원천 API, 실제 거래일 calendar, 목적지 데이터 송수신, 분산 Beam 실행은 미검증.

## 근거 범위
2026-12-30 KST. 실제 반환된 원전 부분, 미검증 항목과 실행 증거는 docs/refactoring-plan-v2/evidence/deep-data-20261230/에 기록. 전체 기존 참고문헌 및 독립 A/B/C 미검증.

## 2차 실행 검증 (2026-12-30)
실제 로컬 DB에서 중복·조인 grain·시점별 revision·복구를 확인했다. 커밋 직전/직후 중단과 재처리에서 receipt와 effect가 일치했다. 원격 데이터 수집, 지연 도착/다른 스키마, 분산 체크포인트 및 실제 재수집은 미검증. [실제 실행 근거 및 제한](../../../docs/refactoring-plan-v2/evidence/phase2-dev-runtime-20261230/audit.md). 독립 A/B/C 및 최종 수락은 미완료.
