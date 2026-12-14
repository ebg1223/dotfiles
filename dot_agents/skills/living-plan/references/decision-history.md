# Decision history

Use the existing plan, PR or handoff when it provides the history needed. For an explicit trail or a separate chronology, maintain one append-only tab-separated file per effort. Reuse an existing trail at its current path. For a new local log, use `.audit/<task>.tsv` unless the project specifies a location. Keep private logs out of commits.

Run from the living-plan skill directory with an absolute log path.

```bash
scripts/log.sh "$log" "$phase" "$decision" "$why" "$evidence" "$result"
```

The helper timestamps rows and adds [the header](decision-log-template.tsv) on first use. Record consequential decisions, pivots and blockers. Point to the evidence by commit, location or run identifier. Use `open` when evidence is pending. Append a superseding row for corrections or completed checks.

Check the header and last row after writing. Redact sensitive information. If a plan also exists, cite the trail where needed without repeating each row.
