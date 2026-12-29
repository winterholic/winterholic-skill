---
name: dev-sdk-design
description: "외부 개발자용 SDK/라이브러리·공개 API 계약·확장점·패키지/호환·DX·migration. HTTP 설계는 REST, 외부 공급원 연동은 integration, 제품 출시 판정은 release audit."
---
# dev-sdk-design

상태: staging 실험 후보, 자동 등록 금지. 외부 소비자의 실제 사용 경험과 장기 계약을 우선한다. 내부 추상화/테스트 수를 SDK 품질로 착각하지 않는다.

## 전문 판단
- 제품 목적·사용 환경·기존 계약·제약·권한을 먼저 확인. 필요한 참조만 로드하며 다른 전문가의 책임을 대체하지 않는다.
- 판단 조건·대안·비용·반례를 실제 환경/결과로 연결한다. 미검증·불확실성을 분리하며 임의의 완료/배포를 금지한다.

## 지식 지도
[public-contract-and-consumer-evolution.md](references/public-contract-and-consumer-evolution.md) — 책임·고급 판단·원전·실제 검증 과제.

## 수락
실제 실행/실물 및 독립 A/B/C·회귀/비용·책임 경계 확인 전 수락하지 않는다. 합성 fixture 결과는 해당 계약의 제한된 증거다.
