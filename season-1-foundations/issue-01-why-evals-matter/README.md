# Issue #1 — Why "it looks good" is not an eval

**Season 1 · Level 0 → 1 · [Read the full issue](https://evalbyray.substack.com)**

---

## The Build

A minimal eval harness demonstrating the gap between vibe-checking and 
structured evaluation. Run it yourself:

```bash
# Run the demo — see the failure mode live
uv run python eval_harness_v1.py

# Run the tests (19 passing)
uv run --with pytest pytest tests/ -v
```

The key demo: `vibe_check` gives 100% pass rate on an LLM that's wrong every 
single time. `exact_match` reveals the truth.

---

## // the challenge

**Tier 1 — Replicate (~30 mins)**  
Add a fourth metric: `fuzzy_match(response, expected, threshold=0.8)` using 
string similarity (try `difflib.SequenceMatcher`). Write tests first.

**Tier 2 — Extend (~60 mins)**  
Add an `EvalSuite` class that runs multiple metrics on the same cases and 
returns a report showing pass rates per metric side by side. Include a 
`worst_cases()` method that returns cases where all metrics failed.

**Tier 3 — Boss Mode (~90+ mins)**  
Replace the mock LLM with a real one (OpenAI or Anthropic API). Build an 
eval harness that runs 20 factual Q&A cases, compares `vibe_check` vs 
`exact_match` vs `contains_keywords`, and exports results as a CSV with 
pass/fail per metric per case. Show the divergence graph between vibe 
check pass rate and exact match pass rate as N increases.

→ [Submit your solution](../../../issues/new?template=challenge-submission.md)
