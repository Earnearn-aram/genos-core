# Verify what an ingested field actually measures
- Status: starter
- When it applies: a pipeline stores a value from an external API, especially when the same quantity is available from another endpoint.
- What to do: early on, reconcile the field against a second source for the same time and place (another endpoint, raw data, the provider's docs). Check averaging window, units and timestamp convention, not only that the call succeeds. Write the meaning in the code next to the parser.
- Why: a "latest value" can turn out to be a rolling average, and everything built on it inherits the error.
