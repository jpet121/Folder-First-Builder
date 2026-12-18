# Worked examples and limits

These are synthetic demonstrations, not additional user projects. They show how to reason about the output form. Two include executed artifacts: a document-only handoff and a repeated text-combination script. The workbook and interface cases are design/selection examples, not completed workbooks or apps.

- document-only/BRIEF.md → a complete one-page operating note. No custom code required by its job.
- repeated-text/BRIEF.md → a small executable script because repeatable file mechanics are required.
- workbook-decision.md → existing spreadsheet capability, not a web app. A future real workbook must be authored and checked with the available spreadsheet tools.
- interface-decision.md → an interface is conditional on observable interaction needs; embedded authenticated sites require a separate feasibility test.

The helper's behavior is exercised by tests/test_workspace.py. Run from Builder: `python -m unittest discover -s tests -v` (or `python3` on Debian). Tests use temporary directories and do not modify these examples. They prove local mechanics and fixture results, not that every LLM will make the same design judgment. No independent fresh-agent evaluation or native Debian execution was performed for this version.
