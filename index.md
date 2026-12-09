---
course: "Reading AI Evidence: Benchmarks, Claims and Statistics"
code: "FND-AIC-103"
version: "2027.1.0"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-aic-103/index.html"
---

# Reading AI Evidence: Benchmarks, Claims and Statistics

قراءة أدلة الذكاء الاصطناعي: الاختبارات المرجعية والادعاءات والإحصاءات

Data & AI Foundations Track · 1 teaching day + capstone day · 8 hours · Level 100

Read a benchmark score, a launch claim or an adoption figure and say what it shows, how sure it is and which test would settle it

Participants read the numbers behind AI decisions: benchmark scores, leaderboard ranks, launch claims, adoption figures and model cards. They rescore an agent run as partial credit and as finished tasks, test whether a reported gain exceeds its noise, list what changed between two runs of one benchmark, and reconcile adoption figures that range from about 20% to 90%. The day ends with an evidence brief.

**Who it is for:** Beginners. Graduates, career changers and computing professionals preparing for Developer or Specialist courses, who read percentages and charts and write spreadsheet formulas but have not yet studied AI methods. No programming is needed: every lab is done in a spreadsheet.

**Format:** Workshop: one day with labs and short guided pre-reading

## The case study

**Najaib Freight Company, Strategy Office.** A fictional private freight forwarder whose Strategy Office checks the evidence behind AI decisions before they reach the board: a vendor agent scored on 40 documentation tasks, a two-model gap on 400 questions, two runs of one agent benchmark, and three adoption figures with a randomised pilot. Every file is synthetic and generated with a fixed seed; people appear by role, vendors and models by label.

## The course

### Day 1: Reading AI evidence

Slides: https://sdaiaacademy.github.io/fnd-aic-103/slides/day1.md

- **Session 1: What a benchmark score counts**
  - Name what a benchmark claims to measure and two threats to that claim, with the audit evidence for each
  - Rescore an agent run as finished tasks as well as partial credit, and say which one a buyer needs
  - Read a 50% and an 80% time horizon from task results grouped by human task length
  - [Lab 1.1: Partial credit against completed tasks (45 min)](https://sdaiaacademy.github.io/fnd-aic-103/labs/D1_1_partial_credit.html)
- **Session 2: A gain or sampling noise**
  - Compute the standard error and a 95% interval for an accuracy difference between two models
  - Use the paired difference when both models answered the same items, and say why it is narrower
  - Decide in one line whether a reported gain or a leaderboard rank exceeds its noise
  - [Lab 1.2: Interval for a two-model accuracy gap (45 min)](https://sdaiaacademy.github.io/fnd-aic-103/labs/D1_2_interval.html)
- **Session 3: Same benchmark, different result**
  - List every difference between two published runs of one benchmark on a comparability checklist
  - Rescore one run on the other run's rules, one difference at a time, and say what is left unexplained
  - Compute the cost per completed task of each run
  - [Lab 1.3: Comparability checklist for a harness change (45 min)](https://sdaiaacademy.github.io/fnd-aic-103/labs/D1_3_comparability.html)
- **Session 4: Claims about use and value**
  - State for any adoption figure its unit, denominator, time window and whether it was reported or measured
  - Read a randomised pilot's effect with its interval next to what participants reported
  - List what a model or system card leaves out before quoting it in a brief
  - [Lab 1.4: Reconciling three adoption figures (45 min)](https://sdaiaacademy.github.io/fnd-aic-103/labs/D1_4_adoption.html)

### Capstone: Scenario check and evidence brief

Slides: https://sdaiaacademy.github.io/fnd-aic-103/slides/capstone.md

## Capstone

An evidence brief on an assigned claim, read against its model or system card

**What you submit:** Individual. A public GitHub repository holding brief.md (one page, from the course template) and the workbook behind any number you computed; the link is handed in at the end of the hour. Public material only: no file from your own organisation.

**Rubric:**

- What the claim shows, kept apart from what it asserts: 25%
- Comparability and scoring read from the card: partial credit, attempts, harness, budget, grader, subset: 20%
- Uncertainty stated: an interval, a denominator or a sample size, or why none can be given: 20%
- The test that would settle the claim, specific enough to run: 20%
- Honest reporting: vendor and independent evidence labelled, tasks and languages left out (Arabic included), every number traced, AI assistance disclosed: 15%

## Outcomes

- **LO1** Explain what a benchmark measures and name threats to its validity, such as contamination, saturation and invalid items, given three public benchmarks and their audit notes (Awareness) Evidence: a validity note per benchmark naming two threats
- **LO2** Identify why two reported scores are not comparable: partial credit, attempts, harness, token budget or grader, given two published results on one agent benchmark (Awareness) Evidence: a completed comparability checklist
- **LO3** Compute an interval for a reported accuracy difference and decide whether it exceeds sampling noise, given per-item scores for two models and a calculation template (Applied) Evidence: the interval with a one-line verdict
- **LO4** Explain how adoption and productivity figures differ by denominator, time window and self-reported or measured effect, given three adoption statistics and one controlled study (Awareness) Evidence: a reconciliation stating what each figure counts
- **LO5** Draft an evidence brief that separates what a published AI claim shows from what it asserts, using its model card, given a claim assigned on the day (Applied) Evidence: a one-page brief naming the test that would settle the claim

## Tools

- **Calculation:** a spreadsheet such as LibreOffice Calc, Python with SciPy
- **Public evidence sources, read critically:** the AI Index report, Epoch AI benchmark data, METR time-horizon measurements

## Prerequisites

- Reads percentages and chart axes and writes a spreadsheet formula; no programming is required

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

---

SDAIA Academy · Data & AI Foundations Track · Reading AI Evidence: Benchmarks, Claims and Statistics

Course version 2027.1.0 · engine 1.0.0 · built 2026-12-09 · commit 6a1e9cf
