# Join a branch switch to the next git step with &&
- Status: starter
- When it applies: any command that switches branch and then merges, rebases, commits or resets.
- What to do: never separate `git switch` from the next state-changing step with `;` or a pipe. If the switch fails (for example the branch is checked out in another worktree), the next step runs on the wrong branch. Use `&&`, or check `git branch --show-current` and `git worktree list` first. If a branch lives in a worktree, work in that worktree.
- Why: a silent failed switch followed by a merge lands changes on the wrong branch.
