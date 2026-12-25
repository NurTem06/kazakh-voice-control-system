# Qazaq Voice вЂ” PA2 repository evidence
This updated package contains only additive docs and tests, not replacement application code. Use with your active feature/neural-asr working tree (existing preprocessing, WhisperEngine, ASR demo, integrated voice_demo and updated requirements). The old PA2 standalone adapter package is superseded; do not add its duplicated backend files.

## Contents
- srs.md, backlog.csv: requirements and acceptance test IDs, prioritized tasks.
- diagrams/: editable DOT source and PNG exports; Graphviz: dot -Tpng file.dot -o file.png.
- adrs.md, verification.md, manifest-template.csv, plan.csv, risks.csv, supervisor-feedback.md, contributions-template.csv, ai-log.md.
- pilot-results.md and pilot-timings.csv: actual preliminary live ASR and integrated dry-run evidence, provided by student from Windows.
- unit-test-results.txt: original 23-test Windows run; all 31 tests subsequently passed. See unit-test-results-31.txt. The UI images are earlier HTML prototype simulations, not an operational desktop UI.
- tests/test_pa2_voice_poc.py: eight automated tests targeting the EXISTING WhisperEngine/resampling and voice_demo.py; no microphone, model download or OS execution during tests.

## Verify in project root (Windows PowerShell)
```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m backend.app.voice_demo
```
The voice demo never calls a Windows action and is not an end-to-end OS acceptance test. Output of the new test run must be retained and reported honestly. Update risk and benchmark evidence after future controlled experiments. The research held-out manifest, additional comparison model, model snapshot hashes, OS build and device measurements are still pending; consult verification.md before collecting data. Do not publish voice recordings or identifiers. Confirm role allocations and domestic requirements with the supervisor.

## Repository and task board
Verify local working tree before staging. Only stage genuine code and documentation; do not commit models, .venv, recordings, keys or raw private logs. Link or enter proposed backlog rows on the existing YouTrack board, replace proposed owners/status with verified assignments and actual progress. Do not mark a task Done solely because a file exists. Record real contributions and reviews.

Before creating the immutable tag pa2, ensure all requested artifacts are committed and instructor/supervisor/committee have access. Check local and remote tag first; if pa2 exists, do not overwrite or move it. The Git tag is not created by this package.

