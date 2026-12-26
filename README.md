# Qazaq Voice — Kazakh Voice Control System

**Diploma Project:** Development of an Intelligent Voice Control System in the Kazakh Language Based on Neural Networks

**University:** Astana IT University  
**Program:** Software Engineering  
**Group:** SE-2413  
**Target Platform:** Windows 11  
**Project Stage:** Capstone MTR — integrated text/voice command service and desktop prototype; live voice validation pending

## Overview

**Qazaq Voice** is a proposed intelligent voice assistant designed to enable users to interact with Windows 11 through Kazakh-language voice commands.

The project focuses on combining neural automatic speech recognition (ASR), natural-language command interpretation, and safe operating-system integration.

The intended system will recognize spoken Kazakh commands, identify predefined user intents, validate requested actions, and execute approved Windows operations.

The project also explores potential accessibility benefits for users who may prefer alternative methods of computer interaction.

## Project Objectives

- Investigate neural speech recognition approaches suitable for Kazakh.
- Design a Windows desktop voice assistant with a clear user interface.
- Recognize and classify a limited set of Kazakh commands.
- Validate commands before executing operating-system actions.
- Provide understandable feedback and error handling.
- Support manual text input as an alternative to voice commands.
- Evaluate recognition accuracy, execution reliability, latency, and safety.

## Planned Voice Commands

The initial MVP scope contains seven supported intents.

| Intent | Kazakh Example | Intended Function |
|---|---|---|
| `open_browser` | Браузерді аш | Open the default web browser |
| `open_calculator` | Калькуляторды аш | Launch Windows Calculator |
| `open_notepad` | Блокнотты аш | Launch Notepad |
| `volume_up` | Дыбысты көтер | Increase system volume |
| `volume_down` | Дыбысты азайт | Decrease system volume |
| `show_time` | Уақытты көрсет | Display the current time |
| `web_search` | Google-дан Астананы ізде | Search the web for a specified query |

Requests outside the approved command set are intended to be rejected safely.

## Proposed System Architecture

The planned processing pipeline is:

**Microphone → Audio Preprocessing → Neural ASR → Text Normalization → Intent Recognition → Action Validation → Windows Execution → User Feedback**

Text input will bypass microphone capture and ASR while using the same command interpretation and validation components.

### Architecture Diagrams

**System Context Diagram**

![System Context Diagram](diagrams/01-system-context.png)

**Use Case Diagram**

![Use Case Diagram](diagrams/02-use-cases.png)

**Component Diagram**

![Component Diagram](diagrams/03-component-diagram.png)

Editable Mermaid diagram sources are available in the [`diagrams/`](diagrams/) directory.

## Technologies

| Area | Technology or Approach | Status |
|---|---|---|
| Target operating system | Windows 11 | Selected target platform |
| Neural speech recognition | Whisper, XLS-R and other candidates | Under evaluation |
| Main development language | Python | Proposed |
| Desktop interface | PySide6 | Proposed |
| Intent recognition | Rule-based MVP, with possible ML extensions | Implemented for typed commands |
| Windows integration | Allowlisted Windows APIs and approved application launching | Handler code present; Windows verification pending |
| UX prototype | HTML, CSS, JavaScript | Interactive demonstration available |
| Architecture diagrams | Mermaid | Prepared |
| Version control | Git and GitHub | Project repository |
| Task management | YouTrack | Project board |

## Current Implementation Status

The first checkpoint includes:

- Project proposal and scope.
- Preliminary user needs assessment.
- Literature review and source matrix.
- Comparison of existing voice-control systems.
- Technology comparison.
- Functional and non-functional requirements.
- System architecture and diagrams.
- Interactive UX prototype.
- Verification and evaluation plan.
- Project management and risk analysis.
- Supervisor consultation summary.

**Current backend:** the supplied main-branch snapshot (`64a5d3d`) contains a text-command CLI, deterministic NLU, seven registered Windows handlers and parameter validation. It also contains separate microphone recording, preprocessing and debug WAV modules. The HTML prototype still simulates interaction; local neural ASR and real desktop GUI integration remain pending.

## MTR live desktop prototype

The MTR desktop client connects the microphone/Whisper and typed-command paths
to the existing allowlisted Windows handlers. It is distinct from the earlier
simulated HTML mockup. The PA2 dry run is preserved for comparison.

```powershell
python -m pip install -r backend/requirements-desktop.txt
python -m unittest discover -s tests -v
python -m backend.app.desktop
```

The desktop client executes real validated actions. Use the text field for
silent testing and the Listen button for explicit five-second capture.

- [MTR terminal integration](docs/mtr/README.md)
- [Desktop prototype and verification](docs/mtr/desktop.md)
- [AI use log](docs/mtr/ai-log.md)


## Backend setup and component tests (Windows PowerShell)

From the project root, use Python 3.11 and the repository dependency file:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r backend/requirements.txt
python -m unittest discover -s tests -v
```

To run the actual typed-command CLI on Windows:

```powershell
python -m backend.app.main
```

Use `Уақытты көрсет`, `Калькуляторды аш`, or `Google-дан Астана ізде`; enter `exit` to quit. It can execute approved Windows operations; review input before triggering.

To test the separate microphone demo (records five seconds and writes a local debug WAV):

```powershell
python -m backend.app.audio.demo
```

The debug file `local_audio/test_recording.wav` is ignored by Git; remove it after testing. It is not a production privacy implementation.

On 19 Dec 2026, the supplied archive passed **23/23** existing unit tests and **46/46** parser rule checks in a Linux verification environment (Python 3.12.16, NumPy 2.3.5). This does not verify the pinned Windows environment, microphone hardware, Windows execution, ASR accuracy or integrated latency. Run the documented commands locally before claiming Windows support. See [snapshot verification](docs/pa1/snapshot-verification.md).

## Capstone PA1

- [Project proposal](docs/pa1/proposal.md), [charter and repository evidence](docs/pa1/charter-and-repository.md)
- [User evidence](docs/pa1/user-evidence.md) and [four response summaries](docs/pa1/user-response-summary.md), [literature review](docs/pa1/literature-review.md), [references](docs/pa1/references.md)
- [System comparison](docs/pa1/system-comparison.md), [technology comparison](docs/pa1/technology-comparison.md), [scope and evaluation](docs/pa1/scope-and-evaluation.md)
- [PA1 task board draft](docs/pa1/task-board.csv), [AI use statement and interview guide](docs/pa1/ai-use-and-interview-guide.md), [AI log](docs/pa1/ai-log.md)

PA1 includes the October survey summary and four additional user-response records. Four discussions summarized; verify consent and retain notes privately. Final owner confirmation and the `pa1` Git tag pointing to the reviewed submission commit remain pending. Existing checkpoint docs remain intact.

## UX Prototype

The interactive UX demonstration is located at:

[`prototype/index.html`](prototype/index.html)

To run:

1. Download or clone this repository.
2. Open `prototype/index.html` in a browser.
3. Choose a Kazakh command example or enter a command manually.
4. Observe the simulated processing, success, and error states.

On Windows, `prototype/LAUNCH_WINDOWS_WINDOW.bat` can optionally launch the prototype in an application-style browser window.

### Prototype Screenshots

![Initial Interface](prototype/mockup_screenshot.png)

![Successful Command Simulation](prototype/demo_success.png)

![Unsupported Command Simulation](prototype/demo_error.png)

The screenshots show simulated UX interactions, not confirmed Windows actions.

## Documentation

The documentation is organized into eleven first-checkpoint tasks.

| Task | Document |
|---|---|
| KVC-1 — Project Proposal | [Project Proposal](docs/KVC-01_PROJECT_PROPOSAL.md) |
| KVC-2 — Project Relevance | [Relevance Evidence](docs/KVC-02_RELEVANCE_EVIDENCE.md) |
| KVC-3 — Literature Review | [Critical Literature Review](docs/KVC-03_CRITICAL_LITERATURE_REVIEW.md) |
| KVC-4 — Existing Systems | [Existing System Comparison](docs/KVC-04_EXISTING_SYSTEM_COMPARISON.md) |
| KVC-5 — Technologies | [Technology Comparison](docs/KVC-05_TECHNOLOGY_COMPARISON.md) |
| KVC-6 — Requirements | [Requirements Specification](docs/KVC-06_REQUIREMENTS_SPECIFICATION.md) |
| KVC-7 — Architecture | [System Architecture](docs/KVC-07_ARCHITECTURE.md) |
| KVC-8 — UX Prototype | [UX Prototype Documentation](docs/KVC-08_UX_PROTOTYPE.md) |
| KVC-9 — Evaluation | [Verification and Evaluation Plan](docs/KVC-09_VERIFICATION_PLAN.md) |
| KVC-10 — Management | [Project Management and Risks](docs/KVC-10_PROJECT_MANAGEMENT_RISKS.md) |
| KVC-11 — Supervisor Feedback | [Supervisor Consultation and Feedback](docs/KVC-11_SUPERVISOR_FEEDBACK.md) |

**Literature Matrix:** [`docs/literature_matrix.xlsx`](docs/literature_matrix.xlsx)

**UX Evidence:** [`docs/KVC8_UX_PROTOTYPE_EVIDENCE.md`](docs/KVC8_UX_PROTOTYPE_EVIDENCE.md)

### First Checkpoint Report

- [Final Report — PDF](Qazaq_Voice_First_Checkpoint_Report_Condensed.pdf)
- [Final Report — DOCX](Qazaq_Voice_First_Checkpoint_Report_Condensed.docx)
- [Final Report — Markdown](Qazaq_Voice_First_Checkpoint_Report_Condensed.md)

These links refer to the consolidated report files included in the repository submission.

## Project Team

| Team Member | Planned Responsibility |
|---|---|
| Temirgali Nurislam Kairatuly | Project coordination, technical analysis, requirements, architecture, and project management |
| Myrzatay Alan Abayuly | User research, scientific literature, and existing-system analysis |
| Abdigali Nurassyl Zhandosuly | UX prototyping, evaluation planning, and supervisor feedback documentation |

**Scientific Supervisor:** Turarova Marzhan Kabdikalievna

Responsibilities describe the project work allocation. Actual contributions should be supported by repository history and review records.

## Project Management

**GitHub:** https://github.com/NurTem06/kazakh-voice-control-system

**YouTrack Project:** https://kazakh-voice-control.youtrack.cloud/projects/KVC

**Kanban Board:** https://kazakh-voice-control.youtrack.cloud/agiles/204-1/current

The checkpoint is organized into eleven tracked tasks, KVC-1 through KVC-11.

## Next Development Steps

1. Evaluate and select a Kazakh-compatible neural ASR model.
2. Integrate the existing separate microphone and preprocessing modules with the ASR and existing text-command pipeline.
3. Implement the real Windows desktop UI using the UX mockup as a design reference.
4. Verify existing allowlisted handlers and validation on Windows; add executor tests.
5. Prevent production raw audio retention and handle failures safely.
6. Perform end-to-end recognition and command execution tests.
7. Measure WER, CER, intent accuracy, task success, and latency.
8. Improve usability, security, and accessibility based on evaluation results.

## Academic Status

This repository contains research, design documentation, a UX demonstration, and a first backend foundation. It is not an integrated or experimentally validated voice assistant.

It should not be interpreted as a completed or experimentally validated intelligent voice assistant.

**Institution:** Astana IT University  
**Checkpoint Date:** 24 October 2026
