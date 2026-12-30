# Wave 8 executable development fixtures
Run from this folder with Python 3.11+ and compatible FastAPI/Pydantic/httpx installed, Node and tsc.
- python check.py
- node check.mjs
- tsc --strict --noEmit contract.ts

Observed 2026-12-31 in isolated environment: Python 3.13.5, SQLite 3.46.1, FastAPI 0.128.2, Node 22.16.0, TypeScript 5.8.3. Python five unittest methods passed (0.145s); Node four behavior groups passed; tsc exit 0, including two expected type diagnostics enforced by @ts-expect-error. Git blob hashes of the local executed source: check.py 4f4ed2ca053d9033974daf3c72677d1caaeb7a02; check.mjs 4db751ba19cc9b0f37b24bb90840d0df43c897cd; contract.ts 88b56deb03ccdfcc1e27a636ce73d49b1c320643.

Scope: own tiny examples only. Thread barrier illustrates a logical check-then-act race, not a general memory-model proof. SQLite is not PostgreSQL/MySQL/Hibernate. TestClient is not live ASGI deployment. Compiler fixture is not application runtime validation. No real external service, production DB, load or full framework test. Django unavailable; other language/framework runs not performed. No A/B/C or holdout.
