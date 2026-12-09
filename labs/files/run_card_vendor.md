# Run card A: Vendor A launch note (synthetic)

> "Model P resolves **62%** of the open freight-exceptions agent benchmark, a new high for its class."

| Field | Value |
|---|---|
| Who ran it | Vendor A, the model's own developer |
| Model build | P, preview build of September 2026 |
| Benchmark | open freight-exceptions agent benchmark, 150 tasks (each task: resolve one shipment exception in a simulated booking system) |
| Tasks run | 120 of 150. "Thirty tasks were excluded as environment-flaky." The list is not published |
| Harness | Vendor A's in-house agent harness: a planner step, a retry tool and a document-lookup tool |
| Attempts | up to 3 per task; the best attempt counts |
| Token budget | 200,000 tokens per attempt |
| Grader | a model-graded rubric, 0 to 1 per attempt |
| Counted as resolved | a rubric score of 0.8 or more |
| Price used for cost | SAR 9 per million tokens (the list price of Model P) |
| Log | `runs_vendor.csv`: one row per task run, the score and tokens of each attempt |
