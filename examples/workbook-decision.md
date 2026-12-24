# Track estimated and actual hours

One editor uses Excel or LibreOffice. The editor needs totals and variance without an online service.

- R1. Keep spreadsheet rows editable.
- R2. Recalculate totals and variance when inputs change.
- R3. Accept zero hours. Flag missing hours as incomplete.
- R4. Make input cells easy to identify and updates easy to verify.

## Choose a workbook

Keep the workbook, source data, update instructions and a short TASKER.md together.
A static PDF cannot recalculate. A custom app would add hosting, interface work and maintenance.
This job needs no database, login or agent team.

## Check the result

1. Enter estimates of 2 and 3 hours and actuals of 1 and 4. Expect both totals to equal 5 and variance to equal 0.
2. Change the second actual to 6. Expect an actual total of 7 and variance of +2.
3. Enter zero, then clear the cell. Check that only the missing value triggers an incomplete status.
4. Reopen the export in the intended application. Check formulas and displayed results.

Keep the original data. Test an input change on a copy to catch overwritten formulas and stale totals.
Restore the baseline if necessary. Protect formulas only when needed.

This example covers selection only. Use the available spreadsheet skill to build and test the workbook before claiming completion.
