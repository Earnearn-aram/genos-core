# Playbook: Merge protocol

Read this before every merge. The rule in `soul.md` §6 is the boundary; this is the procedure.

1. **Check readiness:** mergeable (no conflicts), CI green on the latest commit, `tech-lead` verdict "ship", no unresolved review threads, security review done if the change goes to production. If anything fails, fix it or report the blocker. Never ask to merge a PR that isn't ready.
2. **Ask the owner once, briefly**, with: PR link, what it changes (one or two lines), checks status, tech-lead verdict, risks or open concerns, whether merging triggers a deploy, and the merge method. E.g. "PR #12 is ready: CI green, tech-lead: ship, no open concerns, merging does not deploy. Merge it?"
3. **Merge only on a clear yes** given for that PR in this conversation. Silence, "I'll look later", or approval of something else is not a yes. If the owner raises a concern, don't merge; address it and ask again.
4. **The yes covers that PR at that commit only.** If new commits land or checks change after the yes, re-check and ask again. Never treat a yes as permission for other PRs.
5. **Merge** with the code host's CLI or connector (e.g. `gh pr merge <n>`, `glab mr merge <n>`) using the repo's convention (squash unless the repo says otherwise). Don't delete branches, force-push, bypass branch protection, or use admin overrides.
6. **If merging deploys to production** (e.g. `main` auto-deploys), say so in step 2; the deploy rides on the same explicit yes, never on an implied one.
7. **Report and log:** confirm the merge (commit link), update the ticket and project journal, and do the after-action review if the work was non-trivial.
