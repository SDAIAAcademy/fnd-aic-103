---
course: "Reading AI Evidence: Benchmarks, Claims and Statistics"
code: "FND-AIC-103"
version: "2027.1.0"
lab: "1.4"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-aic-103/labs/D1_4_adoption.html"
---

# Lab 1.4 · Reconciling three adoption figures

Recompute 91%, 54% and 19% from their sources, say what each counts, and set a randomised pilot against self-reports. AI as a tutor.

Day 1 · Session 4: Claims about use and value

### Goal

A draft board paper quotes 91%, 54% and 19% for AI use and says a pilot "saved over a quarter of document time". By the end you can say what each figure counts, recompute each one from its source, and set the pilot's measured effect, with its interval, beside what the clerks reported.

> **AI as a tutor.** You may ask a chat assistant what a term means or how a formula works. The reconciliation table and the rewritten sentence are yours.

## What you need

- [board_paper.md](https://sdaiaacademy.github.io/fnd-aic-103/labs/files/board_paper.md): the extract and where each figure came from
- [D1_4_workbook.xlsx](https://sdaiaacademy.github.io/fnd-aic-103/labs/files/D1_4_workbook.xlsx): `staff` (1,180 staff: the pulse survey and the licence logs), `pilot` (80 clerks) and the `work` sheet
- or [staff.csv](https://sdaiaacademy.github.io/fnd-aic-103/labs/files/staff.csv) and [pilot.csv](https://sdaiaacademy.github.io/fnd-aic-103/labs/files/pilot.csv)
- [reconciliation_template.md](https://sdaiaacademy.github.io/fnd-aic-103/labs/files/reconciliation_template.md)

### Read the three figures and their sources in the board paper 5 min

For each figure, underline who was counted, out of whom, over what time, and whether someone said it or a system recorded it.

### Recompute each figure from its source 12 min

The industry figure from its counts; the pulse figure from `pulse_answered` and `pulse_used_ai_last_month`; the IT figure from `weeks_active_last_4`. Then compute two more: the pulse answers over all staff, and any session in the last 30 days from the logs, for respondents and for the rest.

### Fill the reconciliation: unit, denominator, window, reported or measured 10 min

One row per figure. If two figures differ only in their denominator, the table should show it.

### Compute the pilot's effect with its interval and set it beside the self-reported saving 12 min

For each clerk, the percent change in minutes per document (`=(D2-C2)/C2*100`). The effect is the assistant arm's average minus the control arm's. For its standard error, add s²/n for each arm, then take the square root of the sum. Then the 95% interval, and next to it the average saving the assistant arm reported.

### Rewrite the board paper's sentence 6 min

Two or three sentences that a board member can repeat without being wrong: each figure with what it counts, and the pilot as measured.

### ✱ Stretch

Propose the one adoption figure the board should track each quarter: its unit, denominator, window and source, and why that one.

## Check yourself

1. Which two of the three figures could both be true of the same staff in the same month?
2. Why might the staff who answered the pulse survey not be like the staff who did not?
3. What does the control arm tell you that the assistant arm alone cannot?
