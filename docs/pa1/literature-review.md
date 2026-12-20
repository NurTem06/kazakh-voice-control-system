# 3. Literature review: speech recognition

The review focuses on peer-reviewed ASR and natural-language understanding studies relevant to low-resource Kazakh, plus primary technical documentation for system comparison. Sources were selected for direct relevance to data availability, model alternatives, evaluation and command interpretation. The 2021 KSC study is retained as a foundational Kazakh resource; the other scientific studies date from 2022–2026.

| Source | Approach and contribution | Limitation / implication for Qazaq Voice |
| --- | --- | --- |
| [2] Khassanov et al. (2021), EACL | Open KSC: about 332 hours of transcribed speech and an initial ASR baseline. Reported test WER 8.7%. | Corpus benchmark is not short command accuracy. Use it for Kazakh context, not as a guarantee of desktop performance. |
| [3] Mussakhojayeva et al. (2022), Interspeech | KSC2 extends KSC to over 1,000 hours, including Kazakh–Russian mixed speech. | Broader speech domains help explain language variation; code-switching evaluation is separate from the MVP’s supported Kazakh commands. |
| [5] Radford et al. (2023), ICML | Whisper uses large-scale multilingual weak supervision and releases inference models. | Generalization varies by language and model size. Start with a local multilingual checkpoint and measure latency and command accuracy. |
| [6] Babu et al. (2022), Interspeech | XLS-R learns cross-lingual speech representations on multilingual raw audio. | An encoder requires an ASR-compatible fine-tuned checkpoint/decoder; integration and training costs may exceed the course. Keep as comparison candidate. |
| [7] Conneau et al. (2022/2023), SLT | FLEURS provides a 102-language multilingual evaluation benchmark with ASR baselines. | Read speech differs from spontaneous commands. Adopt held-out evaluation principles and dedicated command recordings. |

## 3.1 Synthesis

A pretrained multilingual model reduces the need to train a network from scratch, making the 150-hour course realistic. The strongest inference from the corpus papers is that language-specific data are available; it is not that any given checkpoint will satisfy the MVP’s accuracy or speed. The project will test in-domain short utterances independently.

# 3. Literature review: command understanding and recent work

| Source | Approach and contribution | Limitation / implication for Qazaq Voice |
| --- | --- | --- |
| [8] FitzGerald et al. (2023), ACL | MASSIVE provides multilingual virtual-assistant utterances labeled for intents and slots, with intent and slot metrics. | Its broad ontology is not the project’s seven commands. Use intent labels, query extraction and exact action checks rather than an open-ended assistant. |
| [9] Pratap et al. (2024), JMLR | MMS scales pretrained speech representations and ASR to more than 1,000 languages. | Broad coverage does not establish local-resource suitability or command reliability. It is a conceptual alternative to Whisper; check model licensing and runtime before adoption. |
| [4] Li et al. (2024), Interspeech | Kazakh Whisper adaptation combines unpaired data, decoding adjustments and pseudo-labels; authors report >10 percentage-point absolute WER reduction in multiple experiments. | Extra models, data filtering and training add effort. Prioritize pretrained inference first; only adapt if feasibility tests show a need. |
| [10] Kynabay et al. (2026), IJ-AI | Fine-tuned Whisper evaluated on KSC against several baselines; the article reports WER 12.5% and CER 3.15%. | Different splits, models and speech domains prevent direct comparison with [2] or MVP accuracy. Strengthens the case for Kazakh-specific validation, not a promised result. |

## 3.2 Research gap and project question

Existing research primarily measures transcription metrics or general intent classification; those outcomes do not guarantee correct and safe Windows actions. Qazaq Voice integrates local neural ASR with constrained intent recognition, explicit validation, a Windows executor and feedback. Its contribution is an engineering integration and evaluation of a bounded Kazakh workflow, not a new speech-model architecture.

Evaluation question: On the reference Windows 11 laptop, can a local Whisper-based, allowlist-constrained pipeline recognize and execute seven supported Kazakh commands with at least 90% intent accuracy, 95% timely feedback within 3 seconds and zero executor calls for 50 negative cases? Compare against Vosk Kazakh ASR feeding the same intent layer [11], using the same held-out recordings. Exact-phrase matching is an additional text-only baseline. Report failures and resource trade-offs rather than assuming Whisper wins.

