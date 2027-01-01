---
name: dev-sdk-design
description: "SDK·프레임워크 공개 계약·확장성·호환성·개발자 경험 전문 후보. 외부 소비자의 public API/ABI/wire·plugin contract·패키징/지원 정책. HTTP 서비스만의 계약은 REST API, 내부 모듈 구조는 system/clean architecture, 기술 문서는 tech-writing. 내부 private 함수의 무의미한 프레임워크화 금지. 수락 전 자동 라우팅/설치 등록 금지."
---

# dev-sdk-design — SDK·프레임워크 공개 계약·확장성·호환성·개발자 경험
> 기준: 2026-12 · IMPLEMENTED_UNVALIDATED. 명시적 후보 검토용; 활성 카탈로그 미등록.

## 책임 경계
외부 소비자의 public API/ABI/wire·plugin contract·패키징/지원 정책. HTTP 서비스만의 계약은 REST API, 내부 모듈 구조는 system/clean architecture, 기술 문서는 tech-writing. 내부 private 함수의 무의미한 프레임워크화 금지.
프로젝트의 목표와 지원 환경·기존 계약을 우선. 실제 버전/권한/라이선스 확인 후 작업한다.
## 지식 지도
- `references/public-contracts.md` — 해당 전문 지식과 판단 분기·반례·검증 계약.
- `references/consumer-quality-release.md` — 해당 전문 지식과 판단 분기·반례·검증 계약.
- `examples/pilot-brief.md` — 개발용 합성 과제와 한계(holdout 아님).
## 핵심 안티패턴
- 내부 테스트 green을 외부 설치 합격으로 취급 금지. 위 지식의 원인·대안·실제 검증으로 판단.
- SemVer 숫자만으로 ABI 호환 선언 금지. 위 지식의 원인·대안·실제 검증으로 판단.
- 불필요한 공개 타입·extension point 남발 금지. 위 지식의 원인·대안·실제 검증으로 판단.
- 기존 오류/기본값 의미 변경 누락 금지. 위 지식의 원인·대안·실제 검증으로 판단.
- 비공개 consumer 코드 복제 금지. 위 지식의 원인·대안·실제 검증으로 판단.
## 증거 계약
사용자 목표/지원 범위와 불변식을 고정한다. 실제 증상과 원인 가설을 구분하고 버전·환경을 명시한 최소 재현 및 대조를 선택한다. 정적·합성 검증과 실제 환경 결과를 구분. 증거·재현 방법·잔여 위험 및 미검증을 남긴다. 기존 조합 대비 A/B/C 독립 평가와 별도 holdout 전 수락하지 않는다. 실제 프로젝트 비공개 소스/키/데이터의 공개 저장소 반입 금지.
## 개발용 평가
SDK-01~03: 작은 provider SDK 및 두 독립 소비자, 공개 symbol/behavior/upgrade 계약, clean install. 기존 symbol fixture에 더해 실제 로컬 npm pack/install 및 두 소비자의 6개 기대 결과를 확인. 외부 registry/ABI·TypeScript·plugin·독립 quickstart 및 전체 SDK-01~03은 미완료. 후보 비활성 유지.

## v3 판단 연결
`references/public-contracts.md`의 행동 호환성/기본값·오류 의미와 `references/consumer-quality-release.md`의 실제 tarball 설치 반례를 참고. 내부 구현의 변경과 공개 계약의 변경, 버전 숫자 및 실제 consumer evidence를 구분.
