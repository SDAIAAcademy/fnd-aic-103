---
course: "Reading AI Evidence: Benchmarks, Claims and Statistics"
code: "FND-AIC-103"
version: "2027.1.0"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-aic-103/"
---

# Reading AI Evidence: Benchmarks, Claims and Statistics

Read a benchmark score, a launch claim or an adoption figure and say what it shows, how sure it is and which test would settle it

Participants read the numbers behind AI decisions: benchmark scores, leaderboard ranks, launch claims, adoption figures and model cards. They rescore an agent run as partial credit and as finished tasks, test whether a reported gain exceeds its noise, list what changed between two runs of one benchmark, and reconcile adoption figures that range from about 20% to 90%. The day ends with an evidence brief.

- **Audience:** Beginners. Graduates, career changers and computing professionals preparing for Developer or Specialist courses, who read percentages and charts and write spreadsheet formulas but have not yet studied AI methods. No programming is needed: every lab is done in a spreadsheet.
- **Prerequisites:** Reads percentages and chart axes and writes a spreadsheet formula; no programming is required
- **Case study:** Najaib Freight Company, Strategy Office: A fictional private freight forwarder whose Strategy Office checks the evidence behind AI decisions before they reach the board: a vendor agent scored on 40 documentation tasks, a two-model gap on 400 questions, two runs of one agent benchmark, and three adoption figures with a randomised pilot. Every file is synthetic and generated with a fixed seed; people appear by role, vendors and models by label.

## Outcomes

- LO1 (Awareness): Explain what a benchmark measures and name threats to its validity, such as contamination, saturation and invalid items, given three public benchmarks and their audit notes
- LO2 (Awareness): Identify why two reported scores are not comparable: partial credit, attempts, harness, token budget or grader, given two published results on one agent benchmark
- LO3 (Applied): Compute an interval for a reported accuracy difference and decide whether it exceeds sampling noise, given per-item scores for two models and a calculation template
- LO4 (Awareness): Explain how adoption and productivity figures differ by denominator, time window and self-reported or measured effect, given three adoption statistics and one controlled study
- LO5 (Applied): Draft an evidence brief that separates what a published AI claim shows from what it asserts, using its model card, given a claim assigned on the day

## Day 1: Reading AI evidence

Four sessions with a 45-minute lab each, after 60 minutes of guided pre-reading

#### [day1#title] Reading AI evidence

*SDAIA Academy · Reading AI Evidence: Benchmarks, Claims and Statistics*

Day 1: Four sessions with a 45-minute lab each, after 60 minutes of guided pre-reading

Data & AI Foundations Track · 1 teaching day + capstone day · 4 sessions · 4 labs · FND-AIC-103

#### [day1#agenda] Reading AI evidence

*Today*

- **Session 1 · What a benchmark score counts**: Construct, items and scoring; contamination, saturation and audits; partial credit against finished tasks; 50% and 80% time horizons
- **Session 2 · A gain or sampling noise**: Sampling noise in an accuracy; the standard error; an interval for a difference; paired comparisons on shared items; ranks from pairwise votes
- **Session 3 · Same benchmark, different result**: Attempts, harness, token budget, grader, task subset and model build; the same model under a different harness; cost per completed task
- **Session 4 · Claims about use and value**: Denominators, units, question wording and time windows; self-report against randomised trials; what model and system cards leave out; the evidence brief

#### [day1#setup] A spreadsheet, the course files and your three validity notes

*Before we start*

- **A spreadsheet.** Any spreadsheet that opens .xlsx and has COUNTIFS and STDEV. Open `labs/files/D1_1_workbook.xlsx` to prove it.
- **The case.** Najaib Freight Company's Strategy Office, in `labs/files/case_brief.md`. Synthetic: roles, not people; labels, not products.
- **The pre-reading.** Your validity notes on three public benchmarks. Session 1 starts from them.

> **AI levels today.** Labs 1.1 and 1.2 and the scenario check without AI. Labs 1.3 and 1.4 with AI as a tutor. The brief may use AI to find sources, with every number traced.

### Session 1: What a benchmark score counts

#### [day1#s1] What a benchmark score counts

*Session 1*

- Name what a benchmark claims to measure and two threats to that claim, with the audit evidence for each
- Rescore an agent run as finished tasks as well as partial credit, and say which one a buyer needs
- Read a 50% and an 80% time horizon from task results grouped by human task length

#### [day1#score-is-a-claim] A benchmark score is a claim about a skill nobody can see directly

*What a benchmark is*

1. **Construct** the skill it is meant to measure: "knowledge across subjects", "fixing real code"
2. **Items** the questions or tasks that stand in for it
3. **Scoring** what counts as right: an exact answer, passing tests, a grader's rubric

> **Validity** asks whether a high score really means more of the construct. Each arrow is a place where it can break.

#### [day1#audits] Each audit found a different crack in the claim

*Your pre-reading*

| Benchmark | What the audit found |
| --- | --- |
| MMLU | An estimated 6.49% of questions contain errors; 57% of the analysed Virology questions |
| GSM8K | On a fresh look-alike set, accuracy drops of up to 8%, with several model families overfitting |
| SWE-bench | Of 1,699 tasks reviewed, 68.3% filtered as underspecified, unfairly tested or otherwise unusable |

Sources: Gema et al. 2024; Zhang et al. 2024; the SWE-bench Verified audit, 2024.

#### [day1#contamination] A test that leaked into the training data measures memory

*Contamination*

- Public benchmarks sit on the open web, with their answers
- A model trained on that text can recall items, not solve them
- **The test:** write fresh items in the same style and difficulty, and compare
- A drop on the fresh set is the size of the problem

- **What to ask a vendor.** Was the benchmark's text in the training data? Was the model also scored on items written after its training cut-off, or held privately?

#### [day1#saturation] When every model scores near the top, the benchmark stops separating them

*Saturation*

| Item | Value |
| --- | --- |
| MMMU | +18.8 |
| GPQA | +48.9 |
| SWE-bench | +67.3 |

Percentage points gained in the year after each benchmark was introduced in 2023. Source: AI Index 2025.

> **A year later:** the 2026 AI Index reports SWE-bench Verified "rose from 60% to near 100% in a single year". Near the ceiling, a gap of a point or two is mostly noise and invalid items.

#### [day1#left-out] What a benchmark leaves out is part of its validity

*Coverage*

- A benchmark covers only the language its items are written in
- ArabicMMLU has 14,575 questions in Modern Standard Arabic over 40 tasks, from school exams
- Its authors report that the top Arabic-centric model scored 62.3%
- A score in one language is not evidence for another

- **At Najaib.** Shipment documents arrive in Arabic and English. A note that quotes an English-only score says so in one line.

#### [day1#partial-vs-finished] Partial credit and finished tasks answer different questions

*Partial credit*

- **77.5%** average share of checks passed
- **35%** tasks with every check passed

One agent, one log: Najaib's sales desk tried a quoting agent on 20 rate quotes of four checks each (synthetic; computed by labs/_tools/slide_numbers.py).

> **Ask which one the decision needs.** A quote with one wrong check still goes back to a person.

#### [day1#time-horizon] A time horizon reads success against how long the task takes a person

*Time horizons*

- **50% horizon:** the task length, in human time, at which an agent succeeds half the time
- METR reported in 2025 that it had doubled about every seven months since 2019
- **80% horizon:** the same at four in five; METR finds it about five times shorter
- Same model, two horizons: which one fits the job?

| Quote length | Finished |
| --- | --- |
| under 10 min | 5 of 6 |
| 10 to 29 min | 2 of 6 |
| 30 to 60 min | 0 of 5 |
| over 60 min | 0 of 3 |

#### [day1#check-partial] Which figure should the buyer ask for?

*Checkpoint*

**Question:** A vendor reports "an average score of 0.9 on 50 tasks, each graded by 10 checks". The buyer can only use documents that pass every check. Which figure should the buyer ask for?

- A. The same average score, measured on 200 tasks
- B. The average score weighted by task length
- C. The share of tasks passing all 10 checks
- D. The median score across the 50 tasks

#### [day1#lab-1-1] Partial credit against completed tasks

Lab 1.1 · 45 min

Rescore Vendor A's 40-task agent log as finished tasks and by task length. AI-off.

[D1_1_partial_credit.html](https://sdaiaacademy.github.io/fnd-aic-103/labs/D1_1_partial_credit.html)

- [ ] Read the vendor's claim and the columns of the log (5 min)
- [ ] Compute the share of checks passed per task and its average (8 min)
- [ ] Mark the finished tasks and compute the finished rate (8 min)
- [ ] Compute the finished rate in each band of clerk minutes (10 min)
- [ ] Read off the bands that hold the 50% and the 80% horizon (6 min)
- [ ] Write the rescored claim in two sentences (8 min)
- [ ] ✱ Stretch: Weight each task by its clerk minutes: what share of the clerks' working time did the agent deliver finished?

### Session 2: A gain or sampling noise

#### [day1#s2] A gain or sampling noise

*Session 2*

- Compute the standard error and a 95% interval for an accuracy difference between two models
- Use the paired difference when both models answered the same items, and say why it is narrower
- Decide in one line whether a reported gain or a leaderboard rank exceeds its noise

#### [day1#debrief-1-1] The agent averages 81% of checks and finishes 45% of tasks

*Lab 1.1 debrief*

| Clerk minutes | Finished |
| --- | --- |
| 2 to 5 | 100% |
| 6 to 15 | 75% |
| 16 to 30 | 37.5% |
| 31 to 60 | 12.5% |
| 61 to 120 | 0% |

> **Horizons:** 50% in the 6 to 15 minute band, 80% in the 2 to 5 minute band. Weighted by clerk time, 11.3% of the work was delivered finished.

#### [day1#sampling-noise] Every accuracy carries noise from which items happened to be asked

*Sampling noise*

| Items in the test | Standard error | 95% margin |
| --- | --- | --- |
| 100 | 4.3 pts | 8.5 pts |
| 400 | 2.2 pts | 4.2 pts |
| 1,000 | 1.4 pts | 2.7 pts |

For a model that is right 75% of the time: SE = square root of p(1-p)/n. Computed by labs/_tools/slide_numbers.py.

> **Four times the items halves the noise.** A 2-point lead on 100 questions is well inside it.

#### [day1#gap-interval] Report a gap with its interval, then read the interval

*A gap between two models*

1. **1 · Gap** accuracy of B minus accuracy of A
2. **2 · Standard error** of the gap, paired when the items are shared
3. **3 · Interval** gap ± 1.96 × SE
4. **4 · Verdict** excludes zero, or not shown; and how small it could be

> **One line:** "B leads A by 3 points (95% interval -0.4 to 6.4): not shown on this test."

#### [day1#paired] When both models answer the same items, compare them item by item

*Paired comparison*

- Per item: 1 if only B is right, -1 if only A is, 0 if they agree
- The gap is the average; its SE is the SD of that column over the square root of n
- Items both get right, or both get wrong, carry no noise about the gap

| 500 shared questions | 95% interval |
| --- | --- |
| Gap, B minus A | 3.0 pts |
| Paired | -0.4 to 6.4 |
| Unpaired | -2.6 to 8.6 |

Synthetic: A right on 350, B on 365; only B right on 45, only A on 30. Computed by labs/_tools/slide_numbers.py.

#### [day1#overlap-trap] Two overlapping intervals do not prove "no difference"

*A common misreading*

- **The misreading.** Each model's accuracy has its own interval; they overlap; "so the models are the same".
- **The reading.** Build one interval for the difference itself, paired when the items are shared. Overlap of two separate intervals is not that test.

> **Not shown is not "equal".** An interval from -0.4 to 6.4 points is compatible with no gap and with a 6-point gap.

#### [day1#pairwise-votes] A rank from votes is an estimate, with its own interval

*Leaderboards built on pairwise votes*

- People compare two anonymous answers and vote; ratings come from the wins
- 52% of 400 votes is an interval from 47.1% to 56.9%: a tie is inside
- Close ranks are often ties
- Prompts are whatever voters ask: in the platform's paper, 77% of conversations were in English

- **An audit of one such leaderboard.** Undisclosed private testing let a few providers try many variants and publish the best, which biases their scores.

#### [day1#check-interval] What do you write in the note?

*Checkpoint*

**Question:** On 200 shared questions, Model B leads Model A by 2 points. The paired 95% interval for the gap is -1.5 to 5.5 points. What goes in the Strategy Office note?

- A. Not shown: the gap could be zero, or as large as 5.5
- B. Model B is better, as the measured gap is positive
- C. Model A is better, since the interval dips below zero
- D. The two models are equal, since the interval holds zero

#### [day1#lab-1-2] Interval for a two-model accuracy gap

Lab 1.2 · 45 min

A paired 95% interval for Model Q against Model P on 400 shared questions, overall and in Arabic, with a verdict. AI-off.

[D1_2_interval.html](https://sdaiaacademy.github.io/fnd-aic-103/labs/D1_2_interval.html)

- [ ] Read Vendor B's claim and the item file (5 min)
- [ ] Compute each model's accuracy and the gap (6 min)
- [ ] Compute the per-item differences and the paired standard error (10 min)
- [ ] Compute the 95% interval and write the verdict (8 min)
- [ ] Repeat on the Arabic items (10 min)
- [ ] Compare with the unpaired interval (6 min)
- [ ] ✱ Stretch: How many Arabic items would the test need for the Arabic interval to be as narrow as the overall one?

### Session 3: Same benchmark, different result

#### [day1#s3] Same benchmark, different result

*Session 3*

- List every difference between two published runs of one benchmark on a comparability checklist
- Rescore one run on the other run's rules, one difference at a time, and say what is left unexplained
- Compute the cost per completed task of each run

#### [day1#debrief-1-2] The overall gap is real but could be small; the Arabic gap is not shown

*Lab 1.2 debrief*

| Gap, Q minus P | Paired 95% interval |
| --- | --- |
| Overall, 4.0 pts (400 items) | 0.8 to 7.2 |
| Arabic, 2.0 pts (100 items) | -5.9 to 9.9 |
| Overall, unpaired | -1.8 to 9.8 |

> **Pairing changed the verdict.** The unpaired interval would have called a real gap noise. "Better in Arabic too" rests on 100 items and is not shown.

#### [day1#same-model] The same model can score 10 points apart under different settings

*Same model, different settings*

- **65%** the developer's reported score
- **55% ± 3** 16 independent runs, averaged

One model on GPQA Diamond. Epoch AI attributes the gap to "differences in evaluation settings" and notes that prompts and temperatures often go unreported. Source: Epoch AI benchmarking hub.

#### [day1#factors] Before comparing two scores, check eight things

*The comparability checklist*

| Factor | The question to ask |
| --- | --- |
| Who ran it | The developer, or an independent group? |
| Model build | The same release, or a preview? |
| Tasks counted | All of them, or a subset? Which denominator? |
| Attempts | One try, or the best of several? |
| Partial credit | Finished only, or a threshold on a partial score? |
| Grader | Tests, exact match, or a model-graded rubric? |
| Harness | Which tools, planner, retries, prompts? |
| Token budget | How much the agent may spend before it stops |

#### [day1#attempts] The best of three tries is a different number from one try

*Attempts*

| Item | Value |
| --- | --- |
| 1 attempt | 40% |
| best of 2 | 64% |
| best of 3 | 78.4% |
| best of 5 | 92.2% |

If one attempt succeeds 40% of the time and attempts are independent: 1 - 0.6 to the power k. Computed by labs/_tools/slide_numbers.py.

> **Who picks the best attempt?** In use, a clerk gets one answer and has to know if it is right.

#### [day1#budget-grader] The harness, the budget and the grader decide what "solved" means

*The bar itself*

- **Harness.** The program around the model: its tools, planner and retries. A better harness raises the score of the same model.
- **Token budget.** A smaller budget stops long tasks early and fails them.
- **Grader.** Unit tests are strict; a model-graded rubric with a threshold is often kinder, and can be wrong.

> **None of these is cheating.** Each is a choice that has to be on the run card before two scores are compared.

#### [day1#cost-per-task] Divide the cost of a run by the tasks it completed, not by the tasks it tried

*Cost per completed task*

| Run | Cost | Per completed task |
| --- | --- | --- |
| X: 3 attempts, 2.4M tokens, 48 done | SAR 28.80 | SAR 0.60 |
| Y: 1 attempt, 0.9M tokens, 36 done | SAR 10.80 | SAR 0.30 |

Synthetic, at SAR 12 per million tokens. Computed by labs/_tools/slide_numbers.py.

> **The higher score can cost twice as much per finished task.** Put both on the same line of the note.

#### [day1#one-rule] Rescore one run on the other's rules, one rule at a time

*Method*

1. **0 · Reproduce** the published number from the log
2. **1 · Attempts** keep the first try only
3. **2 · Credit** count finished only
4. **3 · Denominator** all tasks, with the excluded ones bounded

> **What is left** after the last step is what the logs cannot explain: harness, budget, grader, build. Say so.

#### [day1#check-comparability] What do you do first?

*Checkpoint*

**Question:** Run 1 reports 70% with the best of five attempts. Run 2 reports 48% with one attempt. Same model, same tasks, same grader. What do you do before comparing them?

- A. Average the two and report 59%
- B. Trust run 2, since vendors inflate scores
- C. Rerun both with a larger token budget
- D. Rescore run 1 on its first attempt only

#### [day1#lab-1-3] Comparability checklist for a harness change

Lab 1.3 · 45 min

Two published results for one model on one agent benchmark: a checklist of what changed, a rescoring and the cost per completed task. AI as a tutor.

[D1_3_comparability.html](https://sdaiaacademy.github.io/fnd-aic-103/labs/D1_3_comparability.html)

- [ ] Read the two run cards side by side (7 min)
- [ ] Fill the checklist: what differs in each factor (10 min)
- [ ] Rescore the vendor's log on the tracker's rules, one factor at a time (12 min)
- [ ] Compute the cost per completed task of each run (8 min)
- [ ] Write what the two results can and cannot say together (8 min)
- [ ] ✱ Stretch: Which differences cannot be checked from the logs? Write the three questions to send Vendor A.

### Session 4: Claims about use and value

#### [day1#s4] Claims about use and value

*Session 4*

- State for any adoption figure its unit, denominator, time window and whether it was reported or measured
- Read a randomised pilot's effect with its interval next to what participants reported
- List what a model or system card leaves out before quoting it in a brief

#### [day1#debrief-1-3] Retries and the threshold explain most of the 24 points

*Lab 1.3 debrief*

| Vendor log, rescored | Rate |
| --- | --- |
| Vendor's rules (best of 3, score of 0.8 or more) | 61.7% |
| First attempt only | 51.7% |
| And finished only | 45.0% |
| Tracker, on the same 120 tasks | 41.7% |
| Tracker, on the 30 excluded tasks | 23.3% |

> **Cost per completed task:** SAR 1.77 on the vendor's run, SAR 0.86 on the tracker's.

#### [day1#denominators] Every adoption figure is a fraction: read the bottom first

*Adoption figures*

| Item | Value |
| --- | --- |
| Organisational adoption | 88% |
| US workers using generative AI for work | 41% |
| US firms using AI in any business function | 18% |

Sources: AI Index 2026 (organisational adoption); Federal Reserve FEDS Note, 3 April 2026 (worker survey to November 2025; Census business survey, year-end 2025).

#### [day1#wording-window] When a survey changes its question, the figure changes with it

*Wording and windows*

- **about 10%** used AI in "producing goods or services" (old wording)
- **about 18%** used AI in "any of its business functions" (from November 2025)

US Census Bureau business survey, as reported by the Federal Reserve FEDS Note of 3 April 2026.

> **Four things to state:** the unit, the denominator, the time window, and whether it was reported or measured.

#### [day1#self-report] People can feel faster while a trial measures them slower

*Self-report against measurement*

- **-24%** time developers forecast before
- **-20%** time they believed after
- **+19%** time measured with AI allowed

A randomised trial of 16 experienced open-source developers on 246 tasks, early 2025. Source: Becker et al. 2025.

#### [day1#why-randomise] Without a control group, everything that changed is credited to the tool

*Controlled studies*

1. **Assign at random** half get the tool, half do not
2. **Measure both** the same outcome, from the same system
3. **Compare** the difference between groups, with its interval

> **Both groups usually improve.** A quieter month, practice, attention: the control group absorbs it, so the difference is what the tool added.

#### [day1#cards-omit] Read a card for what it leaves out as much as for what it says

*Model and system cards*

- Model cards were proposed to report intended use and evaluation across conditions and groups
- Check the card for: run settings, attempts, subsets, the grader, who ran the evaluation
- Check languages: is Arabic tested, or only mentioned?
- Check the date: which build was evaluated?

- **Silence is information.** A card that gives a score without its settings has told you the claim cannot yet be compared.

#### [day1#shows-asserts] Separate what the evidence shows from what the claim asserts

*The evidence brief*

| Part of the brief | What goes in it |
| --- | --- |
| The claim | Quoted exactly, with who made it and where |
| What it shows | The result, on which tasks, under which rules |
| What it asserts beyond that | The jump from the result to the headline |
| Uncertainty and coverage | Interval or sample size; tasks and languages left out |
| The settling test | The one test that would confirm or refute it |

#### [day1#settling-test] Name a test specific enough that someone could run it next week

*The settling test*

- **Too vague.** "More evaluation is needed." "Test it on real data."
- **Specific.** "One attempt per task on 200 of our Arabic and English documents, every check passed, against the current process, with the interval reported."

> **A good test names** the items, the rule for success, the comparison and the number of items it needs.

#### [day1#check-self-report] Which statement does the evidence support?

*Checkpoint*

**Question:** Staff at a firm say an assistant saves them 30% of their time. A randomised trial at the same firm measured a 3-point saving, with a 95% interval of -4 to 10 points. Which statement is supported?

- A. Staff save about 30%, since they know their own work
- B. The measured saving is small and may be zero; staff perceive more
- C. The trial failed, because its result disagrees with the staff survey
- D. The true saving lies between the two, at about 16%

#### [day1#lab-1-4] Reconciling three adoption figures

Lab 1.4 · 45 min

Recompute 91%, 54% and 19% from their sources, say what each counts, and set a randomised pilot against self-reports. AI as a tutor.

[D1_4_adoption.html](https://sdaiaacademy.github.io/fnd-aic-103/labs/D1_4_adoption.html)

- [ ] Read the three figures and their sources in the board paper (5 min)
- [ ] Recompute each figure from its source (12 min)
- [ ] Fill the reconciliation: unit, denominator, window, reported or measured (10 min)
- [ ] Compute the pilot's effect with its interval and set it beside the self-reported saving (12 min)
- [ ] Rewrite the board paper's sentence (6 min)
- [ ] ✱ Stretch: Propose the one adoption figure the board should track each quarter, with its denominator and window.

#### [day1#debrief-1-4] 91%, 54% and 19% count different things, and the pilot did not show a saving

*Lab 1.4 debrief*

| Figure | What it counts |
| --- | --- |
| 91% | firms that answered a tool vendor's survey and ever tried AI |
| 54% | staff who answered the pulse and said yes; 28% of all staff |
| 19% | all staff, approved assistant, a session in each of four weeks |
| Pilot | -5.0 points (95% interval -12.4 to 2.5); self-reported 27% |

#### [day1#wrap-up] Three things to keep

*Day 1 · wrap-up*

- **Ask what is counted.** Partial credit or finished tasks; which items, attempts, grader and denominator.
- **Ask how sure.** A gap comes with its interval; a rank with its ties; "not shown" is not "equal".
- **Ask what would settle it.** Name the test, its items and its rule, and the languages it must cover.

#### [day1#next] The scenario check, then your evidence brief

*Next*

- 30 minutes, without AI: eight short claims, one question each
- Then an hour for the brief, on a claim assigned to you in the room
- For the brief, not the check, you may reuse your four lab workbooks

## Capstone: Scenario check and evidence brief

The end of the day: a 30-minute scenario check without AI, then 60 minutes for the brief: the claim assigned (5), drafting (40), two written questions on the brief (10), submission and changeover (5)

#### [capstone#title] Scenario check and evidence brief

*SDAIA Academy · Reading AI Evidence: Benchmarks, Claims and Statistics*

Capstone: The end of the day: a 30-minute scenario check without AI, then 60 minutes for the brief: the claim assigned (5), drafting (40), two written questions on the brief (10), submission and changeover (5)

Data & AI Foundations Track · 1 teaching day + capstone day · FND-AIC-103

#### [capstone#agenda] The scenario check, then the evidence brief

*The end of the day*

- **Scenario check**: eight short claims, without AI, on paper
- **The evidence brief**: a claim assigned in the room, read against its card
- **Two questions and hand-in**: written answers on your own brief, then the link

#### [capstone#weights] Two parts, and two conditions to pass

*How the course is assessed*

| Part | Weight |
| --- | --- |
| Supervised AI-off scenario check on eight claims | 40% |
| Evidence brief | 60% |

> **Passing:** 70% overall and at least 50% on the scenario check.

Authenticity: the brief is started in class on a claim assigned that day, and you answer two questions on it. Certificate: completion with assessed work.

#### [capstone#scenario-rules] Eight short claims, one question each

*Scenario check · without AI*

- **What you get.** A paper with eight claims like the ones of today: a score, a gap, two runs, an adoption figure.
- **What you may use.** Paper, a pen and a basic calculator. No laptop, phone or AI tool.
- **What is asked.** The reading a careful analyst would write: what is counted, how sure, what is missing.

> **The practice page** of the course has questions of the same kind.

#### [capstone#scenario-timer] Eight claims · 25 min

*Scenario check*

Without AI. Write your name on the paper.

#### [capstone#brief-task] One page on the claim you are given, read against its card

*The evidence brief*

- Quote the claim; say what the evidence **shows**
- Name what the claim **asserts** beyond it
- What the card leaves out, and the uncertainty
- The **test** that would settle it
- Sources, and any AI assistance, disclosed

- **What you build on.** `labs/files/capstone/brief_template.md`, the card you are given, and your four lab workbooks.

> **AI-full for finding sources,** with every number traced to its original. Public material only.

#### [capstone#rubric] Five criteria, 100 points

*How the brief is marked · 60% of the course*

| Item | Value |
| --- | --- |
| Shows, kept apart from asserts | 25 |
| Comparability and scoring from the card | 20 |
| Uncertainty stated | 20 |
| The settling test, specific enough to run | 20 |
| Honest reporting, sources and AI disclosed | 15 |

#### [capstone#drafting] Drafting · 40 min

*The evidence brief*

One page, from the template.

#### [capstone#two-questions] Two written questions on your own brief

*Authenticity · without AI*

- **Question 1.** About your evidence: a line of the card, or a number you computed.
- **Question 2.** About a change: a different rule, or the size of your settling test.

#### [capstone#submit] A link to a public repository with your brief

*Hand-in · 5 min*

- A public GitHub repository holding `brief.md` and the workbook behind any number you computed
- Public material only: no file from your own organisation
- Hand in the link, with your two written answers

#### [capstone#review] What the briefs showed

*The trainer's review*

- **Strongest patterns.** What several briefs did well.
- **Common gaps.** What most briefs will fix next time.
- **One claim, two readings.** Where two briefs read the same card differently.

#### [capstone#what-next] Where to go next

*After the course*

- **FND-AIC-101 How Machine Learning Works:** the metrics behind a score, and drafting a model card yourself
- **FND-AIC-102 How Language Models Work:** tokens, sampling and the failure modes behind a model's answers
- **At work:** the next AI figure in a paper you read, checked for unit, denominator, rules and interval

#### [capstone#thanks] Thank you

*SDAIA Academy*

Reading AI Evidence: Benchmarks, Claims and Statistics
