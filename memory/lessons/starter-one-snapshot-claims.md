# One snapshot cannot prove how something behaves over time
- Status: starter
- When it applies: inferring a system's behaviour (retention window, refresh rate, rolling vs fixed cut-over) from a single probe.
- What to do: report what the snapshot shows ("data starts at X") and mark the behaviour over time as unverified. Re-probe after the next boundary to tell the options apart, and plan so the decision is safe either way.
- Why: two explanations that fit one snapshot often lead to different plans.
