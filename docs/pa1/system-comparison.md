# 4. Existing system comparison

Three directly relevant voice-control products represent native Windows accessibility, native macOS accessibility and third-party PC automation. This comparison uses published documentation rather than hands-on tests. “Not established” means the consulted documentation does not verify the feature; it is not proof of absence.

| Criterion | Windows Voice Access [1] | Apple Voice Control [12], [13] | VoiceAttack [14] | Qazaq Voice (planned) |
| --- | --- | --- | --- | --- |
| Target platform | Windows 11 | macOS | Windows PC | Windows 11 x64 |
| Kazakh commands | Not in published language list | Not established | Not established; engine-dependent | Seven Kazakh intents |
| Offline voice processing | Yes, after setup | Yes, after setup | Engine-dependent; offline not verified here | Yes, after model setup |
| App control | Open / switch apps | Desktop / app navigation | Launch/control apps and macros | Browser, Calculator, Notepad |
| Web interaction | Web browsing | Desktop/browser navigation; search workflow not verified | Custom actions; search workflow not verified | Encoded search query in default browser |
| Customization | Supported commands; custom workflow not evaluated | Custom commands supported | User-defined profiles and macros | Developer-maintained registry; no arbitrary macros |
| Feedback | UI and command guidance | Hints and recognition sounds | Macro actions, including speech output | Kazakh transcript and status |
| Execution boundary | Broad PC control | Broad Mac control | Configurable macros | Allowlisted intents and validated parameters only |

## 4.1 Competitive gap

Windows Voice Access is the closest platform competitor and offers much broader PC control than the MVP, but its documented language availability motivates a Kazakh-focused alternative. Apple Voice Control offers rich accessibility features on a different OS. VoiceAttack demonstrates configurable voice macros but is not documented here as a ready-made seven-intent Kazakh controller. Qazaq Voice trades breadth for explicit language focus, limited execution scope and testable behavior. This is a defensible project niche, not proof that no other Kazakh voice solution exists.

