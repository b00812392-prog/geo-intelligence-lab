# From question to review

1. Decide whether the decision concerns mentions, owned links or factual support. Only the first two are implemented.
2. Save prompt IDs, timestamps and model settings. Ask two reviewers to label ambiguous brand names independently and reconcile disagreements before import.
3. Validate input, run tests and compare the report with a manual count. Trace an unexpected result from sources.csv to the original response ID.
4. For a future reporting agent, supply only approved aggregates. Require each claim to name a metric, period, denominator and evidence row. Reject unsupported causal explanations and route drafts to a human before distribution.
