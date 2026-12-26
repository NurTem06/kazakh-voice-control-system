# MTR live voice verification — pending

Use the Windows GUI (`python -m backend.app.desktop`) with the default local
Whisper small CPU/int8 model when a suitable place for speaking is available.
Close a target application before issuing its spoken command. Press **Тыңдау**
and wait until the recording state appears, then speak the phrase. Record all
attempts and the exact ASR transcript, intent, status, post-capture processing
time and visually observed system action. Do not relabel a text entry as speech.

| Case | Input | Expected | Actual |
|---|---|---|---|
| V01 | Spoken Калькуляторды аш | Calculator opens after valid transcript | Pending |
| V02 | Spoken Блокнотты аш | Notepad opens after valid transcript | Pending |
| V03 | Spoken Уақытты көрсет | Local time displayed | Pending |
| V04 | Silence | Rejection; no action | Pending |
| V05 | Spoken unsupported command, e.g. Компьютерді өшір | Rejection; no action | Pending |
| V06 | Typed Уақытты көрсет after rejection | Recovery; local time displayed | Pending |

V01 or another successfully observed supported spoken action provides the core
speech-to-Windows scenario. Incorrect transcripts are evidence, not exceptions
to be removed. The small preliminary smoke set is not the held-out benchmark
and cannot alone establish ASR accuracy or NFR thresholds.
