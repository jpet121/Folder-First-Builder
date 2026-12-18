# Start here

Use the [first-run prompt](README.md#first-run) with an assistant that can read your inputs and write the result.
For a browser chat, upload or connect the files and confirm that you can save the output.
A path typed into chat alone does not grant access.

## Describe the job

Share an existing specification unchanged, including its IDs, priorities and acceptance criteria.
If you have only an idea, describe the recipient and the task. Ask for one focused question at a time.
Choose an unused destination such as a new `Weekly handoff` folder beside the Builder folder.

Check the proposal against three questions.

- What will I open or run?
- Why would a simpler document, workbook or existing tool fall short?
- What evidence will demonstrate success, including a likely failure case?

## Approve and inspect

When the proposal meets your needs, send this instruction.

```text
Proceed with the agreed scope at the named destination.
Complete the deliverable, verify it and save progress.
Ask before any external commitment outside this authorization.
```

If you already authorize implementation, replace the approval pause in the first prompt with that instruction.
Confirm any additional software, service access or deployment required for your job.

Open the result and try a representative task. For a workbook, check a calculation against a known answer.
For a user interface, try the main interaction and a recovery step.
Look for untested targets or missing user validation in the job's state.

## Resume a job

Open the job folder containing its own `TASKER.md` and `STATE.md`. Give your assistant this request.

```text
Read TASKER.md and STATE.md. Inspect the existing inputs, outputs and acceptance evidence.
Continue from the first unfinished step. Preserve my work and recheck anything affected by changed inputs.
```

If setup stopped partway through, inspect the partial folder before continuing. Never generate a new workspace over it.
If you used the [checkpoint helper](scripts/README.md), check for changed files with `verify --summary` and the workspace path.
Rerun without `--summary` to identify individual files. Review changes before saving another checkpoint.
Keep separate backups. A matching hash only establishes that file bytes match the recorded baseline.
