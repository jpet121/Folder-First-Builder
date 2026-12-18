# Software delivery

Use after solution selection. Work through the sections in order. On resume read the active section and revisit prerequisites affected by changes. Keep one trace from original requirement through design and implementation to evidence. Split records only for distinct owners, audiences or handoffs.

## 1. Allocate

Use the existing intake. Map every requirement and child example to a mechanism and check. Resolve or flag blocking conflicts. Identify users, normal and failure paths, ownership, integrations, platforms and applicable constraints including offline use, dependencies, accessibility, performance and data handling. Update the allocation as design evolves.

## 2. Capabilities

Consult TOOLBOX.md for stage selection. Check actual languages, packages, services, browsers and connectors. Verify changing dependencies and integrations against current documentation. Probe uncertain mechanisms cheaply. Record blockers. Seek installation only for required missing capabilities without authorized substitutes. Apply mandatory project policies and respect delegation authority.

## 3. Design and repair before implementation

Define interaction, data shape, storage, interfaces, configuration, errors and integration contracts for the real environment. Justify the stack and alternatives. Hide real complexity behind simple interfaces. Establish ownership before concurrent writes. Cover identity, permissions, secrets, validation, repeat safety, retries, backup and recovery as risks warrant.

For screens, forms, navigation or dashboards, read UI.md and inspect the working prototype. For headless work, record why and describe the operator interface.
Read BASELINE.md before implementation. Reconcile requirements and design, repair the solution and failures, and prepare ordered work. Return material changes to reconciliation and owner decisions. Honor approval holds and block dependent work on unresolved mandatory conflicts.
For selected formal modules or engineering policies, consult WORKFLOW.md and apply their real contracts and validators.

## 4. Implement

Run one representative journey through real layers before expanding. Reuse matching prototype code and checks. Replace simulations where real behavior is required. Test observable interfaces and label fixtures. Use relevant planning, implementation, TDD and diagnosis skills. Where optional skills are absent follow the explicit plan.

Finish all paths in verifiable increments including configuration, integration, error handling and usable controls. Preserve user work on repeated runs. Diagnose reproducible failures before changing code. Reject stubs, hard-coded successes and compile-only evidence.

## 5. Integrate and verify

Run representative journeys against the actual UI or CLI including arguments, results and failures. Exercise required real services where authorized and available. Identify mocks. Keep prototype checks separate from final tests.

Use unit, integration, end-to-end, inspection or demonstration evidence according to risk. Check valid and invalid guard inputs. Exercise repeat runs and recovery for state and external actions. Check applicable accessibility, security and performance with measurements.

Where required test first use, realistic roles/data, safe reset, own-source setup/refresh/rejection, unscripted searches with permissions and production/AI/evaluation boundaries. Record requirement results per PROCESS.md. Repair causes, rerun affected checks and mark stale evidence. Limit expansion to changes or unresolved risks. Missing target or integration checks prevent full verification.

## 6. Review

Apply relevant code review to the actual change and original requirements. Review behavior, maintainability, complexity and risk controls. Resolve or disclose material findings and impact. Simplify and retest. Assess representative use separately from actual user validation. Report real reviewers and methods.

## 7. Handoff

Deliver working artifacts, dependency/setup commands, configuration, run/stop instructions, sample input/output, limits, maintenance and recovery. Tailor the job's TASKER.md to its interfaces, local paths and commands so it works independently. Retain baseline, decisions and evidence. Include agreed support files and external prerequisites. Exclude credentials.

Perform authorized setup and execution. Include deployment configuration only within scope. Finish local work before requesting any remaining release authorization. Record implementation, environment verification and deployment separately. Checkpoint and stop at the agreed scope.
