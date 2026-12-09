---
course: "Reading AI Evidence: Benchmarks, Claims and Statistics"
code: "FND-AIC-103"
version: "2027.1.0"
lab: "1.3"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-aic-103/labs/D1_3_comparability.html"
---

# Lab 1.3 · Comparability checklist for a harness change

Two published results for one model on one agent benchmark: a checklist of what changed, a rescoring and the cost per completed task. AI as a tutor.

Day 1 · Session 3: Same benchmark, different result

### Goal

Vendor A's launch note gives Model P 62% on an open agent benchmark; an independent tracker gives the same model 38%. By the end you have a completed comparability checklist, a rescoring that shows how much of the gap each difference explains, and the cost per completed task of each run.

> **AI as a tutor.** You may ask a chat assistant to explain a term or a formula. Do not paste the logs into it and do not let it fill the checklist: the checklist is your evidence for this outcome. The files are synthetic and public.

## What you need

- [run_card_vendor.md](https://sdaiaacademy.github.io/fnd-aic-103/labs/files/run_card_vendor.md) and [run_card_tracker.md](https://sdaiaacademy.github.io/fnd-aic-103/labs/files/run_card_tracker.md)
- [D1_3_workbook.xlsx](https://sdaiaacademy.github.io/fnd-aic-103/labs/files/D1_3_workbook.xlsx): the two logs on the `vendor` and `tracker` sheets, and the `work` sheet
- or [runs_vendor.csv](https://sdaiaacademy.github.io/fnd-aic-103/labs/files/runs_vendor.csv) and [runs_tracker.csv](https://sdaiaacademy.github.io/fnd-aic-103/labs/files/runs_tracker.csv)
- [comparability_checklist.md](https://sdaiaacademy.github.io/fnd-aic-103/labs/files/comparability_checklist.md)

### Read the two run cards side by side 7 min

Same model, same benchmark, two numbers. Mark every line where the cards differ.

### Fill the checklist: what differs in each factor 10 min

For each factor of the checklist write what each run did, whether it pushes the vendor's number up or down, and whether the logs let you measure it.

### Rescore the vendor's log on the tracker's rules, one factor at a time 12 min

Start from the vendor's rule and reproduce 62%. Then change one rule at a time: attempt 1 only; then a score of 1.0 instead of 0.8; then 150 tasks as the denominator. Write the rate after each change. Then compare the tracker's own result on the 120 tasks the vendor ran and on the 30 it excluded.

### Compute the cost per completed task of each run 8 min

Total tokens times the price per million tokens, divided by the tasks each run counts as completed. Both cards use the same price.

### Write what the two results can and cannot say together 8 min

Three sentences for the head of strategy: what the rescoring explains, what is left, and which of the two numbers fits Najaib's use, where a clerk gets one attempt and a document must pass every check.

### ✱ Stretch

Which differences cannot be checked from the logs at all? Write the three questions you would send Vendor A.

## Check yourself

1. Which single change to the vendor's rules moved its number most?
2. Why can you not simply count the 30 excluded tasks as failures, nor ignore them?
3. Why is the cost per completed task, not the cost per attempt, the figure a buyer compares?
