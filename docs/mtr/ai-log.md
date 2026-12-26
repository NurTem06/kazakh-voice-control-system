# MTR AI-use log — implementation step 1

- Tool: ChatGPT (OpenAI), 26 December 2026.
- Student prompt: “так теперь нужно сделать это” (attached MTR requirements);
  supplied the PA2 source archive and reported the rerun of all 31 tests passed.
- Purpose: interpret MTR requirements, inspect the PA2 source snapshot, design
  a shared command service, connect existing NLU/validation to actual Windows
  command handlers, prepare a live terminal client, author tests and draft
  smoke-test instructions.
- AI-generated changes: backend/app/command_service.py, backend/app/live_demo.py,
  lazy Windows-volume import in backend/app/commands/executor.py,
  tests/test_mtr_command_service.py, tests/test_mtr_windows_handlers.py,
  docs/mtr/README.md and this AI log.
- AI execution: 21 new and 23 existing pre-ASR component tests passed in a
  Linux verification environment; Windows replay and live device validation
  remain the student's task. AI did not perform a microphone recording,
  inspect the actual desktop outcome, push a commit or claim teammate work.
- Student should review the patch, run it on Windows, record actual results,
  and explain the call flow, validation boundary and limitations independently.

## Implementation step 2 — desktop

- User update: reported the previous terminal stage works; requested deferring
  microphone testing because the environment required silence.
- AI tool: ChatGPT (OpenAI), 26 December 2026.
- Purpose: create a real PySide6 desktop interface connected to the shared
  command service, use a Qt worker thread to keep the UI responsive, initialize
  Windows COM in that thread, and add seven offscreen GUI tests.
- Files: backend/app/desktop.py, backend/app/ui/, backend/requirements-desktop.txt,
  tests/test_mtr_desktop.py, docs/mtr/desktop.md, this log; lazy import adjustment
  in backend/app/audio/recorder.py and README launch instructions.
- Verification: AI ran 59/59 tests in Linux with mocked hardware/Windows actions;
  rendered the real window at default and minimum sizes and exercised local time
  and unknown-command handling. No real microphone access, student Windows GUI
  execution, or final release/tag is claimed. Student must locally verify and
  explain the design before submission.

## Windows test follow-up

- Student pasted the real 59-test Windows run: 58 passed, one busy-state test
  failed due to a timeout; Qt also emitted an offscreen font warning. Student
  launched the desktop and recorded audio, but supplied no recognized result.
- ChatGPT adjusted backend/app/ui/desktop.py to initialize worker COM only
  for actual volume execution, improved deterministic busy-state testing
  and font configuration in tests/test_mtr_desktop.py, and recorded the failure
  and follow-up in docs/mtr/desktop.md. No claim of successful live speech
  recognition or actual volume operation was made.

- Added a mocked Windows COM dispatch regression test; AI reran the complete
  60-test suite in Linux and obtained 60 passes. Windows rerun pending.

## Evidence and management preparation
- Student supplied actual Windows GUI screenshots for all seven supported
  typed commands and YouTrack screenshots dated 26 December 2026.
- ChatGPT extracted the displayed results/processing latencies, updated the
  risk register and snapshot-based card metrics, and prepared a voice-check
  protocol. Speech test results, actual hours/cost, and new card creation are
  not inferred. The screenshots confirm typed action results on one Windows
  setup, not ASR recognition accuracy or two-device acceptance.

## Student evidence and report draft (26 December)
- The student supplied terminal output confirming 60/60 tests passed on Windows
  in 3.148 s and commit d314a9b (23 files), pushed feature/mtr-prototype to
  GitHub. Supplied new YouTrack screenshots showing 25 cards, 19 Done,
  4 Development and 2 Queue. Reported 5–6 h estimated post-PA2 effort
  and 0 KZT incremental spending.
- ChatGPT updated the management snapshots and risk register, calculated
  estimated effort/cash variance separately, and assembled the progress report
  with actual screenshots, measured typed-mode timing and the pending voice
  verification/release gates. No confirmed teammate authorship or completed
  MTR release is inferred.
