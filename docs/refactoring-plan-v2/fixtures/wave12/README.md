# Wave 12 executable development fixture
Run: python docs/refactoring-plan-v2/fixtures/wave12/check.py
Requires numpy, pandas, scikit-learn, OpenCV, pyproj, FFmpeg/ffprobe with FFV1 encoder and Git. Local synthetic data and temporary files only.
Observed: Python 3.13.5, pandas 2.2.3, scikit-learn 1.8.0, OpenCV 4.13.0, pyproj 3.7.2, FFmpeg 7.1.5, Git 2.47.3. 9 unittest methods passed in 1.030s. Executed git blob ad244686d41ee296b78aa405f5847176f926b0e7.
- Pandas merge fanout and cardinality validation.
- Fitted train-only scaler and majority classifier imbalance illustration (the latter is NOT holdout evaluation).
- OpenCV letterbox geometry, FFmpeg generated video and ffprobe/decode.
- 200 seeded lower_bound comparisons, CRS roundtrip, literal regex.
- Temporary Git repository: bisect finds known first bad commit, then reset.
- Percent vs percentage point and toy evidence-ID/abstention predicate.
Scope: NOT_RUN actual LLM/RAG, model generalization, camera/detection/IoU, real media/audio/RTSP/accelerators, production performance/durability, Git worktree/revert, chart rendering/reader evaluation, distance calculations, real device, PowerShell (not installed), license compliance/legal review, independent A/B/C/holdout. No external requests or operational target changes.
