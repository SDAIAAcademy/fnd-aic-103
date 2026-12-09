# Guided pre-reading: three public benchmarks and their audits

About 60 minutes, before the workshop day. Read the three notes below (about 12 minutes each, 36 in all), write one validity note per benchmark (about 6 minutes each, 18 in all), then write one question you want answered in Session 1 (6 minutes). Bring the three notes: Session 1 starts from them.

Each note summarises a public benchmark and an audit of it, with the audit's figures quoted from its own abstract or page. Open the sources if you want more; you do not need to.

## 1 · MMLU: multiple-choice questions across 57 tasks

- **What it is meant to measure.** In its authors' words, "extensive world knowledge and problem solving ability" over 57 tasks, "including elementary mathematics, US history, computer science, law, and more".
- **Items and scoring.** Multiple-choice questions; the score is the share answered correctly.
- **The audit.** A 2024 study re-annotated 5,700 questions across all 57 subjects (a set called MMLU-Redux). It found that "57% of the analysed questions in the Virology subset contain errors" and estimated that "6.49% of MMLU questions contain errors".
- **What else to know.** A benchmark covers only the language its items are written in. The authors of ArabicMMLU, built from school exams, write that evaluating Arabic "remains challenging due to the limited availability of relevant datasets"; their benchmark has 14,575 questions in Modern Standard Arabic over 40 tasks.
- Sources: Hendrycks et al., *Measuring Massive Multitask Language Understanding* (arXiv 2009.03300); Gema et al., *Are We Done with MMLU?* (arXiv 2406.04127); Koto et al., *ArabicMMLU* (arXiv 2402.12840).

## 2 · GSM8K: grade-school arithmetic word problems

- **What it is meant to measure.** Multi-step mathematical reasoning on grade-school word problems.
- **Items and scoring.** Word problems, each with one final answer; the score is the share answered correctly.
- **The audit.** Researchers wrote a fresh set, GSM1k, in the same style and difficulty, so that no model could have seen it during training. On the fresh set they observed "accuracy drops of up to 8%", with "several families of models showing evidence of systematic overfitting". They also report that "many models, especially those on the frontier, show minimal signs of overfitting".
- **What else to know.** The dataset of about 8,500 problems was published in October 2021, so its questions and answers have had years to spread into text that training crawls collect.
- Sources: Cobbe et al., *Training Verifiers to Solve Math Word Problems* (arXiv 2110.14168); Zhang et al., *A Careful Examination of Large Language Model Performance on Grade School Arithmetic* (arXiv 2405.00332).

## 3 · SWE-bench: fixing real software issues

- **What it is meant to measure.** Whether a model can resolve a real issue in a real code base, as a software engineer would.
- **Items and scoring.** 2,294 problems drawn from real issues and their fixes in 12 open-source Python projects. A task counts as resolved when the tests that failed before the original fix pass after the model's change.
- **The audit.** Human annotators reviewed 1,699 randomly chosen tasks. Many issue descriptions were too vague to solve, and some tests rejected correct fixes. The review "resulted in 68.3% of SWE-bench samples being filtered out due to underspecification, unfair unit tests, or other issues", and the authors say the filter "is likely to be overzealous". The 500 tasks that passed review became a subset called SWE-bench Verified.
- **What happened next.** The 2026 AI Index reports that on SWE-bench Verified "performance rose from 60% to near 100% in a single year".
- Sources: Jimenez et al., *SWE-bench* (arXiv 2310.06770); *Introducing SWE-bench Verified* (the benchmark's audit page, 2024); Stanford AI Index 2026, top takeaways.

## Your validity note (one per benchmark)

Copy this block three times and fill it in. Plain sentences; no AI tool needed.

```
Benchmark:
What it claims to measure (the construct), in one sentence:
What one item asks, and how it is scored:
Threat 1 (name it: invalid items, contamination, saturation, a narrow construct, a missing language ...):
  The evidence for it, with its number and source:
Threat 2:
  The evidence for it, with its number and source:
What a high score on it would NOT tell Najaib's Strategy Office:
```

## One question for Session 1

Write one question you want answered, for example about a score you have seen quoted at work.
