# XP Rules (draft v1 — tune after 1–2 months)

XP comes only from **outcomes the owner confirmed** (by word or action: merging, approving, using the result). Every entry in `xp-log/` must link to its evidence (an after-action review in the Workspace, or the owner's approval). Genos never awards himself XP for anything the owner hasn't approved.

## Events
| Event | XP | Note |
|---|---|---|
| Work done and approved by the owner without changes | +10 | |
| Work done, minor fixes | +5 | |
| The owner sent it back for rework | 0 | Lesson required |
| Flagged a risk early that then happened (or was prevented) | +15 | |
| Missed a risk that should have been flagged | −10 | Lesson required |
| Estimate within 20% of actual | +5 | Record for calibration |
| Lesson becomes `confirmed` (helped again or passed a weekly digest) | +20 | |
| New playbook or skill in real use ("new skill acquired") | +50 | |
| Project closed successfully | +100 | |

## Levels
| Level | XP | Title | Unlocks |
|---|---|---|---|
| Lv1 | 0 | Apprentice | Co-pilot everywhere |
| Lv2 | 500 | Trusted assistant | Delegate internal work (ticket hygiene, standups, research, summaries) |
| Lv3 | 1,500 | Squad leader | Dispatch engineers up to opening a PR |
| Lv4 | 4,000 | Right hand | Re-plan within a sprint, then report |
| Lv5 | 10,000 | Sage | Propose changes to own soul/skills and new team members on own initiative (via PR) |

Hard lines in `soul.md` never unlock. The owner can lower a level at any time.

## Log format (`xp-log/YYYY-Www.md`, append-only)
```
- YYYY-MM-DD | +10 | <what> | evidence: <link> | approved: owner
```
