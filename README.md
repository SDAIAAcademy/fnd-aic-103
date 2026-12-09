<!-- academy:title -->
# Reading AI Evidence: Benchmarks, Claims and Statistics

قراءة أدلة الذكاء الاصطناعي: الاختبارات المرجعية والادعاءات والإحصاءات

Data & AI Foundations Track · SDAIA Academy · FND-AIC-103 · Level 100

Read a benchmark score, a launch claim or an adoption figure and say what it shows, how sure it is and which test would settle it

Participants read the numbers behind AI decisions: benchmark scores, leaderboard ranks, launch claims, adoption figures and model cards. They rescore an agent run as partial credit and as finished tasks, test whether a reported gain exceeds its noise, list what changed between two runs of one benchmark, and reconcile adoption figures that range from about 20% to 90%. The day ends with an evidence brief.

**Format:** Workshop: one day with labs and short guided pre-reading

**Course page:** https://sdaiaacademy.github.io/fnd-aic-103/
<!-- /academy:title -->

## Outcomes

| | Outcomes | Level | Evidence |
|---|---|---|---|
| LO1 | Explain what a benchmark measures and name threats to its validity, such as contamination, saturation and invalid items, given three public benchmarks and their audit notes | Awareness | a validity note per benchmark naming two threats |
| LO2 | Identify why two reported scores are not comparable: partial credit, attempts, harness, token budget or grader, given two published results on one agent benchmark | Awareness | a completed comparability checklist |
| LO3 | Compute an interval for a reported accuracy difference and decide whether it exceeds sampling noise, given per-item scores for two models and a calculation template | Applied | the interval with a one-line verdict |
| LO4 | Explain how adoption and productivity figures differ by denominator, time window and self-reported or measured effect, given three adoption statistics and one controlled study | Awareness | a reconciliation stating what each figure counts |
| LO5 | Draft an evidence brief that separates what a published AI claim shows from what it asserts, using its model card, given a claim assigned on the day | Applied | a one-page brief naming the test that would settle the claim |

<!-- academy:units -->
## Units

| Unit | Title | Sessions | Slides |
|---|---|---|---|
| Day 1 | Reading AI evidence | What a benchmark score counts; A gain or sampling noise; Same benchmark, different result; Claims about use and value | [`slides/day1.html`](slides/day1.html) |
| Capstone | Scenario check and evidence brief |  | [`slides/capstone.html`](slides/capstone.html) |
<!-- /academy:units -->

## Case study

**Najaib Freight Company, Strategy Office.** A fictional private freight forwarder whose Strategy Office reads the evidence behind AI decisions before they reach the board. A vendor's document agent is scored on 40 documentation tasks (lab 1.1), a second vendor's two-model gap rests on 400 questions, 100 in Arabic (lab 1.2), one model has two published results on an open agent benchmark (lab 1.3), and a board paper quotes three adoption figures and a pilot (lab 1.4). Every file is synthetic and generated with a fixed seed by `labs/_tools/prepare_data.py`; people appear by role, vendors and models by label (Vendor A, Model P), and no product, company or place is real.

## How the day runs

| Part | Minutes |
|---|---|
| Guided pre-reading, before the day: three public benchmarks and their audits, one validity note each (`labs/files/prereading.md`) | 60 |
| Session 1 · What a benchmark score counts: concepts 40, lab 1.1 45 | 85 |
| Session 2 · A gain or sampling noise: concepts 35, lab 1.2 45 | 80 |
| Session 3 · Same benchmark, different result: concepts 35, lab 1.3 45 | 80 |
| Session 4 · Claims about use and value: concepts 40, lab 1.4 45 | 85 |
| Scenario check without AI: instructions 5, eight claims 25 | 30 |
| Evidence brief: the claim assigned 5, drafting 40, two written questions on the brief 10, submission and changeover 5 | 60 |

The minutes add up to the course's hours: 2.5 of instruction, 3 of labs, 1 of guided self-study, 0.5 of assessment and 1 of capstone. Breaks are not included.

## Assessment

- Supervised AI-off scenario check on eight claims (40%)
- Evidence brief (60%)
- Passing: 70% overall and at least 50% on the scenario check
- Authenticity: The brief is started in class on a claim assigned that day, and the participant answers two questions on it
- Certificate: completion with assessed work

The brief is marked on the rubric of the capstone deck (five criteria, 100 points); the two written answers confirm that the participant wrote it and are not marked separately. The scenario check's paper (eight claims) and its key are not written yet. They are to be written before the first cohort and kept by the Academy, never in this repository; the practice questions on the course page are of the same kind.

## AI policy

AI-off for the scenario check and the first two labs. AI-tutor in the other labs. AI-full for finding sources for the brief, with every number traced to its original.

Only public material goes into an AI tool: the course files are synthetic and public, and no file from a participant's own organisation is used.

## Responsible use

Participants practise honest reporting: stating uncertainty, separating vendor claims from independent evidence and noting which tasks and languages, Arabic included, a benchmark leaves out; the brief discloses any AI assistance

## Capstone: the evidence brief

Each participant writes a one-page brief on a claim assigned in the room, read against its model or system card, from `labs/files/capstone/brief_template.md`. On the day the trainer assigns a current published claim with its card; the repository holds three synthetic practice claims (`labs/files/capstone/`) for rehearsal and as a fallback. The brief is handed in as a link to a public GitHub repository holding `brief.md` and the workbook behind any number computed.

## Comes after and before

No course is required before this one, and it needs no programming. Two courses of the same stream go further where this one stops, and both ask for Python first: FND-AIC-101 How Machine Learning Works, which teaches model metrics and drafting a model card, and FND-AIC-102 How Language Models Work, which teaches tokens, sampling and failure modes.

<!-- academy:labs -->
## Labs

Every lab is a page in `labs/`, opened from the course page and from the lab slide of its session.

| | Session | Lab | File |
|---|---|---|---|
| 1.1 | Day 1 · Session 1 | Partial credit against completed tasks | [`D1_1_partial_credit.html`](labs/D1_1_partial_credit.html) |
| 1.2 | Day 1 · Session 2 | Interval for a two-model accuracy gap | [`D1_2_interval.html`](labs/D1_2_interval.html) |
| 1.3 | Day 1 · Session 3 | Comparability checklist for a harness change | [`D1_3_comparability.html`](labs/D1_3_comparability.html) |
| 1.4 | Day 1 · Session 4 | Reconciling three adoption figures | [`D1_4_adoption.html`](labs/D1_4_adoption.html) |
<!-- /academy:labs -->

## Prerequisites

- Reads percentages and chart axes and writes a spreadsheet formula; no programming is required

<!-- academy:tools -->
## Tools

Each line is a capability; the examples are interchangeable.

- **Calculation:** a spreadsheet such as LibreOffice Calc, Python with SciPy
- **Public evidence sources, read critically:** the AI Index report, Epoch AI benchmark data, METR time-horizon measurements
<!-- /academy:tools -->

<!-- academy:sources -->
## Sources

### Benchmarks and their audits

- [Hendrycks et al., Measuring Massive Multitask Language Understanding (MMLU, 2020)](https://arxiv.org/abs/2009.03300)
- [Gema et al., Are We Done with MMLU? (2024)](https://arxiv.org/abs/2406.04127)
- [Cobbe et al., Training Verifiers to Solve Math Word Problems (GSM8K, 2021)](https://arxiv.org/abs/2110.14168)
- [Zhang et al., A Careful Examination of Large Language Model Performance on Grade School Arithmetic (GSM1k, 2024)](https://arxiv.org/abs/2405.00332)
- [Jimenez et al., SWE-bench: Can Language Models Resolve Real-World GitHub Issues? (2023)](https://arxiv.org/abs/2310.06770)
- [Introducing SWE-bench Verified (2024)](https://openai.com/index/introducing-swe-bench-verified/)
- [Koto et al., ArabicMMLU: Assessing Massive Multitask Language Understanding in Arabic (2024)](https://arxiv.org/abs/2402.12840)
- [Stanford HAI, The 2025 AI Index Report](https://hai.stanford.edu/ai-index/2025-ai-index-report)
- [Stanford HAI, The 2026 AI Index Report](https://hai.stanford.edu/ai-index/2026-ai-index-report)

### Comparing results

- [Kwa et al., Measuring AI Ability to Complete Long Software Tasks (2025)](https://arxiv.org/abs/2503.14499)
- [METR, Measuring AI Ability to Complete Long Tasks (2025)](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/)
- [Epoch AI, Benchmarking hub: methodology and common questions](https://epoch.ai/benchmarks)
- [Miller, Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations (2024)](https://arxiv.org/abs/2411.00640)
- [Chiang et al., Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference (2024)](https://arxiv.org/abs/2403.04132)
- [Singh et al., The Leaderboard Illusion (2025)](https://arxiv.org/abs/2504.20879)

### Claims about use and value

- [Federal Reserve Board, FEDS Notes: Monitoring AI Adoption in the U.S. Economy (3 April 2026)](https://www.federalreserve.gov/econres/notes/feds-notes/monitoring-ai-adoption-in-the-u-s-economy-accessible-20260403.htm)
- [Becker et al., Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity (2025)](https://arxiv.org/abs/2507.09089)
- [Mitchell et al., Model Cards for Model Reporting (2019)](https://arxiv.org/abs/1810.03993)
<!-- /academy:sources -->
