# Folder-First Builder — Public Edition 1.1.0 (locally revised)

Turn requirements into the simplest complete solution. The output can be a document, workbook, organized folder, script, HTML tool or application. When an app is justified, the route includes UI design/prototyping where needed, requirements/UI reconciliation, implementation, integration, testing, review and handoff.

## What you need

- A file-capable AI environment that can read and write a folder and use tools appropriate to the task. A local Codex project is one option; other capable agents can be explicitly told to read TASKER.md.
- Your requirements or a plain-English idea, any relevant input files, and a new destination for that job.
- No Python, API key, paid extension, private reference archive or third-party skill bundle is required to read and follow the core workflow. The selected job may need additional tools or access; the agent must check and explain those requirements.

A browser-only chat without local file access needs uploaded/connected material and a way to create the resulting files. Merely typing a local path does not grant access to that computer.

## Start in five steps

1. Extract the ZIP completely. Open the extracted **Folder-First-Builder** folder containing README.md and TASKER.md. Work from that folder rather than inside the ZIP viewer.
2. Give your agent access to that folder and the input material. In a local Codex project, choose this folder as the working project and start a new chat. Read access to a folder does not automatically grant every external service permission.
3. Copy the prompt below. Paste your developed requirements or provide their accessible file paths. Choose a new, separate output destination; the agent can create it after your go-ahead.
4. Review the agent's gap questions, recommendation, risks and proposed tools. It should preserve settled requirements and ask only consequential questions.
5. When satisfied, authorize the build. The agent creates the job workspace, completes the actual result, verifies it and saves continuation state. The builder is reusable for another job.

## Copy-and-paste starting prompt

```text
Follow TASKER.md in this folder. Preserve my supplied requirements as the baseline.
Explain your recommendation and wait for my approval before creating the workspace or implementing it.

Requirements: [text or paths]
New workspace: [destination]
```

If you have a rough idea, replace the sentence about supplied requirements with: “Ask me focused questions, one at a time, to establish the goals, inputs, outcomes, constraints and success criteria.”

To approve the proposed work, say: “Proceed with the agreed scope at the named destination. Complete the real deliverable, verify it and save state. Ask before an external commitment outside this authorization.”

If you already want implementation to proceed without a planning pause, replace the wait instruction with explicit build authorization. Paid services, external messages and deployment are governed by your actual authorization and environment.

## Where your task's files go

The destination in your prompt is the job's working folder. Choose it on your own computer, for example a new folder under your Documents/Tasks directory. The agent should keep the reusable builder and each job separate.

A typical small job contains TASKER.md, a thin AGENTS.md adapter, BRIEF.md for requirements/decisions/evidence, STATE.md for progress, and inputs/outputs folders as needed. Scripts, stages, tests and reference folders appear only when justified. Templates are starting formats, not finished deliverables.

For later use, open the generated job folder and say:

```text
Read TASKER.md and STATE.md. Inspect the existing inputs, outputs and
acceptance evidence. Continue from the first unfinished step, preserving
my existing work. Recheck evidence affected by changed inputs.
```

## What is included

- TASKER.md and AGENTS.md: operating contract and a thin Codex entry point.
- guides/: ordered process, conditional software/UI/reconciliation guidance and stage-specific tool selection.
- templates/: compact brief, state and stage-contract formats.
- examples/: synthetic document/script examples plus workbook/interface selection examples. No personal projects.
- scripts/: optional standard-library helper for new scaffolds and byte-integrity checkpoints.
- tests/: helper and synthetic fixture tests.
- .agents/skills/: optional local adapter pointing to the same TASKER.md. It does not install other skills.
- CREDITS.md, RELEASE_NOTES.md and FILE_HASHES.json: public attribution, verification scope and package integrity.

The core method is self-contained. Third-party skills, books, connectors and formal workflow modules are optional external capabilities; none are bundled or silently installed. No proprietary/private archive is needed.

## Optional Python helper

Use Python 3.8+ only if you want the mechanical helper. Read scripts/README.md for exact commands. It creates a scaffold, saves byte hashes and compares changed/missing/added files. It makes no model/network calls. It does not generate a complete app or verify semantic correctness on its own.

From this folder, run the included tests with `python -m unittest discover -s tests -v` on Windows or `python3 -m unittest discover -s tests -v` on a machine where that command selects Python. No third-party Python packages are required.

The text files and relative paths are intended to be portable. This release was tested on Windows with Python 3.12; native Debian/macOS execution and independent agent behavior evaluations have not been performed. Every real task still needs its own target-environment and acceptance checks.
