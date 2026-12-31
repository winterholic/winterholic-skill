# Wave 19 — 서브·외부 원본 초도 처리
2026-12-31 · 기준 7a9f2022ffb1d39ca46dcb9f27a01422f8f6f339
- 14bcf5d: 자작 caveman·code-walkthrough 2개 개정.
- aeda363: 외부 및 서브 용도의 독립 가이드 6개.
- 이번: 25경로의 출처/권리/로컬 hash/적용 가이드/미검증 상태, 독립 motion fixture 및 링크.

## 결과
서브 11, 외부/adapter 14 경로를 실제 SKILL 및 Git tree 기준으로 확인. 2개 자작은 직접 개정, 23개는 기존 subtree 전체 hash 보존. 해당 23개는 원본 개작이 아닌 적용/출처/라이선스 검토 및 독립 가이드로 처리했다. 외부 최신 upstream commit/tag와 라이선스 전체·자산·설치본의 정합은 미확정. Next-best-practices와 nextjs/upstream의 SKILL blob 동일 확인. DOCX/PDF/PPTX/XLSX는 로컬 proprietary 라이선스의 명시 제한으로 신규 복제/배포/설치/개작 보류; 기존 공개 이력 정리는 별도 소유자 검토. frontend-design의 선언 라이선스 파일 부재. 공개 라이선스의 적법성 최종 판단 아님.
## 공개 근거
Next 공식 cache/use cache/version16/Turbopack, React memo, W3C 2.3.3/C39, Google Cloud Gemini Agents/Managed Agents/Interactions/SDK/모델 안내, shadcn CLI/2026-07 base 변경/registry, PostgreSQL EXPLAIN/row security, Microsoft Learn OOXML 및 PDF Association Tagged PDF의 공개 검색 발췌 확인. 공식 문서 최신 정보와 원본 pin은 별개.
## 검증
[fixtures/wave19](fixtures/wave19/README.md): 실제 Chromium 3/3, 정상/감소 모션 및 키보드 전환과 의도된 결함 검출. repo API의 recursive tree 비교로 23개 subtree 유지, 2개 로컬 SKILL 변경 확인. 새로운 checker의 실제 로컬 실행은 미실행. 외부 API/설치/번들 실행, Office/PDF 실물, Next/React build, 실제 디자인 및 독립 A/B/C·holdout 미검증. 하네스·외부 원본 변경 없음.
## 상태
기존 229개 초도 개정 + 이번 2개 로컬 직접 개정 + 외부 및 서브 원본 보존 검토 23개 = 254개 경로 초도 처리. 직접 개정 231, 보존 검토 23. 신규 12개 구현(수락 미완료). 이것은 검토·개정 범위의 도달이지 254개 심층 감사/품질 인증이 아니다. 후속은 기존 원전/참조/스크립트 정합·실제 실물 및 블라인드 A/B/C 평가·설치/후보 격리·권리 이슈와 보존 상태 해결. 구 work queue의 NOT_AUDITED는 전체 감사 상태이며 완료로 일괄 덮어쓰지 않는다.
