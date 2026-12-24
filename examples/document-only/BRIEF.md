# Document-only example

Synthetic need: a team member must know how to hand off a small weekly status note.

R1: The note identifies the work period, completed items, unresolved items and next action. Check by inspecting the actual output.
R2: Another person can use it without running software beyond a text reader. Check that outputs/handoff.md contains the complete instructions and no script/dependency is required.

Selection: a Markdown document in a folder. A custom application adds no required behavior. A loose chat answer is less reusable because the recipient needs a stable handoff file.

Credible failure: unsupported completion claims. Mitigation: every claimed completion names the evidence; unresolved matters stay explicit. Recovery: correct the source note before sharing a replacement.

Explanation: fill the four sections, attach evidence and give the recipient the file. The recipient states the next action back. Actual human teach-back is pending; it was not simulated as a real user's answer.

Evidence: tests inspect the required sections and confirm the output is usable as plain text. This is a small fixture, not a test suite necessary for every future memo.
