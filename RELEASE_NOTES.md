# 1.2.1

The README now shows how folders, written rules and templates work together as a reusable tool. Follow an invoice check across two months, change a rule and test it in a fresh chat. RepoBrief metadata now reflects the same approach. No runtime changes.

# 1.2.0

Resume, verify and checkpoint now reject blank saved handoffs, invalid timestamps and mismatched checkpoint filenames. The text example preserves indentation and trailing spaces. The README and GitHub metadata were refreshed with RepoBrief.

# Changes since the local 1.1.0 package

Use resume to read the saved next action alongside changed files. Existing new, checkpoint and verify commands remain available.
The helper validates the whole numbered history before accepting a new checkpoint.
It writes a temporary file first. Duplicate numbers, malformed records and blank new handoffs are refused.
Keep existing workspaces and backups separate. See [recovery](scripts/README.md).

Run `python -B -m unittest discover -s tests -v` from this folder.
The [inventory](FILE_HASHES.json) covers package files except itself and GitHub automation.
Verify source identity separately. Keep private jobs and evidence out of published copies.
