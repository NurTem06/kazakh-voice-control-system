# MTR — working PySide6 desktop client

## Launch on Windows

Activate the existing Python 3.11 virtual environment, then install the
separate desktop dependency and run the full suite:

```powershell
python -m pip install -r backend/requirements-desktop.txt
python -m unittest discover -s tests -v
python -m backend.app.desktop
```

The application performs real allowed actions. It has no background listening.
Select an example to fill the text input, then press **Орындау** or Enter.
Only pressing **Тыңдау · 5 сек** activates microphone capture. The first voice
request loads the local Whisper small CPU/int8 model before recording.

## Architecture

```text
PySide6 MainWindow (GUI thread)
    └─ queued request signal
         └─ CommandWorker (one QThread)
              └─ shared CommandService
                   ├─ microphone → preprocessing → Whisper (voice only)
                   └─ NLU → validator → allowlisted Windows command registry
         ← stage signals and CommandResult
    ← transcript, intent, latency, status, result, session history
```

The worker reuses its ASR engine; it initializes COM on Windows only around pycaw volume
actions. One outstanding request is accepted at a time, so controls are
disabled during work. The window remains responsive and will not destroy a
running worker. Both voice and text go through the same validation gate.
The desktop history is in memory only; the voice service writes no audio files.

## Initial technical verification

The student reported the previous MTR terminal stage works on Windows.
This patch adds seven GUI tests using the actual Qt widgets/event loop in
offscreen mode and mocked microphone/ASR/OS operations. Examples only populate
the input field; the user explicitly submits the command. Tests cover typed
dispatch, Enter, example buttons, rejection, voice routing, blocking duplicate
requests, close safety, error recovery and session history.

The full 59-test suite (31 PA2 + 21 MTR command/handler + 7 MTR GUI tests)
passed in the patch preparation environment (Linux/Python 3.12.16,
PySide6-Essentials 6.8.3, faster-whisper 1.2.1). The actual time command and
unknown-command rejection were also exercised on the desktop client without a
microphone. Mock tests do not establish Windows functionality or speech accuracy.

The recorder now lazily imports sounddevice only when recording starts so typed
input and mocked tests do not require PortAudio. The Linux test environment
does not have physical microphone/PortAudio access; Windows live verification
is still required.

## Manual Windows evidence still needed

- Start desktop application and execute a typed Calculator command; observe
  actual Calculator launch. Verify an unknown command is rejected.
- Verify recovery with a successful typed time command after rejection.
- When a quiet environment is available for speech testing, press Listen, speak
  a supported command, observe the exact transcript and actual Windows action.
  Record all attempts (including rejection/error), model settings and latency.
- Test volume bounds on Windows and record the remaining action results.
- Update task board and risks with real verification states.

## Remaining limitations

Five-second bounded capture is not a manual Stop control. Language is fixed
to Kazakh; model settings are not configurable in the GUI. There is no dedicated
timeout/restart worker, held-out speech benchmark, second Windows machine test,
or persistent history. These are not MTR-tested features. Desktop prototype is
not a final release. Do not infer completed project percentage from the number
of tests alone.

### Windows first-run follow-up

The student supplied the initial Windows desktop suite: 58/59 passed.
The busy-state test timed out waiting for the injected executor to start;
other GUI tests passed, and the GUI launched. That result is not a full pass.
The follow-up patch isolates worker COM initialization to actual volume dispatch,
uses the native Windows font directory when available in offscreen tests, and
makes the busy-state test use the same submission slot with explicit event-loop
pumping and GIL release. The test still checks disabled controls, close safety,
one execution and recovery. Re-run on the student's Windows machine.

One new mocked regression test checks that ordinary commands never initialize COM,
volume commands initialize it on entry, and cleanup still occurs on failure.
The revised 60-test suite passed in the Linux preparation environment.

### Student Windows evidence (26 December)
The student confirmed the revised full suite passed: 60 tests in 3.148 s (OK).
The retained log is docs/mtr/unit-test-results-windows.txt. Screenshots show
all seven typed action outputs on one Windows 11 workstation, including
Calculator, Notepad, browser, time, volume increase/decrease and Astana search.
Reported typed UI processing values are in manual-text-results.csv.
A five-second recording completed, but no successful spoken intent/action
outcome has yet been supplied. The held-out evaluation remains pending.
