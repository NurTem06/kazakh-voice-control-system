# 6. MVP scope and success criteria

## 6.1 Proposed scope baseline

| Intent | Example Kazakh utterance | Observable action |
| --- | --- | --- |
| open_browser | Браузерді аш | Open default browser. |
| open_calculator | Калькуляторды аш | Launch Calculator. |
| open_notepad | Блокнотты аш | Launch Notepad. |
| volume_up | Дыбысты көтер | Increase by 10 percentage points; cap at 100%. |
| volume_down | Дыбысты азайт | Decrease by 10 percentage points; floor at 0%. |
| show_time | Уақытты көрсет | Show Windows local hour/minute. |
| web_search | Google-дан Астана ізде | Open HTTPS search URL with encoded query. |

In scope: local Kazakh transcription, user-initiated listening, normalization and intent mapping, typed-command fallback, safe Windows execution, text feedback and errors, controlled testing. The previous requirements assignment marks time and web search as Should; all seven remain the target. Any deferral requires documented supervisor approval. Out of scope: arbitrary shell commands, always-on microphone, general chat, custom user macros, broad multilingual support, other platforms, cloud audio, and training a large model from scratch.

## 6.2 Acceptance and measurement

| Criterion | Planned verification and threshold |
| --- | --- |
| Functional action coverage | All seven smoke tests pass on two Windows 11 x64 installations (14/14); text mapping 21/21 approved variants; verify ±10 volume bounds and encoded query. |
| Intent accuracy (NFR-06) | At least 90/100 supported held-out Kazakh utterances classified correctly, 10 speakers × 10 utterances, all seven intents represented. Record per-intent confusion. |
| End-to-end feedback (NFR-01) | At least 95/100 supported trials give final success/error status within 3 seconds from audio capture end; exclude external page loading. |
| Execution safety & privacy (NFR-02) | 50/50 malformed/unsupported cases blocked; no unauthorized executor calls; 0 raw audio bytes sent externally and 0 retained raw files in normal processing. |
| Usability (NFR-04) | 8/10 first-time Kazakh-speaking users complete Calculator, volume and browser tasks within 5 min after at most 2 min instruction. |

# 6. MVP validation and project feasibility (continued)

| Criterion | Planned verification and threshold |
| --- | --- |
| Recovery (NFR-03) | At least 99/100 recoverable ASR or OS failures allow next valid command without restart. |
| Registry extensibility (NFR-07) | 30 test-only registry entries total; 95/100 lookups ≤50 ms with capture, ASR and dispatch interfaces unchanged; no extra intents enabled in release. |

## 6.3 Evaluation design

Reference setup: Windows 11 x64, Ryzen 5 7535HS, RTX 4050, 16 GB RAM, working microphone, default browser, preloaded local model. Fix model/version, hardware, settings and audio preprocessing. Use consented recordings with expected transcript/intent and expected query/action; speakers and recordings for evaluation must not be used to tune regex or models. Use quiet conditions for the main benchmark and report a separate exploratory noisy subset if feasible. Compare Whisper and Vosk on identical recordings, then record end-to-end status and observed OS outcome.

Metrics: WER = (substitutions + deletions + insertions) / reference words; intent accuracy = correct predicted labels / 100; action success = correct observed actions / supported trials; rejection rate = blocked unsupported cases / 50; latency = capture end to final feedback. Report counts, per-intent errors, p50/p95 latency, hardware and model settings. WER is diagnostic, not the only product success metric. Report missing or failed cases honestly; do not claim performance until tested.

## 6.4 Ten-week plan (150-hour effort budget)

| Weeks | Work package | Hours | Exit evidence |
| --- | --- | --- | --- |
| 1–2 | Charter, real evidence, related work, PA1 and backlog | 30 | Reviewed report, tag pa1 |
| 3–4 | Audio + ASR prototypes, benchmark baseline | 30 | Recorded development metrics |
| 5–6 | Intent, validation, Windows adapters | 35 | Unit/integration tests |
| 7–8 | UI and end-to-end integration, failure handling | 30 | Demo build and smoke tests |
| 9–10 | Held-out evaluation, fix defects, docs and defense | 25 | Results, reproducible demo |

Total planned effort: 150 hours. The plan reuses the existing backend foundation and pretrained ASR rather than training from scratch. Stabilize the seven actions before optional work. If early latency or accuracy fails, reduce model size or test the alternative ASR before adding features.

