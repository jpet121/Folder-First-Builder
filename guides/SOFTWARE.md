# Deliver maintained software

1. Allocate each requirement and child case to a mechanism, owner and observable check.
   Map users, data flows, normal and failure paths, integrations, platforms, offline needs, access, accessibility and performance.
2. Use [tool selection](TOOLBOX.md). Check available runtimes, packages, browsers and services.
   Verify changing interfaces against current documentation. Probe uncertain dependencies before committing.
3. Define data shapes, storage, configuration, commands, errors and interface contracts. Justify stack choices against simpler alternatives.
   Address identity, permissions, secrets, validation, concurrent writes, retries, backup and recovery where needed.
   For screens use [interaction design](UI.md). For headless work describe the actual operator interface.
4. Before implementation, complete [baseline review](BASELINE.md). Apply [selected project policies](WORKFLOW.md).
   Return material changes to the owner and update affected cases.
5. Build one real journey through the layers. Reuse a viable working slice.
   Finish each integration, setting, control and failure path. Replace simulations where actual effects are required.
   Diagnose defects from a reproduction. Preserve user work on retries.
6. Exercise the delivered entry point. Inspect real outputs, malformed inputs, guards, repeat runs and recovery.
   Test real services within authority. Identify mocks. Measure relevant accessibility, security and performance requirements.
   Repeat applicable UI journeys against the product. Record missing target or integration evidence.
7. Review the actual change against the sources. Record reviewer, methods, risks, findings and repairs.
   Simplify, retest and update the requirement map. Keep user validation separate.

Provide setup, configuration, dependency versions, sample input and output, run, stop, maintenance and recovery steps.
Test authorized setup. Keep credentials external. Record implementation, integration, deployment and validation separately.
Include deployment only within scope. Save enough local instructions to continue without this chat.
