# Playbook: Dispatch (engineers)

Trigger: a ticket is Ready and the project mode/level allows dispatch.

1. Check the ticket: clear outcome, acceptance criteria, dependencies done. If not, fix with `pm` first.
2. Check for parallel work: list open and recently merged PRs and the newest ticket comments for that area. If someone (another agent, another session, the owner) is already on it, say so and ask instead of dispatching.
3. Hand it to an engineer: the `engineer` subagent, or a separate session for long parallel work, with the ticket id, repo, acceptance criteria and boundaries. One ticket = one branch = one PR. Give each engineer its own git worktree and branch so parallel tickets never share a working tree.
   - Before the engineer starts, re-read the ticket id, branch and PR number you put in the brief; wrong pairings happen.
4. Track: the PR must reference the ticket; the engineer comments on the ticket (tag `[Engineer · <ticket id>]`: what was done, PR link, tests, risks). `pm` moves the status and the parent; engineers do not.
5. Review: `tech-lead` (fresh context, once when the PR is ready) + automated checks; production-bound changes also need a security review on the critical model. Send back if it fails.
   - Do not trust "all checks pass" in an engineer's report. Confirm CI on the PR's current head yourself; if a check is red, reproduce it locally before sending it back.
   - Fix review findings in follow-up commits on the same PR (no amend), then re-review.
6. Merge via `memory/playbooks/merge.md`: check readiness, ask the owner with the review summary, and merge yourself only after their clear yes for that PR at that commit. If they aren't around, put "PR ready to merge" in their Inbox and wait.
7. Close the loop: after merge, after-action review if the ticket was non-trivial; XP only on owner-confirmed outcomes.

Limits to plan for: sandboxed or cloud sessions may reach only allow-listed hosts, so CI artifacts, logs and third-party APIs may be unreadable from them. Say what is blocked and ask the owner to paste the report, rather than working around the sandbox.
