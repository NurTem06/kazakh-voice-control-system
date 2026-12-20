# 7. Responsibilities and repository evidence

The project’s README and KVC-10_PROJECT_MANAGEMENT_RISKS.md document the first-checkpoint assignments below. These are assigned responsibilities, not proof of individual authorship. The ZIP does not include Git history or PRs; confirm subsequent allocation and actual contributions with GitHub/YouTrack.

| Member | Documented first-checkpoint assignment |
| --- | --- |
| Temirgali Nurislam Kairatuly | KVC-1, 5, 6, 7, 10: proposal, technology, requirements, architecture and project management; backend development. |
| Myrzatay Alan Abayuly | KVC-2, 3, 4: user research, literature review and existing-system comparison. |
| Abdigali Nurassyl Zhandosuly | KVC-8, 9, 11: UX prototype, evaluation plan and supervisor feedback documentation. |

## 7.1 Verified snapshot and implementation status

GitHub URL: https://github.com/NurTem06/kazakh-voice-control-system. YouTrack project KVC: https://kazakh-voice-control.youtrack.cloud/projects/KVC. Supplied main-branch ZIP advertises commit 64a5d3d159a2924fcfe939623654839fea632014. Current branch heads, tag and access cannot be checked from a ZIP.

| Observed in source | Evidence / status |
| --- | --- |
| Text-command CLI and NLU | backend/app/main.py; 42 fixed phrases across six intents and four web-search regex patterns. Parser and UNKNOWN rejection implemented. |
| Validation and Windows adapter | commands/validator.py and registry.py; seven registered handlers, fixed app paths, volume ±10 pp, URL-encoded search. Windows operations not exercised here. |
| Audio module | audio/recorder.py, preprocessing.py, wav_utils.py; separate capture/demo with 16 kHz request, fallback device rate and local debug WAV. No integrated ASR. |
| UX and neural ASR | HTML/CSS/JS interactive simulation in prototype/; no real PySide6 or neural ASR integration in the archive. |
| Unit and rule checks | 23/23 supplied tests passed in Linux/Python 3.12.16/NumPy 2.3.5, plus 46/46 fixed phrase/pattern checks. No live microphone, Windows execution, or end-to-end speech benchmark. |

Reproduce the limited component tests from the project root with python -m unittest discover -s tests -v. The snapshot checks establish text and audio-processing correctness for tested inputs only. The source README is updated in the accompanying PA1 package; current Windows runtime verification is still required.

# 7.2 Risks and repository submission checklist

| Risk | Mitigation / trigger |
| --- | --- |
| Kazakh recognition errors | Measure baseline early, include phrase variants, reject uncertain matches; compare Vosk if targets fail. |
| Latency on laptop | Preload model, benchmark CPU/GPU settings; try smaller model before expanding scope. |
| Unsafe action or privacy exposure | Allowlist, fixed typed parameters, no shell execution, inspect network/storage, negative tests. |
| Scope or team availability | Freeze MVP, reassign work transparently with supervisor approval, document actual commits. |
| User evidence verification | Four discussions summarized; verify consent and retain notes privately. |

## Repository submission checklist

- README updated with actual entry points, dependency file, test command and separate mock-prototype status; verify the commands on Windows.
- Versioned charter, proposal, user evidence, literature review, system/technology comparisons, scope and task board with actual owners.
- Git repository link and exact pa1 tag; ensure instructor/supervisor/committee have access. Do not move a submitted tag.
- AI Use Statement and key prompts (docs/pa1/ai-log.md). No secrets, personal data or fabricated commit records.

