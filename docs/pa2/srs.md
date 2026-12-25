# PA2 proposed SRS baseline
Windows 11 x64, seven bounded Kazakh intents, local ASR, user-controlled mic, typed fallback. IDs follow the PA1 report where possible; FR-10 explicitly covers mapping, FR-14 adds fallback. Older October KVC-06 is historical; this baseline supersedes it after approval. Priorities: Must / Should. All targets proposed, not product test outcomes.

## Functional
|ID|Priority|Requirement|Acceptance test|
|---|---|---|---|
|FR-01|Must|Start/stop microphone only on explicit user action; show capture state.|TC-01: Listen/Stop toggles state; denied mic shows error.|
|FR-02|Must|Return local neural ASR transcript in Kazakh or a recoverable error.|TC-02: labeled WAV returns transcript; compare via NFR-06.|
|FR-03|Must|Launch default browser (open_browser).|TC-03: browser opens on both Win11 devices.|
|FR-04|Must|Launch Calculator (open_calculator).|TC-04: Calculator opens on both devices.|
|FR-05|Must|Launch Notepad (open_notepad).|TC-05: Notepad opens on both devices.|
|FR-06|Must|Raise volume by 10 percentage points; maximum 100%.|TC-06: 50→60%; 95→100%.|
|FR-07|Must|Lower volume by 10 percentage points; minimum 0%.|TC-07: 50→40%; 5→0%.|
|FR-08|Should|Display Windows local time (show_time).|TC-08: displayed hour/minute match OS clock.|
|FR-09|Should|Open web search for nonblank query, 1–200 characters.|TC-09: fixed HTTPS URL; decoded query equals input.|
|FR-10|Must|Map normalized supported Kazakh variants to fixed intent and query.|TC-10: 21/21 variants match expected ID and search slot.|
|FR-11|Must|Reject unknown/invalid requests before any OS action.|TC-11: 50/50 negatives blocked; executor-spy calls = 0.|
|FR-12|Must|Show transcript and distinct Kazakh success, rejection and failure status.|TC-12: each state shown; next command available.|
|FR-13|Must|Release temporary raw audio on success, rejection and fault.|TC-13: no raw audio persisted or sent over network.|
|FR-14|Must|Accept typed input using the same validation path.|TC-14: valid text approves, invalid text rejects; no mic.|
## Non-functional
|ID|Priority|Quality|Acceptance test|
|---|---|---|---|
|NFR-01|Must|Response latency|TC-15: ≥95/100 supported trials final status ≤3 s after capture; exclude webpage load; report p50/p95.|
|NFR-02|Must|Security and privacy|TC-11/13: 0 unauthorized calls; 0 raw audio bytes sent or persistent files retained in 50 attempts.|
|NFR-03|Must|Recoverability|TC-16: ≥99/100 recoverable faults allow next command without restart.|
|NFR-04|Should|Usability|TC-17: ≥8/10 new users finish Calculator, volume and browser tasks in ≤5 min after ≤2 min instruction.|
|NFR-05|Must|Compatibility|TC-18: 7/7 intents per each of two Windows 11 x64 machines (14/14).|
|NFR-06|Must|Speech/intent quality|TC-19: ≥90/100 supported held-out utterances correct (intent + query slot); report WER/CER; 50 negatives separately.|
|NFR-07|Should|Extensibility|TC-20: 30 test registry entries; ≥95/100 lookups ≤50 ms; same interfaces.|

Out of scope: arbitrary shell, deletion, shutdown, always-on mic, general chat, other OS, cloud audio, new model training. Requirements link to tests in verification.md and backlog.csv; no integrated product outcomes are claimed.
