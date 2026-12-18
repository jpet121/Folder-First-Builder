# Folder-First Builder changes since 1.1.0

Shorter instructions, stage-specific reads and optional compact verification. Default verification remains compatible. FILE_HASHES.json covers this revision. Historical checks below apply to the original release only.

## Original public release 1.1.0

## Included scope

Standalone folder-first instructions, conditional software/UI/reconciliation guides, compact templates, a thin optional local skill adapter, a standard-library helper, synthetic examples and helper tests. The full app route is preserved when requirements justify it; ordinary document/workbook tasks can remain small.

## Privacy and portability

The release is assembled from an explicit file allowlist. It contains no personal transcript sets, source PDFs, private reference/workflow archives, personal project inputs/outputs, historical run records, account configuration or prior chat state. Personal context and references to outside private folders were replaced with self-contained public guidance. STATE.md starts with no active job.

All included payloads are UTF-8 text/code. Archive filenames are relative and contained under one Folder-First-Builder folder. ZIP owner/comment/host metadata are omitted and timestamps normalized. FILE_HASHES.json maps included file paths to SHA-256, excluding itself. Hashes detect changed bytes; they do not authenticate authorship or establish semantic correctness.

## Verification performed

- All 12 included helper/synthetic-fixture tests passed from a fresh extraction of this ZIP on Windows with Python 3.12.
- The optional helper was also invoked as a separate process in the extracted copy: fresh scaffold creation succeeded, an unchanged checkpoint verified, an added output was detected, and a repeated scaffold command preserved existing work.
- The archive file inventory, safe paths, UTF-8 payloads, internal instruction targets, manifest hashes and ZIP round-trip were checked.
- Included text and paths were scanned for personal-context identifiers, absolute user paths, email addresses and common credential/key patterns; no findings remained. The file selection and public replacements were reviewed separately from pattern scanning.

## Limits

No real user application was built or independently evaluated to validate all future agent behavior. Native Debian/macOS execution has not been performed. Test evidence concerns these fixtures and this release. Each real task needs its own acceptance and intended-environment checks. Third-party skill bundles, books and formal workflow modules are not included or installed; the explicit core method works without them.
