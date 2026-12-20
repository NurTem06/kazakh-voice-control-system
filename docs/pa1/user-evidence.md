# 2. Relevance and stakeholder evidence

Verified external evidence: Microsoft documents broad Windows voice control but omits Kazakh from its listed Voice Access languages [1]. KSC and KSC2 demonstrate that Kazakh ASR research has usable public corpora [2], [3]; a 2024 study identifies substantial room for Whisper improvement on Kazakh [4]. Such evidence establishes a technical opportunity, not direct evidence of how often the target users need Qazaq Voice.

## 2.1 Questionnaire evidence (20–23 October 2026)

The repository’s KVC-02_RELEVANCE_EVIDENCE.md documents six anonymous, consenting Microsoft Forms submissions from 20–23 October. Five reported some Kazakh proficiency; one non-Kazakh speaker supplied general usability feedback. Four use Windows daily and five reported previous voice-assistant experience. The cited raw export Users_answers.xlsx is not included in the supplied ZIP, so the following findings are taken from the team’s anonymized research summary rather than independently checked against individual responses.

| Participant / date | Documented finding (paraphrase) | Requirement / implication |
| --- | --- | --- |
| P01 · 20 Oct | Fluent; daily Windows; application/browser launch, regional pronunciation, manual correction. | FR-03–05; normalization, feedback and varied-speech testing. |
| P02 · 20 Oct | Fluent; rare Windows; volume, email dictation, interface simplicity. | FR-06–07; email dictation deferred; NFR-04. |
| P03 · 20 Oct | Basic Kazakh; apps and volume; concern about less-proficient speech; voice-focused interaction. | FR-03–07; varied-proficiency testing. |
| P04 · 21 Oct | Fluent; daily Windows; volume, microphone problems, visual controls. | FR-06–07, FR-11; visible microphone/error state. |
| P05 · 22 Oct | Conversational; daily Windows; code-switching and visual options; no priority command. | Exploratory mixed-language tests; non-voice fallback. |
| P06 · 23 Oct | Non-Kazakh speaker; daily Windows; basic operations and manual backup. | Supplementary UX input only; not Kazakh-demand evidence. |

## 2.2 Findings, requirements and limitations

Three October submissions explicitly requested volume adjustment; two requested opening applications or a browser; five preferred manual or visual alternatives. These findings support app launch, volume and typed fallback. The small anonymous sample is not representative, and cannot establish six distinct people or measured recognition accuracy.

The October questionnaire is distinct from the four additional user records in Section 2.3. Do not combine their counts: overlap is unknown. The October raw export remains unavailable; retain it privately for instructor review if appropriate.


## 2.3 Four user discussions

The team confirms four genuine discussions with student users. Date: Exact dates not recorded. Method: In-person discussions with opportunities for clarification. Each answered ten questions.

| ID | Profile | Paraphrased findings |
| --- | --- | --- |
| U1 | IT-oriented; 7–9 h/day | Volume, app launch and web search; 90–95% accuracy and 1–2 s preferred; hotkey, local audio, discreet feedback. |
| U2 | General student; 4–6 h/day | Volume, time, search; 1–3 s acceptable; wake word with mute control; visible microphone state and quiet retry. |
| U3 | Cautious student; 5–8 h/day | Volume, website/folder control; noise and privacy concerns; hotkey; suggestions on failure; adoption if it saves time. |
| U4 | Frequent voice-tool user; 6–10 h/day | Volume, app launch, time; about 1 s preferred; hotkey or wake word; clear mic state, disable control and Kazakh feedback. |

## 2.4 Findings and requirement traceability

| Observed theme (n = 4) | MVP consequence |
| --- | --- |
| Kazakh support (4/4); volume (4/4) | Keep Kazakh-first recognition (FR-02) and volume up/down (FR-06–07); test natural speech and pronunciation (NFR-06). |
| App launch (2/4); time (2/4); search (2/4 explicit) | Retain app launch (FR-03–05) and Should-scope time/search (FR-08–09). Specific Calculator/Notepad choices remain engineering decisions. |
| Mic control/privacy (4/4); hotkey/manual (2/4), wake word preferred (1/4), both (1/4) | User-started listening (FR-01), visible state, local processing (FR-13, NFR-02/04). Defer wake-word/always-listening mode. |
| Visible or brief error feedback (4/4); 3/4 give numerical latency expectations | Keep Kazakh status/retry (FR-11–12) and fallback; retain proposed 95/100 within 3 s, measure rather than promise (NFR-01/03/04). |

All four expressed willingness to try/use the product; U1–U3 attached conditions and U4 was enthusiastic. Media controls, brightness, timers, dictation and wider OS actions are future candidates. The seven-intent MVP is unchanged. The sample is directional and not representative.

The four documented discussions meet the required count of 3–5; confirm consent for any evidence shared externally. Source: anonymous English-language answers supplied by the team. Keep original response notes privately; only anonymized findings are included here. No independent interview observation or consent record was supplied.

See [question-level anonymized summary](user-response-summary.md).
