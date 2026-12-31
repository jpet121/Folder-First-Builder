# Folder-First Builder

Create a project handoff with source files, a checked result and a saved next step so anyone can resume work without the original chat.

## Quick start

Open the extracted Builder folder with a file-capable assistant. Python is optional for automatic change checks.

1. Choose an unused job folder outside Builder and grant access to your inputs.
2. Ask your assistant to follow [TASKER.md](TASKER.md). Specify the result, recipient, input files and job folder.
3. Review the proposal and authorize the assistant to build, test and save the handoff.

> Follow TASKER.md. Make [result] for [recipient] using [files or requirements].
> Work in [new folder]. Preserve my requirements and originals.
> Explain your choice, how I can check it and how to recover. Wait for approval before creating anything.

If you already authorize the work, replace the last sentence with “Build, test and save the handoff.”

## Check the result

Open `outputs/` in the job folder. Check `BRIEF.md` for evidence and `STATE.md` for the next step.

## Limitations

Keep jobs, credentials and private records outside Builder. Checkpoints detect changes and cannot restore lost files. Keep backups.

## What do I open?

| I need to… | Open |
|---|---|
| Check a proposal or continue yesterday’s job | [Start and resume](START_HERE.md) |
| See a finished example | [Weekly handoff](examples/document-only/outputs/handoff.md) |
| Choose a note, workbook, script or interface | [Worked decisions](examples/README.md) |
| Detect changes since a checkpoint | [Optional helper](scripts/README.md) |
| Operate the Builder as an agent | [Task instructions](TASKER.md) |

[Changes](RELEASE_NOTES.md) · [Inventory](FILE_HASHES.json) · [Credits](CREDITS.md) · [License](LICENSE)
