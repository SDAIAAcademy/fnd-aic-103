---
course: "Reading AI Evidence: Benchmarks, Claims and Statistics"
code: "FND-AIC-103"
version: "2027.1.0"
lab: "1.1"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-aic-103/labs/D1_1_partial_credit.html"
---

# Lab 1.1 · Partial credit against completed tasks

Rescore Vendor A's 40-task agent log as finished tasks and by task length. AI-off.

Day 1 · Session 1: What a benchmark score counts

### Goal

Vendor A tells Najaib's procurement lead that its document agent "scores 81% on your own task suite". By the end you can say what that 81% counts, how many documents the agent actually finished, and up to what length of task it finishes most of them.

> **AI-off.** Work this lab with the spreadsheet only: no chat assistant, no AI feature of the spreadsheet. The point is to see the numbers move under your own formulas.

## What you need

- [D1_1_workbook.xlsx](https://sdaiaacademy.github.io/fnd-aic-103/labs/files/D1_1_workbook.xlsx): the log on the `data` sheet and a `work` sheet with one labelled cell per quantity
- or the raw log, [agent_runs.csv](https://sdaiaacademy.github.io/fnd-aic-103/labs/files/agent_runs.csv), in any spreadsheet
- the case in one page: [case_brief.md](https://sdaiaacademy.github.io/fnd-aic-103/labs/files/case_brief.md)

### Read the vendor's claim and the columns of the log 5 min

The log has one row per task: `clerk_minutes` is how long an experienced Najaib clerk takes to do the task by hand; each task has five checks (fields filled, totals right, codes valid and so on), and `checks_passed` says how many the agent's document passed. Write down, before computing anything, what you think "81%" is a percentage of.

### Compute the share of checks passed per task and its average 8 min

Fill a column with `checks_passed / checks_total` for every task, then average it in the `work` sheet. Compare your average with the vendor's figure.

### Mark the finished tasks and compute the finished rate 8 min

A document a clerk must still correct is not finished. Fill a column with 1 when every check passed and 0 otherwise (`=IF(E2=D2,1,0)`), then compute the share of finished tasks.

### Compute the finished rate in each band of clerk minutes 10 min

Use five bands: 2 to 5, 6 to 15, 16 to 30, 31 to 60 and 61 to 120 minutes. For each, count the tasks and the finished tasks with `COUNTIFS`, and divide.

| Band (clerk minutes) | Finished rate |
| --- | --- |
| 2 to 5 |  |
| 6 to 15 |  |
| 16 to 30 |  |
| 31 to 60 |  |
| 61 to 120 |  |

### Read off the bands that hold the 50% and the 80% horizon 6 min

The 50% time horizon is the task length at which the agent finishes half the tasks; the 80% horizon, four in five. With five bands you cannot read an exact number: name the longest band whose rate is at or above 50%, and the same for 80%.

### Write the rescored claim in two sentences 8 min

Rewrite the vendor's sentence so that a buyer reads what the agent finishes, on which tasks, and what the 81% does and does not mean. Keep the vendor's number and yours apart, and label each.

### ✱ Stretch

Weight each task by its clerk minutes: what share of the clerks' working time did the agent deliver as finished documents? Why is it lower than the finished rate?

## Check yourself

1. Does your average share of checks reproduce the vendor's figure? If not, which column did you divide?
2. Which number would a clerk who must still fix every unfinished document care about?
3. Why does a horizon need tasks grouped by length, and not one overall rate?
