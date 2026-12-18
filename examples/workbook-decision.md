# Workbook selection example — decision only

Need: a person maintains a small list of task estimates and actual hours, edits rows in Excel or LibreOffice, and sees totals and variance. There is one editor and no requirement for an online service.

R1: Rows remain editable in an ordinary spreadsheet. R2: totals and variance recalculate from the edited inputs. R3: a zero-hour item is valid; missing hours are visibly incomplete rather than silently treated as zero. R4: the user can identify input cells and verify the update.

Selected form: an ordinary workbook inside a folder with a short TASKER.md, source data and update instructions. A static PDF cannot recalculate. A custom app adds hosting, UI and maintenance with no unmet requirement. No database or agent team is needed.

Planned acceptance examples: estimates 2 and 3, actuals 1 and 4 → totals 5 and 5, variance 0; changing the second actual to 6 → actual total 7, variance +2; a permitted zero remains zero; a missing required actual is marked incomplete. Reopen the exported workbook and verify formulas and displayed figures with the intended spreadsheet application.

Failure and recovery: an overwritten formula gives stale totals. Use clear input areas, preserve the original data, test a changed driver on a copy and restore the baseline. Formula protection is optional only if needed; do not invent a login system.

Status: this is a requirements/selection demonstration. No workbook has been built or recalculated as part of this example. The future agent must use the actual available spreadsheet skill and produce/test the workbook before calling that real job done.
