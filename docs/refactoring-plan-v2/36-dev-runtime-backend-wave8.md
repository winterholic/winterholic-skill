# Wave 8 — DEV 언어·런타임·백엔드
2026-12-31 · 기준 363741fe8f59c9a5bf56e76629132609114fbfb8
- ab9dfbe: Python, TypeScript, JavaScript, Java, Go, Rust, SQL, C/C++.
- d367f5a: C#/.NET, Kotlin, FastAPI, Django, Spring, Spring JPA, NestJS, Concurrency.
- 이번: 실제 실행 fixture 및 기록.
## 지식 보강
객체/값/수명·타입/외부 입력·취소/스케줄링·SQL grain/NULL/window·transaction/commit·프록시·DI 수명·요청 파이프라인. 기존 frontmatter 보존 및 판단 reference 연결. NestJS 요청 순서 오류 교정, Hibernate 7.4+ collection fetch pagination 변경을 버전/DB 조건부로 설명. Java Optional, SQL keyset, C++ 비소유 view, Spring DI 등 절대 규칙 완화.
## 원전
Python asyncio, TypeScript narrowing, MDN execution model, Dev.java virtual threads, Go context, Rust Book borrowing, PostgreSQL window functions, cppreference lifetime, Microsoft DI lifetimes, Kotlin cancellation, FastAPI async/lifespan, Django transactions, Spring transaction, Hibernate 7.4, NestJS lifecycle/scopes 공식 자료의 공개 검색 발췌 확인. cppreference는 커뮤니티 자료. 원전 전문 및 모든 기존 reference/script의 전수 검증은 하지 않았다. 기존 버전 라벨을 임의로 최신화하지 않고 설치 버전 확인을 명시.
## 실행
[fixtures/wave8](fixtures/wave8/README.md) Python unittest 5/5, Node 4 behavior groups, TypeScript strict compile exit 0 with 2 expected type errors. 실제 Python/SQLite/FastAPI TestClient/Node/tsc 실행; Java/Go/Rust/C/C++/C#/Kotlin/Django/Spring/JPA/Nest 실제 빌드 및 부하/외부 DB 통합 NOT_RUN. 독립 A/B/C/holdout/설치 검증도 NOT_RUN.
## 상태
기존 BIZ 52/52, DEV 16/92, 전체 68/254 초도 지식 개정. 신규 12/12 구현 유지(독립 수락 미완료). 다음 DEV 아키텍처·API·데이터베이스·분산/메시징 등 연관 도메인. 품질 검증 완료율과 구별.
