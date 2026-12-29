# N2/N3 — native, inference, rendering, audio and instructional design; related existing experts

2026-12-29 KST · parent 698ce684c03452c18b61bc0449b0e50146413076 · branch refactor/skill-v2-w1-design-product. Initial implementation, VERIFICATION_PENDING. Parallelizable related work advanced before the formal W2 infrastructure acceptance gate; this does not waive W2 or any acceptance dependency. No router or install changes, no new active SKILL.md, no harness change.

## Scope and audit
Existing 9 SKILL.md files fetched and inspected for identity, headings, reference routes, broad claims. Existing reference/script paths inventoried, not fully audited. Frontmatter, prior scripts, existing references retained. Explicit advanced reference loading routes and selected overgeneralizations changed.
- dev-llm-engineering: end-to-end quality, user intention, retrieval vs generation, slices, latency and local runtime boundary.
- dev-hardware: workload/actual capacity, bandwidth, power/thermals, total cost and device evidence.
- dev-media-ffmpeg: media contract, timestamps/VFR, color, audio/format, hardware acceleration conditional.
- dev-mobile-flutter: UI/raster/frame pipeline and actual device lifecycle, not rebuild counts alone.
- dev-mobile-react-native: native boundary, Expo choice, JS/UI/GPU cost and lifecycle.
- dev-react: external runtime ownership and Effects, render vs frame loop/resource lifetime.
- dev-performance: comparison contract, failures, percentiles, quality parity.
- dev-testing: contracts, test-layer limits, independent expected outcomes and grading.
- life-learning: prior knowledge, difficulty, feedback, practice and transfer; difficulty alone is not a success criterion.

New staged draft candidates under staging/{biz-sound-designer,biz-instructional-designer,dev-apple-native,dev-on-device-ai,dev-realtime-graphics}/, each with draft entry and knowledge reference. Not active until acceptance. Other planned domains remain unimplemented in this batch.

## Initial research receipt
Official pages / search excerpts inspected 2026-12-29; not full-text reading or independent replication. No PDF read. Source copyright/versions require further audit before full acceptance. Links, original analysis and synthetic examples only; no external assets reproduced.
- Apple [Managing model data](https://developer.apple.com/documentation/SwiftUI/Managing-model-data-in-your-app), [Building your app’s content with SwiftUI](https://developer.apple.com/documentation/technologyoverviews/building-your-apps-content-with-swiftui): view/model dependencies, Observation platform minima and scenes.
- [Swift 6 migration](https://www.swift.org/migration/documentation/migrationguide/), [Data Race Safety](https://www.swift.org/migration/documentation/swift-6-concurrency-migration-guide/dataracesafety/): language modes, isolation and concurrency.
- Apple [Core ML performance report](https://developer.apple.com/documentation/coreml/analyzing-a-core-ml-model-s-performance-in-xcode), [Core AI Instruments](https://developer.apple.com/documentation/CoreAI/analyzing-model-runtime-performance-with-instruments): compute placement, load/specialization/inference, real device/competition.
- Three.js [Optimize Lots of Objects](https://threejs.org/manual/pages/optimize-lots-of-objects.html), [Cleanup](https://threejs.org/manual/pages/cleanup.html), [How to dispose of Objects](https://threejs.org/manual/pages/how-to-dispose-of-objects.html): batching and explicit GPU resource ownership.
- [EBU R128](https://tech.ebu.ch/publications/r128), [Godot audio buses](https://docs.godotengine.org/en/stable/tutorials/audio/audio_buses.html), [compressor](https://docs.godotengine.org/en/stable/classes/class_audioeffectcompressor.html), [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html): broadcasting loudness, bus separation, ducking, measurement distinct from subjective sound quality.
- [CMU learning objectives](https://www.cmu.edu/teaching/designteach/design/learningobjectives.html), [Learning Principles](https://www.cmu.edu/teaching/principles/learning.html), [Assessing Prior Knowledge](https://www.cmu.edu/teaching/designteach/teach/priorknowledge.html), [CAST UDL](https://udlguidelines.cast.org/): observable goals, component skill, practice, feedback and accessibility.
- [Flutter Performance view](https://docs.flutter.dev/tools/devtools/performance), [React Synchronizing with Effects](https://react.dev/learn/synchronizing-with-effects), [Lifecycle of Reactive Effects](https://react.dev/learn/lifecycle-of-reactive-effects): frame stages, synchronization and cleanup. RN/llama.cpp current implementation docs not fully examined; references marked for verification.
Further domain literature, actual products/media, comparison cards, source/claim/question ledgers still needed. The above is not an exhaustive audit.

## Actual fixture execution
Local Linux container, Python standard library, Swift 6.2.1 x86_64-unknown-linux-gnu. Original source hashes compared exactly against Git blobs. No network services, credentials, personal data, actual model weights.
```
PASS audio: 96000 samples per mix; event bed RMS ratio=0.250; sample peaks=0.414/0.300
NOT_RUN: listening, true peak, LUFS, subjective clarity
PASS learning: 3 datasets, correct/incorrect results, stale answer, 4 invalid inputs
NOT_RUN: formula inspection, real spreadsheet execution, learner transfer
PASS benchmark: {'n': 6, 'success': 5, 'errors': 1, 'p50_ms': 30, 'p95_ms': 100}
NOT_RUN: real inference, model quality, device memory, energy, thermal
PASS Swift: latest response retained; stale and cancelled responses rejected
NOT_RUN: SwiftUI lifecycle, actual task scheduling, Apple device, Instruments
```
Commands: python audio_mix_fixture.py; python learning_grader_fixture.py; python benchmark_fixture.py; swiftc -swift-version 6 -parse-as-library native_request_gate.swift -o native_gate && ./native_gate. The Swift fixture is a deterministic generation-token contract, not an actual concurrent task cancellation test. Synthetic times are not measured inference latency. Audio temporary WAVs generated/reopened and removed by fixture; no perceptual evaluation.

Graphics: first Playwright launch failed because its bundled Chromium was missing; system /usr/bin/chromium 144.0.7559.96 launched with WebGL/ANGLE SwiftShader flags. Result `{'status': 'NOT_RUN', 'reason': 'WebGL2 unavailable'}`. Pixel comparison and rendering NOT_RUN; no GPU measurement. Code preserved for capable browser. 
Blob hashes:
- audio_mix_fixture.py 785cf6c8e8ac56e968cdce0b5de726543b1d2050
- learning_grader_fixture.py fd90861c4706bc3d371ae9e28c28de347a887aac
- benchmark_fixture.py 5883db8ec73dd5e4c1fe25e771b3c8bb4ce843c6
- native_request_gate.swift a90cfadc63511d2efca0db23053c1dc71d9d1fd8
- graphics_instancing_fixture.html f7afdb56212c54786f9fad9b70bf1dd371ac84c8

## Acceptance blockers and next actions
Full existing reference/script cross-audit; original source/rights ledger and diverse real reference artifacts; actual UI/device/app/model/graphics profiling; actual media listening and learners/spreadsheet; independent A/B/C, holdout, cost and installation verification. W2 infrastructure and W1 acceptance not bypassed. No independent supervisor agent used; direct batch. 
Cumulative 25 existing initial implementations of 254, 8 new staged drafts of 12, 233 not started (229 existing + 4 new), accepted 0. Next large batch: Android Native, Game Engineering, SDK Design and Product Release Audit staging with related DEV experts; W2 routing/quality/manifest and independent evaluation infrastructure needed before promotion.
