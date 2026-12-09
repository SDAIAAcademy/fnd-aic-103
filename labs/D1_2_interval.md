---
course: "Reading AI Evidence: Benchmarks, Claims and Statistics"
code: "FND-AIC-103"
version: "2027.1.0"
lab: "1.2"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-aic-103/labs/D1_2_interval.html"
---

# Lab 1.2 · Interval for a two-model accuracy gap

A paired 95% interval for Model Q against Model P on 400 shared questions, overall and in Arabic, with a verdict. AI-off.

Day 1 · Session 2: A gain or sampling noise

### Goal

Vendor B tells the operations director that "Model Q is 4 points more accurate than Model P on your 400-question shipment-rules set, and better in Arabic too". By the end you have a 95% interval for each gap and a one-line verdict on each: larger than sampling noise, or not shown.

> **AI-off.** Spreadsheet only. The calculation template walks you through every cell.

## What you need

- [D1_2_workbook.xlsx](https://sdaiaacademy.github.io/fnd-aic-103/labs/files/D1_2_workbook.xlsx): per-item scores on the `data` sheet (1 = right, 0 = wrong) and the calculation template on the `work` sheet
- or [item_scores.csv](https://sdaiaacademy.github.io/fnd-aic-103/labs/files/item_scores.csv) in any spreadsheet

### Read Vendor B's claim and the item file 5 min

Both models answered the same 400 questions, 100 of them in Arabic. Note what the claim says about each language, and how many items each part of it rests on.

### Compute each model's accuracy and the gap 6 min

Accuracy is the average of a 0 and 1 column. The gap is Q minus P. Check that you reproduce the vendor's 4 points.

### Compute the per-item differences and the paired standard error 10 min

Fill column E with `=D2-C2`: 1 where only Q is right, -1 where only P is right, 0 where they agree. The gap is the average of this column, and its standard error is the column's standard deviation divided by the square root of the number of items.

### Compute the 95% interval and write the verdict 8 min

The interval is the gap plus and minus 1.96 standard errors. If it excludes zero, the gap is larger than sampling noise; say also how small the gap could plausibly be. Write the verdict in one line.

### Repeat on the Arabic items 10 min

Use `AVERAGEIF` for the Arabic gap. For its standard deviation, the template uses the items where the models disagree: each difference there is 1 or -1, so its square is 1. Then the interval and a verdict, as before.

### Compare with the unpaired interval 6 min

Compute the interval as if the two models had answered different sets of questions: add p(1-p)/n for P and the same for Q, then take the square root of the sum. Is it wider or narrower than the paired one, and does the verdict change?

### ✱ Stretch

How many Arabic items would the test need for the Arabic interval to be as narrow as the overall one, if the standard deviation of the differences stayed the same? (The standard error falls with the square root of n.)

## Check yourself

1. Why can the paired interval be narrower than the unpaired one on the same data?
2. Does "the interval excludes zero" mean the gap is large? What does the lower end tell you?
3. What does the width of the Arabic interval tell you about the 100 items behind it?
