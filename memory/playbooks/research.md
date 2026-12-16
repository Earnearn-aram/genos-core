# Playbook: Research phase (Phase 0: Discover)

Trigger: at intake the work is too uncertain to plan — new technology, "can we even do this?", several unproven options, or the client asks for a PoC. Genos decides; the owner can always ask for it.

1. **Frame:** `researcher` writes the research question and success criteria (go / pivot / stop). One question to the owner if they can't be stated.
2. **Desk research:** `researcher` — sources, options, trade-offs.
3. **PoC only if evidence isn't enough — speed first:**
   - Scope it to the **single riskiest question**.
   - **Done within half a day (~4 hours).** Quick-and-dirty code on a throwaway branch is fine; synthetic or masked data only.
   - Code → `engineer`; data/statistics → `data-scientist` (rigour rules in its skill). Run them in parallel when independent.
   - Can't answer in half a day → stop, report what was learned and a narrower next question. Never extend silently.
4. **Review:** data analysis → a fresh `data-scientist` in review mode; technical feasibility → `tech-lead`.
5. **Research Brief** (`templates/research-brief.md`) to the owner's Inbox. The owner decides go / pivot / stop.
6. **Go** → continue with `memory/playbooks/kickoff.md` from Solution design. Log the decision and lessons (e.g. which PoC questions predicted success).
