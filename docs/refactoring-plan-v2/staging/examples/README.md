# Staging comparison fixtures

All fixtures are independently authored synthetic examples, not production code or independent skill-effect evidence. 

- `python audio_mix_fixture.py`: generates and reopens two temporary PCM WAVs; sample count, sample peak, synthetic bed RMS comparison. No listening or LUFS/true peak measurement.
- `python learning_grader_fixture.py`: synthetic outcome-based grading and changed data, invalid answers. Not spreadsheet formula inspection or learner testing.
- `python benchmark_fixture.py`: synthetic group aggregation, median, nearest-rank p95, failure count; rejects mixed groups/invalid inputs. Not model inference or hardware performance.
- `swiftc -swift-version 6 -parse-as-library native_request_gate.swift -o /tmp/native_gate && /tmp/native_gate`: pure Swift actor and deterministic stale/cancelled response sequence. Not an iOS/macOS app or real asynchronous task cancellation test.
- Open [graphics_instancing_fixture.html](graphics_instancing_fixture.html) on a WebGL2-capable browser. Compares pixel output of 64 draw calls vs 1 instanced draw. Current Chromium returned NOT_RUN: WebGL2 unavailable. Even PASS would only show parity in this synthetic scene, not frame-time or device performance.
- [creative-comparison.svg](creative-comparison.svg): geometric shape/variation study from W1, visual assessment pending.

Run in an isolated environment; record actual version and output. No external media, model weights, user data or credentials.
- `python contract_fixtures.py`: four synthetic unit-test groups (fixed tick, state rehydration, SDK old consumer, release decisions). Not actual Android, engine, package, or product evidence.
- `python data_contract_fixtures.py`: SQLite revision/coverage/replay, join grain/NULL, independent restore. No actual PostgreSQL, Redis, MongoDB, Kafka, distributed fault injection or production benchmark.
- Language contracts: `tsc --strict --target ES2022 --module commonjs --outDir /tmp/skill-ts runtime_contracts.ts && node /tmp/skill-ts/runtime_contracts.js`; `python3 task_group_contract.py`; `javac ValueContracts.java && java ValueContracts`; `g++ -std=c++20 -Wall -Wextra -pedantic -fsanitize=undefined,address ownership_contract.cpp -o /tmp/skill-cpp && /tmp/skill-cpp`. Run from a temporary copy of fixtures. Narrow language checks only, no framework or production validation.
- `python architecture_contracts.py`: six synthetic tests for behavior parity, rounding regression detection, two in-memory adapters and order price snapshot, probe state distinction, change-plan review. No infrastructure deployment or actual platform behavior validated.
- `node remaining_dev_contracts.js`: eight original synthetic contract groups for top-k, weighted mean, coordinates, expected schedule coverage, group/time split, payment ledger, realtime resume, Unicode. Pure function tested in JavaScript execution environment; Node CLI, actual systems and skill effects not tested.
- `node biz_contracts.js`: seven synthetic arithmetic/event contracts. Pure JS function executed; Node CLI and real business effects NOT_RUN.
- [BIZ experience comparison](biz-experience-comparison.md): fictional shot plans, service blueprint and UX copy, not rendered media or real user research.
