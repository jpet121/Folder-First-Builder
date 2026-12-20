# Folder-First Builder

Turn requirements into a project handoff with a proposed solution, saved progress and checks that let you resume work later.

**Who it helps**

People building projects with a file-capable AI assistant.

## Why it matters

A new chat can lose decisions made during earlier work.

The project folder keeps the original request and progress available for the next session.

## Quick start

Choose a new destination outside the Builder folder.

1. Open [TASKER.md](TASKER.md) in your assistant.
2. Use the first-run prompt below with your requirements.

**Expected result**

You get a recommendation to review before implementation.

## Limits

Approve the approach before the assistant creates the workspace.

## Help

See the [worked examples](examples/README.md) for sample requests.

[Start here](START_HERE.md) · [Worked examples](examples/README.md) · [Optional Python helper](scripts/README.md) · [Automated checks](https://github.com/jpet121/Folder-First-Builder/actions/workflows/verify.yml)

## First run

1. [Download the source ZIP](https://github.com/jpet121/Folder-First-Builder/archive/refs/heads/main.zip) and extract the entire folder, or clone this repository.
2. Open the folder containing `TASKER.md` in Codex or another assistant with file access.
3. Give the assistant access to the relevant inputs. Choose a new destination outside the Builder folder.
4. Paste the prompt below and replace the text in brackets.

```text
Follow TASKER.md in this folder. Preserve my supplied requirements as the baseline.
Explain your recommendation and wait for my approval before creating the workspace or implementing it.

Requirements: [text or paths]
New workspace: [destination]
```

Review the proposed result, risks and checks. When ready, approve the build in the same conversation.

## Try a weekly handoff

Ask for a one-page note listing completed work, supporting evidence, unresolved issues and the next action.
Compare the [example brief](examples/document-only/BRIEF.md) with the [finished note](examples/document-only/outputs/handoff.md).
A document handles this job. For repeated file processing, a [short script](examples/repeated-text/BRIEF.md) can save manual work.

## Find your work

Open `outputs/` in the new workspace for deliverables. Check `BRIEF.md` for decisions and evidence and `STATE.md` for remaining work.
Use [resume and recovery instructions](START_HERE.md#resume-a-job) after an interruption.
Keep private input files and job results outside the public repository.

## For agents and contributors

- Follow [TASKER.md](TASKER.md) and the [decision process](guides/PROCESS.md). Load [software guidance](guides/SOFTWARE.md) when the job requires it.
- The optional [Python helper](scripts/README.md) creates folders and checks file changes. The core instructions require no Python installation.
- See [release notes](RELEASE_NOTES.md), [file hashes](FILE_HASHES.json) and [credits](CREDITS.md) for scope, integrity and sources.

[MIT license](LICENSE)
