# MTR — live command integration

## Baseline
PA2 commit `afe4658`; 31 tests passed on Windows according to the student's rerun.
The earlier `backend.app.voice_demo` remains an intentionally non-executing dry run.

## Live CLI (Windows, Python 3.11)
Activate the project virtual environment, then:

```powershell
python -m unittest discover -s tests -v
python -m backend.app.live_demo
```

The CLI dispatches real actions. Press Enter to start a bounded five-second
recording; wait for the microphone prompt before speaking. Type a Kazakh command
instead to bypass microphone and ASR. Type `exit` to finish.
The local multilingual Whisper small model is loaded on first voice request and
reused. Model loading and capture are excluded from the reported post-capture
latency. No recording is saved by the live service.

Example supported commands: Калькуляторды аш; Блокнотты аш; Браузерді аш;
Дыбысты көтер; Дыбысты азайт; Уақытты көрсет; Google-дан Астана ізде.
Unsupported commands, silence, ambiguous and negated requests should be rejected,
not mapped to a guessed action. Recognizer accuracy still needs measurement.

## Manual smoke verification (pending on Windows)

| Scenario | Expected |
|---|---|
| Typed Калькуляторды аш | Calculator launch requested; visually verify Calculator opens |
| Spoken Калькуляторды аш | Actual transcript shown; if approved, verify Calculator opens; record all attempts |
| Typed Компьютерді өшір | Rejected; no action |
| Silence | Rejected; no action |
| Typed Уақытты көрсет after rejection | Current local time displayed |

Use an optional `--model medium` run only as an exploratory comparison if the
small model frequently misrecognizes utterances. It may download model weights
and require more memory/time. Record model settings separately; do not count
retries or exact-rule tuning as a held-out accuracy benchmark.

## Automated evidence

Added 21 tests: 14 pipeline integration tests with mocked ASR/recording/dispatch
and 7 Windows-handler/validation tests with mocked OS operations.
In the patch preparation environment (Linux, Python 3.12.16), those 21 and the
23 pre-ASR component tests passed (44 tests total across three runs).
The eight existing PA2 ASR/dry-run tests were not rerun there because the local
environment lacks the ASR/microphone dependencies. Run all 52 tests in the
existing Windows environment before claiming the MTR suite passed.

Actual microphone, recognition accuracy, actual Windows actions, and desktop UI
are not verified by these mocked tests. This is the first MTR implementation
step; GUI, board/risk updates, earned progress evidence and report follow.
