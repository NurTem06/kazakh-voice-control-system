# 5. Technology comparison and architecture

Decisions are based on Kazakh support, local processing, feasibility for a 10-week course, maintainability and safety. No performance numbers are assumed for the target hardware before benchmarking.

| Decision | Alternatives and trade-offs | Selected approach / rationale |
| --- | --- | --- |
| D1. ASR model | Whisper multilingual [5], [15]: neural sequence-to-sequence, local inference, Kazakh token. XLS-R [6]: transfer learning, checkpoint/decoder integration. Vosk [11]: local Kazakh model and lightweight candidate. | Proposed: Whisper multilingual small checkpoint initially; benchmark a smaller model if needed. Vosk Kazakh is a practical baseline. XLS-R is a fallback candidate if a suitable checkpoint is verified. |
| D2. Intent recognition | Exact phrase dictionary: simplest but brittle. Normalized rules + patterns: variants and search slots. Fine-tuned multilingual classifier: flexible but needs labeled data and rejection logic [8]. | Implemented: normalized exact phrases and four regex search patterns; unsupported text returns UNKNOWN. Continue with explicit validation. Raw exact-phrase matching is a proposed baseline. |
| D3. Desktop interface | PySide6 [16]: Qt bindings and GUI event/signals. Tkinter [17]: built-in, simple widgets. WPF [18]: native .NET UI capabilities but Python ASR interop adds work. | Proposed: PySide6 + Python 3.11 for a shared language; existing browser UX mock is simulated, not a PySide6 implementation. |
| D4. Component communication | In-process modules: low integration overhead. Local REST API: isolation but extra server/network packaging. Subprocess IPC: isolation but lifecycle and error complexity. | In-process modular backend with a worker thread and typed command data; adapters isolate OS execution and ASR, simplifying unit tests. No external API for audio. |

## 5.1 Proposed architecture and safety

Microphone (user starts/stops) → preprocessing → local neural ASR → text normalization → intent and query extraction → allowlist and parameter validation → Windows action adapter → Kazakh feedback; discard temporary audio on all exit paths.

The current CLI passes recognized intent and validated data to the registered executor. The proposed desktop UI will use the same boundary and never execute arbitrary text. Web search constructs a fixed HTTPS search URL with encoded non-empty query; it sends text through the browser only. No database is planned. The separate audio-development demo explicitly saves a WAV under local_audio/ (ignored by Git); production must avoid retained raw audio, which remains an acceptance target.

