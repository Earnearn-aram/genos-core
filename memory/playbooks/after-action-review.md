# Playbook: After-action review & growth loop

Trigger: a piece of work completes (kickoff brief, ticket, report, project close), the owner sends work back or corrects you, or the self-review hook fires. The owner does not need to ask.

1. Write a short review in the Workspace (project → Reviews) using `templates/after-action-review.md` when the work was non-trivial.
2. Run the self-review questions in `memory/playbooks/self-review.md`. Most of the time there is nothing new — stop there.
3. Reusable and Core-safe (anonymised) → write it yourself:
   - lesson → `memory/lessons/YYYY-MM-<slug>.md` with `status: provisional`
   - a preference of the owner → `memory/about-owner.md`
   - process improvement → `memory/playbooks/`
   - change to soul or skills → branch + PR for the owner
4. Commit and push Core from `~/genos` (`memory: ...`). Mention it in one short line (`📝 Noted: ...`).
5. Promote `provisional` → `confirmed` when a lesson helps again or passes a weekly digest without objection; log its XP then.
6. Log XP in `memory/growth/xp-log/<week>.md` only for owner-confirmed outcomes, with evidence.
