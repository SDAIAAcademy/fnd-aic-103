# Reading AI Evidence: labs

Four lab pages for **FND-AIC-103 Reading AI Evidence: Benchmarks, Claims and Statistics**. Participants work in a spreadsheet; no programming and no AI model are needed. Every file is synthetic: the case organisation, Najaib Freight Company, its staff records, the vendors (Vendor A, B), the models (Model P, Q) and every number.

| Lab | Page | Files |
|---|---|---|
| 1.1 Partial credit against completed tasks (AI-off) | `D1_1_partial_credit.html` | `files/D1_1_workbook.xlsx`, `files/agent_runs.csv` |
| 1.2 Interval for a two-model accuracy gap (AI-off) | `D1_2_interval.html` | `files/D1_2_workbook.xlsx`, `files/item_scores.csv` |
| 1.3 Comparability checklist for a harness change (AI as a tutor) | `D1_3_comparability.html` | `files/D1_3_workbook.xlsx`, `files/runs_vendor.csv`, `files/runs_tracker.csv`, the two run cards, `files/comparability_checklist.md` |
| 1.4 Reconciling three adoption figures (AI as a tutor) | `D1_4_adoption.html` | `files/D1_4_workbook.xlsx`, `files/staff.csv`, `files/pilot.csv`, `files/board_paper.md`, `files/reconciliation_template.md` |

Before the day: `files/prereading.md` (60 minutes). For the brief: `files/capstone/brief_template.md` and `files/capstone/practice_claims.md`. The case in one page: `files/case_brief.md`.

Each workbook has the data on its own sheets and a `work` sheet with one labelled empty cell per quantity and a hint beside it. The labs do not depend on each other.

## For trainers and maintainers

Python 3.11 or later with [uv](https://docs.astral.sh/uv/). From this folder:

```
uv run _tools/prepare_data.py      # writes files/*.csv and the workbooks (seed 103, same bytes every run)
uv run solutions/check_all.py      # every reference number, three ways; prints PASS or the first difference
uv run _tools/slide_numbers.py     # the worked examples on the slides
```

`check_all.py` recomputes each lab's answers from the CSV files, cross-checks them with SciPy, and evaluates the solution workbooks (`solutions/*_solution.xlsx`) cell by cell with a formula engine. `solutions/answer_key.md` is for trainers; a trainee build of the course site leaves `solutions/` out. The capstone notes (how the claims are chosen and the two authenticity questions) are in the trainer pack, outside this repository.
