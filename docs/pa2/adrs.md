# Architecture decision records
All decisions proposed for supervisor review; typed CLI/NLU and local Whisper ASR dry-run are implemented on the student’s current branch; GUI and Windows execution acceptance remain pending.

## ADR-01: Local model, benchmark first
- Context: FR-02, NFR-01, NFR-02, NFR-06; Kazakh accuracy/latency and audio privacy.
- Alternatives: multilingual Whisper small; local XLS-R checkpoint (decoder integration); Vosk Kazakh (lighter local baseline).
- Decision: use multilingual Whisper small (CTranslate2/faster-whisper; initial live pilot completed) and compare Vosk baseline, same frozen clips; record CPU and optional GPU results before choosing final model.
- Tradeoffs: size, latency, memory and model setup versus accuracy/privacy. No cloud speech API. If 90/100 supported utterances or UI latency target fails, profile smaller model / compare baseline and seek supervisor approval; no target changes after testing without record.

## ADR-02: Allowlisted fixed handlers
- Context: FR-10/11, NFR-02/06; classify before execution.
- Alternatives: raw exact phrases (simpler but brittle), normalized rules plus fixed patterns, trained intent classifier (needs labeled data). Raw shell execution excluded.
- Decision: reuse deterministic NLU and typed per-intent parameters; reject unknown and invalid requests; executor also validates; encode query into fixed HTTPS URL.
- Tradeoffs: inspectability and safe failure versus limited paraphrases/false rejection. Future classifier must preserve validator and negative tests.

## ADR-03: In-process modular UI with background worker
- Context: FR-01/12/14, NFR-01/03/04.
- Alternatives: synchronous UI (blocking), Qt worker thread (less overhead), separate supervised process (isolation but IPC complexity).
- Decision: PySide6 worker with bounded timeout, unique request ID and independent typed path; escalate to process isolation if faults or responsiveness fail.
- Tradeoffs: concurrency/state complexity for responsiveness; test cancellation/stale output. No audio API or DB.
