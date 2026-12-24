# Check a workspace

Use Python 3.8+ with its standard library. Run these commands from Builder.
Use python3 in place of python on Debian. Choose a fresh local path. Work with one writer and stop edits during a scan.

## Create once

```sh
python scripts/workspace.py new ../Report --name Weekly --goal "Explain progress" --form document --reason "One handoff" --requirement "Cite evidence"
```

Expect “scaffold only”. Fill in the job files and produce the result.
Repeat --requirement for more cases. Choose document, workbook, files, html, script or app.
For html, script or app supply --unmet with the requirement a simpler form misses.
Use --stages research review only when separate handoffs help. Name stages with lowercase letters, digits, underscores or hyphens.
An existing destination is refused. Inspect interrupted setup and preserve work before continuing.

## Save reviewed work

Update STATE.md. Keep a separate backup. A checkpoint stores hashes and instructions, never file contents.

```sh
python scripts/workspace.py checkpoint ../Report --note "Reviewed the draft" --next "Confirm the due date"
```

Read the next action and change counts.

```sh
python scripts/workspace.py resume ../Report --summary
```

Inspect the affected paths.

```sh
python scripts/workspace.py verify ../Report
```

Verify reports changes alone.
Use --summary with resume or verify for counts. Omit it to see paths.

| Exit | Meaning | Next step |
|---|---|---|
| 0 | Saved or unchanged | Check the actual content and continue. |
| 2 | Added, missing or changed files | Inspect paths. Restore accidental changes or checkpoint reviewed edits. |
| 1 | Invalid input, unreadable files or damaged history | Read the error. Fix access or restore a known good copy. |

## Interrupted work

Keep damaged history for diagnosis. A temporary file ending in .tmp has no effect on saved history.
Retry verification. If a numbered file is missing, changed or partial, restore the matching chain from backup.
Without a backup, preserve the folder, inspect actual work and establish a new baseline in a separate job.
Never use a new checkpoint to hide a failed check.

Scan regular files. Avoid links, junctions and special files. Exclude .git, .checkpoints, __pycache__, .venv and node_modules directories.
Use a local filesystem supporting exclusive file creation and hard links on Linux.
Keep secrets elsewhere. Use a new job after 9,999 checkpoints.
These local comparisons cannot authenticate the newest record, detect a removed tail, restore files or prove correctness.
