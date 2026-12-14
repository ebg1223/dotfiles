# Matched comparison

Create one local JSON file per role. Use separate files for different configuration pairs. Put the frozen brief, checks and actual outputs in the evaluation directory. Each case ID identifies one task and repetition. The shared snapshot and brief apply to both sides. Record the actual configuration in each label, including options. Keep sensitive content out of labels and logs.

The example below is synthetic. Replace every example value with observed evidence before using a result for routing.

```json
{
  "role": "bounded implementation",
  "baseline": "example/provider-a high default",
  "candidate": "example/provider-b high default",
  "cases": [
    {
      "id": "rename-1",
      "snapshot": "example-base-sha",
      "brief": "rename/brief.md",
      "baseline": {"status":"fail","seconds":63,"evidence":"rename/a.log"},
      "candidate": {"status":"pass","seconds":79,"evidence":"rename/b.log"}
    }
  ]
}
```

From the model-eval directory run `python3 scripts/score.py /absolute/path/to/comparison.json`. The scorer reads local files only. Supply nonempty evidence files relative to the JSON file or by absolute path. Each result needs a status and evidence. Use `pass` only if all required checks passed. Use `fail` for an incorrect result or a task timeout, `unsafe` for a permission breach or lost data, and `blocked` for an unavailable trial. Record an incomplete side as blocked with the reason in its evidence file.

Elapsed `seconds` and measured `usd` are optional nonnegative numbers. Use the same accounting basis for both. Metrics cover only pairs where both sides passed and both values were measured. Each output gives the pair count. Missing amounts stay unknown. Never impute subscription cost from list prices.

The scorer counts success differences, excludes blocked pairs and lists unsafe results even when the other trial was blocked. A tie can mean both failed. Inspect the linked artifacts yourself. File presence alone cannot establish correctness or comparable conditions.
