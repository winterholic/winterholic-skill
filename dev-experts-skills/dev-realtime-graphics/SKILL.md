---
name: dev-realtime-graphics
description: "실시간 렌더링·색관리·GPU 병목·자산 수명 전문 후보. Three.js/WebGL/WebGPU 중심의 렌더링 기술·성능·장애 진단. 조형·미적 의도는 3D/creative 담당, 게임 입력/상태/물리는 game-engineering, 일반 UI는 React/CSS 담당. 수락 전 자동 라우팅/설치 등록 금지."
---

# dev-realtime-graphics — 실시간 렌더링·색관리·GPU 병목·자산 수명
> 기준: 2026-12 · IMPLEMENTED_UNVALIDATED. 명시적 후보 검토용; 활성 카탈로그 미등록.

## 책임 경계
Three.js/WebGL/WebGPU 중심의 렌더링 기술·성능·장애 진단. 조형·미적 의도는 3D/creative 담당, 게임 입력/상태/물리는 game-engineering, 일반 UI는 React/CSS 담당.
프로젝트의 목표와 지원 환경·기존 계약을 우선. 실제 버전/권한/라이선스 확인 후 작업한다.
## 지식 지도
- `references/rendering-and-assets.md` — 해당 전문 지식과 판단 분기·반례·검증 계약.
- `references/performance-lifecycle.md` — 해당 전문 지식과 판단 분기·반례·검증 계약.
- `examples/pilot-brief.md` — 개발용 합성 과제와 한계(holdout 아님).
## 핵심 안티패턴
- FPS만 보고 품질 저하 무시 금지. 위 지식의 원인·대안·실제 검증으로 판단.
- sRGB와 수치 texture 동일 처리 금지. 위 지식의 원인·대안·실제 검증으로 판단.
- 전송 크기로 GPU 메모리 단정 금지. 위 지식의 원인·대안·실제 검증으로 판단.
- shared texture를 사용 중 dispose 금지. 위 지식의 원인·대안·실제 검증으로 판단.
- 문서상 WebGPU 지원만으로 호환 성공 선언 금지. 위 지식의 원인·대안·실제 검증으로 판단.
## 증거 계약
사용자 목표/지원 범위와 불변식을 고정한다. 실제 증상과 원인 가설을 구분하고 버전·환경을 명시한 최소 재현 및 대조를 선택한다. 정적·합성 검증과 실제 환경 결과를 구분. 증거·재현 방법·잔여 위험 및 미검증을 남긴다. 기존 조합 대비 A/B/C 독립 평가와 별도 holdout 전 수락하지 않는다. 실제 프로젝트 비공개 소스/키/데이터의 공개 저장소 반입 금지.
## 개발용 평가
RG-01~03: 동일 장면의 병합/instancing/LOD 및 색공간·자산 수명 대조. 기존 fixture에 더해 실제 Chromium에서 WebGL context 생성 실패와 Canvas2D 출력/강제 fallback 확인. 실제 GPU 렌더·프로파일·기기 호환 NOT_RUN.

## v3 전문 판단
`references/rendering-and-assets.md`의 공간 변환·linear 조명·asset 비용과 `references/performance-lifecycle.md`의 CPU/GPU pipeline·자원 소유권·fallback 및 context 복원 계약을 연결. 후보 비활성 유지.
