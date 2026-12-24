# Folder-First Builder

Create a project handoff with the result, source materials and instructions for resuming work.

Start with a folder and a file-capable assistant. Use Python only if you want automatic change checks.

## First run

1. Extract the whole Builder folder. Open it with your assistant.
2. Grant access to the inputs. Choose an unused job folder outside Builder.
3. Paste this request, replacing the brackets.

> Follow TASKER.md. Make [result] for [recipient] using [files or requirements].
> Work in [new folder]. Preserve my requirements and originals.
> Explain your choice, how I can check it and how to recover. Wait for approval before creating anything.

If you already authorize the work, replace the last sentence with “Build, test and save the handoff.”

## What do I open?

| I need to… | Open |
|---|---|
| Check a proposal or continue yesterday’s job | [Start and resume](START_HERE.md) |
| See a finished example | [Weekly handoff](examples/document-only/outputs/handoff.md) |
| Choose a note, workbook, script or interface | [Worked decisions](examples/README.md) |
| Detect changes since a checkpoint | [Optional helper](scripts/README.md) |
| Operate the Builder as an agent | [Task instructions](TASKER.md) |

In your job folder, open `outputs/` for the result. Check `BRIEF.md` for evidence and `STATE.md` for the next step.
Keep jobs, credentials and private records out of this package.

[Changes](RELEASE_NOTES.md) · [Inventory](FILE_HASHES.json) · [Credits](CREDITS.md) · [License](LICENSE)
