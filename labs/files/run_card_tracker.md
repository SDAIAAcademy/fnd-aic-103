# Run card B: independent tracker (synthetic)

> "Model P: **38%** on the open freight-exceptions agent benchmark (all 150 tasks, reference harness)."

| Field | Value |
|---|---|
| Who ran it | an independent evaluation group that runs every model the same way |
| Model build | P, released build of October 2026 |
| Benchmark | open freight-exceptions agent benchmark, 150 tasks |
| Tasks run | all 150 |
| Harness | the benchmark's open reference harness: no planner, no retry tool |
| Attempts | 1 per task |
| Token budget | 50,000 tokens per task; a run that reaches it stops and fails |
| Grader | the benchmark's unit checks: pass or fail |
| Counted as resolved | every unit check passes |
| Price used for cost | SAR 9 per million tokens |
| Log | `runs_tracker.csv`: one row per task, passed (1 or 0), tokens, stopped at the budget (1 or 0) |
