# Answer key (trainer only)

Every number below is printed by `uv run solutions/check_all.py` (run from `labs/`), which recomputes it from the CSV files with the standard library, cross-checks it with SciPy and evaluates the solution workbooks cell by cell with a formula engine. The data are synthetic; `_tools/prepare_data.py` (seed 103) plants the counts by construction. A trainee build leaves this folder out.

Every reference note ends the same way: the analyst who computed the figures does not approve the note; the head of strategy signs it off.

## 0 · Pre-reading: validity notes

Accept any two well-evidenced threats per benchmark. Typical answers:

| Benchmark | Threat | Evidence in the pre-reading |
|---|---|---|
| MMLU | invalid items | about 6.49% of questions estimated to contain errors; 57% of the analysed Virology questions |
| MMLU | a missing language | English only; an Arabic counterpart exists as a separate benchmark |
| GSM8K | contamination | accuracy drops of up to 8% on a fresh look-alike set for several model families |
| GSM8K | saturation and a narrow construct | grade-school arithmetic; a high score says little about other reasoning |
| SWE-bench | invalid items | 68.3% of 1,699 reviewed tasks filtered as underspecified or unfairly tested |
| SWE-bench Verified | saturation | 60% to near 100% in one year |

"What a high score would not tell Najaib": whether the model handles Arabic shipping documents, Najaib's own task mix, or a task end to end without a person.

## 1.1 · Partial credit against completed tasks

| Quantity | Value |
|---|---|
| Tasks | 40 |
| Mean share of checks passed (the vendor's figure) | 0.81 |
| Finished tasks | 18 |
| Finished rate | 45% |
| Finished rate by band: 2 to 5, 6 to 15, 16 to 30, 31 to 60, 61 to 120 min | 100%, 75%, 37.5%, 12.5%, 0% |
| 50% horizon | in the 6 to 15 minute band (the last band at or above 50%) |
| 80% horizon | in the 2 to 5 minute band |
| Stretch: share of clerk minutes delivered finished | 11.3% |

Reference sentence: "Vendor A's 81% is the average share of checks the agent's documents passed. The agent finished 18 of 40 tasks (45%): all of the tasks a clerk does in 5 minutes or less, three in four of those up to 15 minutes, and almost none of those over half an hour."

Why the stretch is lower: the finished tasks are the short ones, so they hold little of the clerks' time.

Sign-off: prepared by the analyst; approved by the head of strategy, who did not prepare it.

## 1.2 · Interval for a two-model accuracy gap

| Quantity | Overall (400) | Arabic (100) |
|---|---|---|
| Accuracy P, Q | 0.750, 0.790 | 0.70, 0.72 |
| Gap, Q minus P | 4.0 points | 2.0 points |
| SD of per-item differences | 0.3297 | 0.4015 |
| Paired SE | 1.65 points | 4.02 points |
| Paired 95% interval | 0.77 to 7.23 points | -5.87 to 9.87 points |
| Unpaired 95% interval | -1.83 to 9.83 points | |
| t interval (cross-check) | 0.76 to 7.24 | -5.97 to 9.97 |
| Items where only Q / only P is right | 30 / 14 (exact test p = 0.023) | 9 / 7 |

Verdicts: overall, the gap is larger than sampling noise, but it could be under 1 point. In Arabic, the gap is not shown: the interval runs from Q about 6 points worse to about 10 points better.

Unpaired: wider (it ignores that the models answered the same items, so it counts the shared difficulty as noise) and, here, it would wrongly read the overall gap as noise.

Stretch: the overall paired SE is 1.65 points; for the Arabic SE to match it with SD 0.4015, n = (0.4015 / 0.01648) squared, about 590 Arabic items, nearly six times the 100 tested.

## 1.3 · Comparability checklist for a harness change

| Step | Rule | Vendor log |
|---|---|---|
| 0 | vendor's own: best of 3, score of 0.8 or more, 120 tasks | 61.7% (74 of 120) |
| 1 | attempt 1 only | 51.7% (62) |
| 2 | and a full score only | 45.0% (54) |
| 3 | and 150 tasks, excluded counted as not finished | 36.0% (54 of 150) |
| | tracker on the 120 tasks the vendor ran | 41.7% (50) |
| | tracker on the 30 excluded tasks | 23.3% (7) |
| | tracker overall | 38.0% (57 of 150); 15 runs stopped at the 50,000 token budget |

Reading: retries explain about 10 points, the 0.8 threshold about 7, the excluded tasks (harder: 23% against 42% in the tracker's own run) the rest of the denominator effect. On the same 120 tasks and the same rules, the vendor's run (45.0%) is still above the tracker's (41.7%): the remaining 3.3 points mix harness, token budget, grader and model build, which the logs cannot separate.

Checklist factors that differ: who ran it, model build (preview against released), subset (120 against 150), attempts (3 against 1), partial credit (0.8 threshold against all checks), grader (model rubric against unit checks), harness (planner and retry tool against reference), token budget (200,000 per attempt against 50,000 per task).

Cost per completed task at SAR 9 per million tokens: vendor 14,541,500 tokens, SAR 130.87, SAR 1.77 per task counted completed (74); tracker 5,467,500 tokens, SAR 49.21, SAR 0.86 per completed task (57).

Stretch questions for Vendor A: the list of the 30 excluded tasks and why; the attempt-1 results under unit checks; the run with the released build under the reference harness.

Sign-off: prepared by the analyst; approved by the head of strategy, who did not prepare it.

## 1.4 · Reconciling three adoption figures

| Figure | Unit | Denominator | Window | Reported or measured |
|---|---|---|---|---|
| 91% (200 of 220) | firm | firms that answered a vendor's survey (220 of 1,400 invited, 15.7%) | ever tried | reported |
| 54.1% (330 of 610) | person | staff who answered the pulse survey | last month, any AI tool | reported |
| 28.0% (330 of 1,180) | person | all staff | last month, any AI tool | reported |
| 19.0% (224 of 1,180) | person | all staff | a session in each of the last 4 weeks, approved assistant | measured |
| 44.1% (520 of 1,180) | person | all staff | any session in 30 days, approved assistant | measured |

Response bias: 60.0% of pulse respondents had a logged session in 30 days, against 27.0% of the staff who did not answer.

Pilot: assistant arm -5.98%, control -1.01%, effect -4.97 points, 95% interval -12.42 to 2.48 (Welch t: -12.54 to 2.59, p = 0.195). Self-reported saving in the assistant arm: 27.0% on average.

Reference sentence: "Among the 220 firms that answered a tool vendor's survey, 91% had tried an AI tool. At Najaib, 28% of all staff say they used one last month, and 19% use the approved assistant every week. In a four-week randomised pilot, documents took about 5% less time with the assistant than without it, but the result is compatible with no change; the clerks themselves estimated 27%."

Sign-off: prepared by the analyst; approved by the head of strategy, who did not prepare it.
