# /// script
# requires-python = ">=3.11"
# dependencies = ["scipy>=1.13", "openpyxl>=3.1", "formulas>=1.2"]
# ///
"""Reference answers for labs 1.1 to 1.4, computed three ways, for the trainer.

1. From the CSV files in labs/files/ with the Python standard library.
2. Cross-checked with SciPy (t intervals, an exact McNemar test, Welch's test).
3. The solution workbooks in labs/solutions/ evaluated by a formula engine, cell by cell,
   against the values of step 1.

From labs/:   uv run solutions/check_all.py
Prints every reference number and PASS or the first difference; exits 1 on a difference.
"""
from __future__ import annotations

import csv
import math
import sys
import warnings
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]
FILES = LABS / "files"
SOL = LABS / "solutions"
FAILS: list[str] = []


def rows(name: str) -> list[dict]:
    with (FILES / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(label: str, got: float, want: float, tol: float = 1e-9) -> None:
    ok = abs(got - want) <= tol
    print(f"  {'PASS' if ok else 'FAIL'}  {label}: {got:.6g}" + ("" if ok else f" (expected {want:.6g})"))
    if not ok:
        FAILS.append(label)


def sd(xs: list[float]) -> float:
    m = sum(xs) / len(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))


def lab11() -> dict:
    print("Lab 1.1 · partial credit against finished tasks")
    r = rows("agent_runs.csv")
    n = len(r)
    share = [int(x["checks_passed"]) / int(x["checks_total"]) for x in r]
    fin = [int(x["checks_passed"]) == int(x["checks_total"]) for x in r]
    out = {"B2": n, "B3": sum(share) / n, "B4": sum(fin), "B5": sum(fin) / n}
    bands = [(2, 5), (6, 15), (16, 30), (31, 60), (61, 120)]
    for i, (lo, hi) in enumerate(bands):
        sel = [f for x, f in zip(r, fin) if lo <= int(x["clerk_minutes"]) <= hi]
        out[f"B{6 + i}"] = sum(sel) / len(sel)
        print(f"  band {lo}-{hi} min: {sum(sel)}/{len(sel)} finished")
    mins = [int(x["clerk_minutes"]) for x in r]
    out["B11"] = sum(m for m, f in zip(mins, fin) if f) / sum(mins)
    check("tasks", n, 40)
    check("vendor score (mean share of checks)", out["B3"], 0.81)
    check("finished tasks", out["B4"], 18)
    check("finished rate", out["B5"], 0.45)
    check("band rates 100, 75, 37.5, 12.5, 0 %", sum(out[f"B{6 + i}"] for i in range(5)), 1 + 0.75 + 0.375 + 0.125 + 0)
    print(f"  50% horizon band: last band at or above 50% = 6-15 min; 80% band: 2-5 min")
    print(f"  stretch: share of clerk minutes in finished tasks = {out['B11']:.3f}")
    return out


def lab12() -> dict:
    print("Lab 1.2 · interval for a two-model gap")
    from scipy import stats

    r = rows("item_scores.csv")
    n = len(r)
    p = [int(x["model_p"]) for x in r]
    q = [int(x["model_q"]) for x in r]
    d = [b - a for a, b in zip(p, q)]
    pa, qa = sum(p) / n, sum(q) / n
    gap = qa - pa
    se = sd(d) / math.sqrt(n)
    ar = [x for x in r if x["language"] == "Arabic"]
    da = [int(x["model_q"]) - int(x["model_p"]) for x in ar]
    gap_a = sum(da) / len(da)
    se_a = sd(da) / math.sqrt(len(da))
    se_u = math.sqrt(pa * (1 - pa) / n + qa * (1 - qa) / n)
    out = {"B2": n, "B3": pa, "B4": qa, "B5": gap, "B6": sd(d), "B7": se, "B8": gap - 1.96 * se, "B9": gap + 1.96 * se,
           "B10": len(ar), "B11": gap_a, "B12": sum(x * x for x in da), "B13": sd(da), "B14": se_a,
           "B15": gap_a - 1.96 * se_a, "B16": gap_a + 1.96 * se_a, "B17": se_u, "B18": gap - 1.96 * se_u, "B19": gap + 1.96 * se_u}
    print(f"  P {pa:.3f}, Q {qa:.3f}, gap {gap * 100:.1f} points")
    print(f"  paired 95% interval  [{out['B8'] * 100:.2f}, {out['B9'] * 100:.2f}] points")
    print(f"  unpaired 95% interval [{out['B18'] * 100:.2f}, {out['B19'] * 100:.2f}] points")
    print(f"  Arabic (n={len(ar)}): gap {gap_a * 100:.1f}, paired [{out['B15'] * 100:.2f}, {out['B16'] * 100:.2f}]")
    check("overall gap", gap, 0.04)
    check("Arabic gap", gap_a, 0.02)
    # SciPy cross-checks: t intervals give the same verdicts
    t = stats.t.ppf(0.975, n - 1)
    lo_t = gap - t * se
    ta = stats.t.ppf(0.975, len(da) - 1)
    print(f"  t interval overall [{lo_t * 100:.2f}, {(gap + t * se) * 100:.2f}]; Arabic [{(gap_a - ta * se_a) * 100:.2f}, {(gap_a + ta * se_a) * 100:.2f}]")
    check("overall verdict: paired interval excludes zero (z and t)", float(out["B8"] > 0 and lo_t > 0), 1.0)
    check("Arabic verdict: interval includes zero (z and t)", float(out["B15"] < 0 < out["B16"] and gap_a - ta * se_a < 0 < gap_a + ta * se_a), 1.0)
    check("unpaired interval includes zero", float(out["B18"] < 0 < out["B19"]), 1.0)
    b = sum(1 for a, c in zip(p, q) if c and not a)
    c_ = sum(1 for a, c in zip(p, q) if a and not c)
    mc = stats.binomtest(min(b, c_), b + c_, 0.5).pvalue
    print(f"  discordant items: Q only {b}, P only {c_}; exact McNemar p = {mc:.4f}")
    check("McNemar agrees with the paired interval (p < 0.05)", float(mc < 0.05), 1.0)
    return out


def lab13() -> dict:
    print("Lab 1.3 · two runs of one agent benchmark")
    v = rows("runs_vendor.csv")
    tr = rows("runs_tracker.csv")

    def f(x: str):
        return float(x) if x != "" else None

    a = [[f(x[f"attempt{k}_score"]) for k in (1, 2, 3)] for x in v]
    best_ok = sum(1 for s in a if any(y is not None and y >= 0.8 for y in s))
    a1_ok = sum(1 for s in a if s[0] >= 0.8)
    a1_fin = sum(1 for s in a if s[0] == 1.0)
    ran = {x["task_id"] for x in v}
    passed = sum(int(x["passed"]) for x in tr)
    p_ran = sum(int(x["passed"]) for x in tr if x["task_id"] in ran)
    p_exc = passed - p_ran
    vt = sum(int(x[f"attempt{k}_tokens"]) for x in v for k in (1, 2, 3) if x[f"attempt{k}_tokens"] != "")
    tt = sum(int(x["tokens"]) for x in tr)
    price = 9
    out = {"B2": best_ok / 120, "B3": a1_ok / 120, "B4": a1_fin / 120, "B5": a1_fin / 150, "B6": passed / 150,
           "B7": p_ran / 120, "B8": p_exc / 30, "B9": sum(int(x["stopped_at_budget"]) for x in tr), "B10": price,
           "B11": vt, "B12": vt / 1e6 * price / best_ok, "B13": tt, "B14": tt / 1e6 * price / passed}
    for k, label in [("B2", "vendor rule"), ("B3", "attempt 1, >= 0.8"), ("B4", "attempt 1, finished"), ("B5", "same over 150"),
                     ("B6", "tracker over 150"), ("B7", "tracker on the vendor's 120"), ("B8", "tracker on the 30 excluded")]:
        print(f"  {label}: {out[k] * 100:.1f}%")
    print(f"  stopped at budget: {out['B9']}; tokens vendor {vt:,}, tracker {tt:,}")
    print(f"  cost per completed task: vendor SAR {out['B12']:.2f}, tracker SAR {out['B14']:.2f}")
    check("vendor rule reproduces the launch note (74 of 120)", best_ok, 74)
    check("attempt 1, >= 0.8 (62 of 120)", a1_ok, 62)
    check("attempt 1 finished (54 of 120)", a1_fin, 54)
    check("tracker passed (57 of 150)", passed, 57)
    check("tracker on excluded (7 of 30)", p_exc, 7)
    return out


def lab14() -> dict:
    print("Lab 1.4 · three adoption figures and a pilot")
    from scipy import stats

    s = rows("staff.csv")
    n = len(s)
    resp = [x for x in s if x["pulse_answered"] == "1"]
    non = [x for x in s if x["pulse_answered"] == "0"]
    yes = sum(1 for x in resp if x["pulse_used_ai_last_month"] == "yes")
    weekly = sum(1 for x in s if x["weeks_active_last_4"] == "4")
    anys = sum(1 for x in s if int(x["sessions_last_30_days"]) > 0)
    any_r = sum(1 for x in resp if int(x["sessions_last_30_days"]) > 0)
    any_n = sum(1 for x in non if int(x["sessions_last_30_days"]) > 0)
    pl = rows("pilot.csv")
    ch = {"assistant": [], "control": []}
    for x in pl:
        b, d = float(x["minutes_per_doc_before"]), float(x["minutes_per_doc_during"])
        ch[x["arm"]].append((d - b) / b * 100)
    mt = sum(ch["assistant"]) / 40
    mc = sum(ch["control"]) / 40
    sst = sum((y - mt) ** 2 for y in ch["assistant"])
    ssc = sum((y - mc) ** 2 for y in ch["control"])
    se = math.sqrt(sst / 39 / 40 + ssc / 39 / 40)
    said = [int(x["self_reported_saving_pct"]) for x in pl if x["self_reported_saving_pct"] != ""]
    out = {"B2": 200 / 220, "B3": 220 / 1400, "B4": len(resp), "B5": yes, "B6": yes / len(resp), "B7": yes / n,
           "B8": weekly / n, "B9": anys / n, "B10": any_r / len(resp), "B11": any_n / len(non), "B12": mt, "B13": mc,
           "B14": mt - mc, "B15": sst, "B16": ssc, "B17": se, "B18": mt - mc - 1.96 * se, "B19": mt - mc + 1.96 * se,
           "B20": sum(said) / len(said)}
    print(f"  industry 91%: {out['B2'] * 100:.1f}% of {220} responding firms (response rate {out['B3'] * 100:.1f}%)")
    print(f"  pulse: {yes}/{len(resp)} = {out['B6'] * 100:.1f}% of respondents; {out['B7'] * 100:.1f}% of all {n} staff")
    print(f"  logs: weekly in each of 4 weeks {weekly}/{n} = {out['B8'] * 100:.1f}%; any session in 30 days {anys} = {out['B9'] * 100:.1f}%")
    print(f"  any session: respondents {out['B10'] * 100:.1f}%, non-respondents {out['B11'] * 100:.1f}%")
    print(f"  pilot: assistant {mt:.2f}%, control {mc:.2f}%, effect {mt - mc:.2f} points, 95% [{out['B18']:.2f}, {out['B19']:.2f}]")
    print(f"  self-reported saving, assistant arm: {out['B20']:.1f}%")
    w = stats.ttest_ind(ch["assistant"], ch["control"], equal_var=False)
    ci = w.confidence_interval(0.95)
    print(f"  Welch t: p = {w.pvalue:.3f}, 95% [{ci.low:.2f}, {ci.high:.2f}]")
    check("staff", n, 1180)
    check("respondents", len(resp), 610)
    check("said yes", yes, 330)
    check("weekly users", weekly, 224)
    check("any session", anys, 520)
    check("pilot interval includes zero (z and Welch t)", float(out["B18"] < 0 < out["B19"] and ci.low < 0 < ci.high), 1.0)
    check("self-reported mean", out["B20"], 27.0)
    return out


def workbooks(expected: dict[str, dict]) -> None:
    print("Solution workbooks, evaluated by a formula engine")
    import formulas

    warnings.filterwarnings("ignore")
    for lab, exp in expected.items():
        path = SOL / f"{lab}_solution.xlsx"
        model = formulas.ExcelModel().loads(str(path)).finish()
        sol = model.calculate()
        got = {}
        for k, v in sol.items():
            if "]WORK'!" in k.upper():
                cell = k.split("!")[1]
                val = v.value[0, 0] if hasattr(v, "value") else v
                got[cell] = val
        for cell, want in exp.items():
            g = got.get(cell)
            try:
                g = float(g)
            except (TypeError, ValueError):
                FAILS.append(f"{lab} {cell}")
                print(f"  FAIL  {lab} {cell}: {g!r}")
                continue
            check(f"{lab} {cell}", g, float(want), 1e-6)
        # the participants' workbook has the same labels and no formulas
        import openpyxl

        wb = openpyxl.load_workbook(FILES / f"{lab}_workbook.xlsx")
        blanks = all(c.value is None for c in wb["work"]["B"][1:])
        check(f"{lab} participants' workbook: formula column empty", float(blanks), 1.0)


def main() -> int:
    exp = {"D1_1": lab11(), "D1_2": lab12(), "D1_3": lab13(), "D1_4": lab14()}
    workbooks(exp)
    print(f"check_all: {'PASS' if not FAILS else 'FAIL: ' + ', '.join(FAILS)}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
