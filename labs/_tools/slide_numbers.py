# /// script
# requires-python = ">=3.11"
# dependencies = ["scipy>=1.13"]
# ///
"""The worked examples on the Day 1 slides, computed. They are parallel examples: a different
desk, other numbers and another answer than the labs, so no slide gives a lab's key away.
From labs/:   uv run _tools/slide_numbers.py
"""
from __future__ import annotations

import math

from scipy import stats


def paired(n: int, a_right: int, b_only: int, a_only: int) -> tuple[float, float, float]:
    """Gap B minus A, its paired SE, from the discordant counts (each difference is -1, 0 or 1)."""
    gap = (b_only - a_only) / n
    ss = b_only + a_only  # sum of squared differences
    sd = math.sqrt((ss - n * gap * gap) / (n - 1))
    return gap, sd / math.sqrt(n), sd


def main() -> None:
    print("S1 · the sales desk's quoting agent: 20 tasks of 4 checks")
    passed = [4] * 7 + [3] * 8 + [2] * 5
    share = sum(p / 4 for p in passed) / len(passed)
    fin = sum(1 for p in passed if p == 4) / len(passed)
    print(f"  mean share of checks {share:.3f}; finished {fin:.3f}")
    bands = {"under 10 min": (6, 5), "10 to 29 min": (6, 2), "30 to 60 min": (5, 0), "over 60 min": (3, 0)}
    assert sum(f for _, f in bands.values()) == sum(1 for p in passed if p == 4)
    for k, (n, f) in bands.items():
        print(f"  {k}: {f}/{n} = {f / n:.2f}")

    print("S2 · 500 shared questions, Model A 350 right, Model B 365 right; B only 45, A only 30")
    n = 500
    pa, pb = 350 / n, 365 / n
    gap, se, sd = paired(n, 350, 45, 30)
    print(f"  gap {gap * 100:.1f} points; sd of differences {sd:.4f}; paired SE {se * 100:.2f} points")
    print(f"  paired 95% interval [{(gap - 1.96 * se) * 100:.2f}, {(gap + 1.96 * se) * 100:.2f}]")
    seu = math.sqrt(pa * (1 - pa) / n + pb * (1 - pb) / n)
    print(f"  unpaired SE {seu * 100:.2f}; interval [{(gap - 1.96 * seu) * 100:.2f}, {(gap + 1.96 * seu) * 100:.2f}]")
    p = stats.binomtest(30, 75, 0.5).pvalue
    print(f"  exact McNemar p = {p:.3f}")
    for k in (100, 400, 1000):
        print(f"  SE of one 75% accuracy on {k} items: {math.sqrt(0.75 * 0.25 / k) * 100:.1f} points; 95% half-width {1.96 * math.sqrt(0.75 * 0.25 / k) * 100:.1f}")
    print("  pairwise votes: 52% wins over 400 votes")
    se_v = math.sqrt(0.5 * 0.5 / 400)
    print(f"  95% interval [{(0.52 - 1.96 * se_v) * 100:.1f}, {(0.52 + 1.96 * se_v) * 100:.1f}]%")

    print("S3 · best of k attempts, if one attempt succeeds 40% of the time, independently")
    for k in (1, 2, 3, 5):
        print(f"  best of {k}: {(1 - 0.6 ** k) * 100:.1f}%")

    print("S3 · cost per completed task, SAR 12 per million tokens")
    for name, tokens, done in (("run X (3 attempts)", 2_400_000, 48), ("run Y (1 attempt)", 900_000, 36)):
        print(f"  {name}: {tokens / 1e6 * 12:.2f} SAR / {done} = {tokens / 1e6 * 12 / done:.3f} SAR per completed task")


if __name__ == "__main__":
    main()
