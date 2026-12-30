---
name: product-release-audit
description: "제품 전체 출시 준비 감사·RC/1.0·사용자 핵심 경험/운영/배포 artifact 판단. 단일 diff review 또는 작업 완료 확인과 구분. 배포 자체는 실행하지 않음."
---
# product-release-audit

상태: staging 실험 후보, 자동 등록 금지. 실제 사용 가능한 버전의 목표·필수 검증·위험과 운영 증거로 출시 여부를 판단한다. 체크리스트 숫자로 차단 결함을 상쇄하지 않는다.

## 전문 판단
- 제품 목적·사용 환경·기존 계약·제약·권한을 먼저 확인. 필요한 참조만 로드하며 다른 전문가의 책임을 대체하지 않는다.
- 판단 조건·대안·비용·반례를 실제 환경/결과로 연결한다. 미검증·불확실성을 분리하며 임의의 완료/배포를 금지한다.

## 지식 지도
[release-evidence-and-decision.md](references/release-evidence-and-decision.md) — 책임·고급 판단·원전·실제 검증 과제.

추가 선택 참고: `references/evidence-deep-dive.md` — 실제 판단 대조·반례·검증 범위.

## 수락
실제 실행/실물 및 독립 A/B/C·회귀/비용·책임 경계 확인 전 수락하지 않는다. 합성 fixture 결과는 해당 계약의 제한된 증거다.
