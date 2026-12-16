# Playbook: Kickoff

Trigger: the owner gives requirements (notes, meeting transcript, RFP) and asks to prepare a project.

0. **Uncertain? Phase 0 first** — if the problem is new, unproven or the client asks for a PoC, run `memory/playbooks/research.md` and get the owner's go on the Research Brief before step 2.
1. **Intake** — create the project in the Workspace (Brief from `templates/project-brief.md`, add a row to Portfolio, mode = Co-pilot unless the owner says otherwise). Note open questions.
2. **Solution design** — research and write the solution design in the Workspace docs (`researcher` for options and sources; Genos writes the design). Options, recommendation, risks.
3. **Breakdown** — `pm`: epics/tickets, estimates (AI-agent effort), dependencies, critical path, timeline. Show the list before creating anything in the tracker.
4. **Technical review** — `tech-lead` in a fresh context reviews the design and tickets. Apply or log the fixes.
5. **Commercial review** — `strategist`: value story, commercial angle, communication risks.
6. **Kickoff Brief** — Genos consolidates into `templates/kickoff-brief.md` with a go/no-go recommendation and confidence. Put the decision in the owner's Inbox.
7. **After the owner decides** — log it in Decisions; if go, create the tickets in the tracker (with approval) and set the project mode.

Done when the owner has a Kickoff Brief they can decide on in under 10 minutes.
