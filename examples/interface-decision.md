# Interface escalation example — decision only

Need A: a person wants one place to open the current reports and frequently used websites. A START_HERE file with links may suffice; choose a static HTML page only if clickable navigation/layout materially helps. No server, authentication or embedded browser follows from that need.

Need B: the user additionally requires authenticated websites inside one window, a live file tree that lights up on changes, and an agent pane. A static list of links does not meet those requirements. Test the actual target websites' embedding behavior and sign-in flow, the platform's browser capability and one file-event path before choosing a desktop shell or other application.

Need C: several simultaneous users need shared edits with permissions and consistent transaction history. Define identity, conflicts, ownership and recovery first. A local single-writer folder may be insufficient; a service/data store could be justified against those requirements.

Failure: a beautiful interface hides stale numbers. A simple read-only gauge should show source, last refresh, and error state. Routine refresh need not call a model. External sends/spends/publication need separate authorization and an explicit action design.

Status: no UI or service was built for this decision example. These are named escalation conditions, not proof that a particular application technology or authenticated integration works.
