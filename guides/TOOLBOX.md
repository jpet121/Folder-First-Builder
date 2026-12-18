# Choose tools by stage

Use this map and the relevant practice section only. Open the sources for attribution or version checks. Inspect actual availability. Read and apply applicable installed skills under their own rules. Record purpose, version/path and evidence. Label borrowed practices. Optional gaps permit substitutes. Report missing mandatory capabilities as blockers. No third-party implementation is bundled.

| Systems-engineering activity | Candidate capability / skill | Evidence of useful application |
| --- | --- | --- |
| Requirements intake and review | Focused clarification; Pocock domain-modeling when terms are ambiguous; available requirements/spec skill | Original IDs retained; consequential gaps/conflicts resolved; acceptance examples mapped |
| Alternatives and technical design | Pocock codebase-design; applicable Pstack architecture practice; an empirical prototype when needed | Justified form/stack; simple interfaces/data contracts; recorded probe result where uncertainty mattered |
| Human-first UI design/prototype | Applicable UI/design/accessibility capability; actual project reference passages; a prototype skill only when its method fits the design question | Required tasks mapped to screens/states, visual guidance, a runnable prototype and observed interaction/recovery checks |
| Requirements/UI reconciliation and prebuild repair | BASELINE.md plus selected real module validators and relevant review capability | One coherent contract, preserved IDs/meaning, findings/dispositions and an actionable dependency plan |
| Behavioral implementation | Applicable Pocock tdd or Osmani test-driven-development skill | A meaningful behavior check and working increment; actual observed result, not a test-shaped restatement of the code |
| Reproducible defect | Pocock diagnosing-bugs or an available equivalent | Reproduction, observations, root cause, correction and affected recheck |
| Integration and verification | Applicable platform/browser/artifact skills; Pstack Prove It Works and Sequence Verifiable Units practices | Actual journey/output/integration evidence, with mocks and environment limits labelled |
| Review and validation | Pocock code-review for its applicable change scope; available Osmani code/UI/accessibility/performance skills as needed | Findings tied to requirements, fixes, rerun evidence and distinct user validation status |
| Release and handoff | Relevant packaging/deployment skill when deployment is in scope | Usable result, actual run/setup/recovery instructions and authorized release evidence |

## Define and clarify

Matt Pocock: focused questions, explicit domain language, and decision records help expose assumptions. Use domain modeling when terminology causes mistakes; use a grilling interview only when requested or when its actual trigger applies. For a small clear request, write a few requirements rather than forcing a long interrogation.

## Select and design

Pocock's codebase-design ideas help choose a simple interface around meaningful behavior when code exists. Pstack's architectural emphasis encourages depth before volume. First compare no-code and existing-tool options. A paper specification and a throwaway probe serve different purposes; prototype only to settle a real uncertainty.

## Build and diagnose

Use Pocock's diagnosis loop for a real failure: reproduce, observe, isolate the cause, change and recheck. Use test-driven work when behavioral code changes warrant it. Use Addy Osmani's staged development ideas when building software; do not impose a software release pipeline on a prose document.

## Verify and simplify

Lauren Tan's Pstack principles: check the actual artifact; divide large changes into verifiable units; measure what a reported number really represents. Rephrase and adapt these principles to the task. Do not automatically inherit Pstack's model panels, worker counts, slash commands or Cursor-specific features.

Addy Osmani's review/simplification practices apply when code is present. Accessibility checks apply when people use a UI or document; performance measurement applies to a real performance requirement. A successful compile or a clean link checker alone does not establish useful behavior.

## Artifact capabilities

Use available document, PDF and spreadsheet skills for their real file types. A spreadsheet job need not become an app. A connector is relevant only when the required service data/action is needed and authorized. Static HTML works for a simple local hub; protected embedding, authenticated data fetches and live event streams may require a different design.

For UI work follow UI.md: task/acceptance mapping before visual style, relevant reference use and actual interaction checks. If the user supplies a formal requirements/design/reconciliation module, read that selected contract and run its designated validators. WORKFLOW.md explains optional external inputs. A schema check, UI behavior check and product acceptance check prove different things.

## Tokens and delegation

An optional source-navigation or usage tool can help with exact reads, honest accounting and handoffs; no specific extension is required. Do not mistake extracted snippets for complete evidence. Independent workers are a cost/coordination choice, not the default. No skill mentioned here authorizes a paid worker, message to another person or external publication by itself.

## Primary sources, checked 8 December 2026

- Matt Pocock: https://github.com/mattpocock/skills
- Lauren Tan / poteto, Pstack: https://github.com/cursor/plugins/tree/main/pstack
- Pstack actual-artifact principle: https://github.com/cursor/plugins/blob/main/pstack/skills/principle-prove-it-works/SKILL.md
- Pstack bounded verification: https://github.com/cursor/plugins/blob/main/pstack/skills/principle-sequence-verifiable-units/SKILL.md
- Addy Osmani: https://github.com/addyosmani/agent-skills
- NASA's verification/validation distinction: https://www.nasa.gov/reference/2-0-fundamentals-of-systems-engineering/
