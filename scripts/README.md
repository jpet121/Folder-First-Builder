# Optional mechanics

Core folder prompting does not need this script. It is supplied because repeating safe scaffold creation and file-hash inventories is mechanical work. Python 3.8+ and its standard library are sufficient; no model calls, network or API key are used.

Use `python` on Windows or `python3` on Debian, from the Builder folder. These examples use a new target under the current directory; choose your actual new destination. Quote paths and text containing spaces.

```
python scripts/workspace.py new "../My New Report" --name "Weekly report" --goal "Give the owner a sourced weekly status memo" --form document --reason "A memo satisfies the reading and handoff need" --requirement "Each conclusion points to its supplied evidence"
python scripts/workspace.py checkpoint "../My New Report" --note "First draft checked" --next "Review the conclusions with the owner"
python scripts/workspace.py verify "../My New Report"
```

For html/script/app, `--unmet` records the requirement that simpler options cannot meet. It is a rationale field, not an intelligent solution selector. The agent must evaluate the rationale. `--stages research review` adds contracts only if justified. Do not add them for symmetry.

`new` refuses any existing destination, even an empty one. It creates a scaffold marked incomplete; the agent must replace stage-template instructions and produce the real result. If interrupted during creation, the target may be partial: inspect and resume intentionally or choose a different new destination. The script never deletes or merges an existing workspace.

Update STATE.md before checkpointing. A checkpoint inventories regular files and stores a continuation note, with a hash link to its predecessor. `verify` detects changed, missing or added files against the latest baseline. It does not decide whether the changes are good. Use `verify "../My New Report" --summary` for counts only. Exit codes and integrity checks stay the same. On differences rerun without `--summary` for all paths before accepting changes. After reviewing an intentional change, save a new checkpoint.

Exclusions are .checkpoints, .git, __pycache__, .venv and node_modules directories. Linked paths/junctions are rejected to avoid reading outside the root. The helper is for a quiescent local workspace with one writer; it is not a transactional snapshot or concurrent-run coordinator. Keep credentials outside the workspace or use a more suitable backup strategy. Hashes do not prove factual correctness or authenticate a manifest.

Exit codes: 0 saved/unchanged; 2 files differ; 1 invalid request or local I/O/manifest error. A process may leave a partial file if forcibly interrupted during writing; do not treat it as a valid checkpoint until JSON loads and verification succeeds. Independent backups remain useful.
