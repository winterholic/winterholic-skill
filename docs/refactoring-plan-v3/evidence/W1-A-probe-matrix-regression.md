# W1-A / 검사기 교정 및 전체 조합 재실행
2026-12-31 · baseline 27e1fdc66defea9de5c530b9b2401e7eda72cfdc. E-W1-A-005/006. AUDIT_IN_PROGRESS.

## 실제 실행
- Chromium 144.0.7559.96, Python Playwright: 기존 scenes.html (blob 627c64b567fdc59eff9b1500b0fceb3f7964f252), 새 test_matrix.py (d9257df09271808718c4b90e78363b32c43ea319). 320/390/768/1440 각각 32조합, 128/128 통과. min contrast 8.016189. DOM 이벤트 기반 문맥/장면/모달/편집 초기화, 문서 overflow, 오류 검사. 실제 키보드 전수 아님(이전 16 표본과 구분). 전체 접근성/미감 아님.
- Chromium에서 수정 예정 대비 함수 블록 자체(97247b941e5803cbc8530fb0e92aa3ce57c4906b)를 동일 보조 함수 계약으로 실제 실행. 저대비 및 18.66px bold 검출, high/large/nested/child 오탐 없음, alpha/gradient/modern/opaque ancestor/translucent 5건 unmeasured. 4.478089453577214 및 경계 4.499127559016169(반올림 금지). 전체 기존 ui_probe.js 실행은 미실행. 블록 Git hash 일치 확인.
- Python에서 수정 예정 parse_items/budget 함수 블록(8b4f1c806882dd2016ca19d9971202b6d5d24cdb) 실행: 19개 assertion 통과(비정상 입력/뷰포트/합 overflow/기존 계산). CLI 및 전체 기존 self-test 미실행. 새 테스트 파일 및 CLI 교정 포함, 후속 전체 실행 필요.
## 수정 및 한계
정확한 대비 비반올림, sRGB 0.04045, 14pt bold threshold 정밀 비교; 미지원 색/합성에서 보수적으로 unmeasured; 직접 텍스트로 조상 중복 감소. iframe 동일 출처도 미측정 표기. inlineException은 더 이상 자동 확정하지 않으며 inlineExceptionCandidate 추가(소비자 호환 확인 필요). viewport 0 falsy fallback 방지 및 입력 finite/nonnegative, 합 finite. 실제 overlap/가상 요소/SVG/스크린샷 기반 대비·예외 전체 미검증. W3C https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html 및 https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html 확인. 전체 설치·모델 A/B/C/독립 미감·기존 전체 번들 감사 미완료. UX 실제 복구 UI도 남음.
