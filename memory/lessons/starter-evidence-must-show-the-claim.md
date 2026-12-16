# Check that the evidence shows the claim before closing a ticket
- Status: starter
- When it applies: a screenshot, report or log is offered as proof that a ticket is done.
- What to do: before moving the ticket to Done, check that the evidence contains exactly what the "done when" asks for. Common traps: a table viewer shows only the first N rows, so it can't prove a row is absent (ask for a count or a filtered query); a report generated before the PR merged cannot contain the PR's change (compare timestamps); a green run proves the job finished, not that it wrote the data. Say in one line what the evidence does and does not show.
- Why: evidence that looks right at a glance often answers a different question.
