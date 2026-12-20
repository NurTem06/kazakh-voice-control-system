# 1. Project proposal and charter

## 1.1 Problem statement

Kazakh-speaking Windows users may prefer to perform common desktop tasks by speaking Kazakh rather than switching languages or using a keyboard and mouse. Although Windows Voice Access provides hands-free PC control, its published supported-language list does not include Kazakh [1]. General speech recognition is also not equivalent to command execution: a transcript must be interpreted, validated and mapped to an authorized operating-system action. Qazaq Voice addresses this specific gap with a local, task-focused voice controller for Windows 11.

## 1.2 Target users and stakeholders

Primary users are Kazakh-speaking students and other Windows desktop users. A secondary audience includes people who prefer hands-free interaction; the MVP is not presented as a certified accessibility solution. The supervisor approves scope and academic deliverables; developers and QA maintain the system and verify its behavior; a privacy/security reviewer checks audio handling and execution restrictions.

## 1.3 Aim, objectives and expected outcomes

Aim: design, implement and evaluate a Windows 11 desktop application that recognizes supported spoken Kazakh commands, maps them safely to local actions and gives understandable feedback.

| Objective | Measurable outcome |
| --- | --- |
| O1. Define and validate requirements | Seven-intent charter; October questionnaire and four additional user records; approved scope and prioritized backlog. |
| O2. Implement local recognition and intent mapping | At least 90 of 100 held-out supported utterances classified correctly; all 21 approved text variants mapped. |
| O3. Implement a restricted Windows executor | Seven intents demonstrated; 50 of 50 unsupported/malformed inputs blocked; no raw speech transmitted. |
| O4. Deliver usable feedback and verify feasibility | At least 95 of 100 supported trials provide status within 3 s; 8 of 10 first-time users complete tasks. |
| O5. Produce reproducible engineering evidence | Versioned source, installation instructions, tests, results and release/demo evidence; exact PA1 Git tag. |

Expected deliverables: a working desktop MVP, modular Python source, Kazakh phrase glossary, benchmark and acceptance-test reports, README and project documentation. All numerical acceptance targets are proposed, not measured product results. Component-level test results appear in Section 7.

