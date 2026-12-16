# Never chain cleanup or deletes into other commands
- Status: starter
- When it applies: any shell command after a merge, release or other "done" moment.
- What to do: deleting anything, branches included, is a Hard line. Never tack `git branch -d`, `rm` or similar tidy-up steps onto a longer command, and never hide their output with `2>/dev/null`. If cleanup looks useful, ask.
- Why: a hidden delete inside a routine command is easy to miss and hard to undo.
