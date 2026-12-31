# 외부·온디맨드 스킬 적용 가이드 v2
2026-12-31 · 25개 경로 초도 검토. 원본을 덮어쓰지 않고 기존 로컬 스킬과 독립 가이드를 구분한다.

**설치 또는 재배포 승인 목록이 아니다.** [source-review.json](source-review.json)은 현재 저장소 Git 객체의 pin과 확인한 메타데이터를 기록한다. 실제 upstream commit/tag, 권리, 설치 환경은 별도 확인. UNKNOWN을 승인으로 바꾸지 않는다. 모든 25개 행은 독립 실행/수락 미검증이다.

## 적용 순서
1. 요청의 책임과 실제 설치 환경에 맞는 기존 활성 전문가/스킬을 선택. 이 문서들은 새 자동 트리거가 아니다.
2. 해당 경로의 source-review 기록과 아래 가이드에서 필요한 내용만 읽는다. 설치되어 있지 않거나 권한/출처가 미확인인 원본은 읽기/실행/복제를 강제하지 않고 독립 가이드와 공식 자료를 사용한다.
3. 원본을 갱신하려면 upstream repo/path/commit, 라이선스 전문·고지·자산/의존성, 로컬 diff·버전·실제 테스트를 확인한 뒤 별도 변경한다. upstream 스냅샷 자체는 편집하거나 독립 설치하지 않는다.
4. 실제 사용/설치에서는 호스트의 발견 규칙과 파일 존재를 확인하고, 별도 평가 중인 신규 12종은 일반 자동 호출에서 제외한다. 실제 설치/동기화 필터는 이번 미검증.

## 독립 지식
- [모션·캔버스·프론트 디자인](motion-and-design.md)
- [문서·PDF·프레젠테이션·스프레드시트](document-production.md) — 기존 4개 proprietary 원본을 사용하지 않는 독립 경로.
- [Next.js·React·Turbopack](next-react.md)
- [Gemini 플랫폼 API](gemini.md)
- [기획·리뷰·세션 증류](review-and-distill.md)
- [shadcn·PostgreSQL](database-and-components.md)
- 자작 [caveman](../../sub-skills/caveman/references/meaning-preservation-v2.md), [code-walkthrough](../../sub-skills/code-walkthrough/references/mental-model-and-evidence-v2.md).

## 현재 차단 사항
- docx/pdf/pptx/xlsx의 로컬 LICENSE.txt에 복제·재배포·개작 제한이 명시되어 있다. 공개 저장소에 기존 파일이 있다는 사실은 권리 증명이 아니다. 권한 확인 전 해당 원본의 신규 배포/설치/개작을 보류한다. 기존 공개 이력까지 정리하는 조치는 권리 검토와 별도 소유자 결정 필요.
- frontend-design의 선언된 LICENSE.txt는 현재 트리에 없다. 다른 외부 스킬의 upstream revision과 일부 라이선스 전문도 미확인이다.
- sub-skills/next-best-practices/SKILL.md와 imported-sub-skills/nextjs/upstream/SKILL.md의 blob은 일치한다. 모든 번들이 같은 것은 아니다. 중복 자동 로드를 피한다.
- 스냅샷 23개 경로의 전체 subtree hash는 wave19의 개정 전후 동일. 로컬 2개 경로만 원본 SKILL을 수정했다.

[검증 스크립트](check_sources.py)는 Git 객체 보존과 가이드 파일 존재를 확인하는 읽기 전용 도구다. 출처의 법적 정당성, 최신 버전, 실제 모델 품질/설치를 보증하지 않는다.
