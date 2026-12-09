# /// script
# requires-python = ">=3.11"
# dependencies = ["openpyxl>=3.1"]
# ///
"""Write the synthetic files of the Najaib Freight Company case into labs/files/.

Everything is synthetic and deterministic (seed 103): the same bytes on every run. Planted
counts are fixed by construction, not left to chance, so the answer key in
labs/solutions/answer_key.md holds on every run. From labs/:

    uv run _tools/prepare_data.py

Writes the CSV files, the participants' workbooks (labs/files/*_workbook.xlsx: data sheets
and a "work" sheet of labelled empty cells) and the solution workbooks
(labs/solutions/*_solution.xlsx: the same cells with formulas).
"""
from __future__ import annotations

import csv
import io
import re
import zipfile
from datetime import datetime
import random
from pathlib import Path

import openpyxl
from openpyxl.styles import Font

LABS = Path(__file__).resolve().parents[1]
FILES = LABS / "files"
SOL = LABS / "solutions"
SEED = 103
FIXED = datetime(2026, 11, 1)


def write_csv(path: Path, header: list[str], rows: list[list]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


# ---------------------------------------------------------------- lab 1.1: agent runs
def agent_runs(rng: random.Random):
    """40 documentation tasks, 8 per clerk-time band; five checks per task."""
    bands = [  # (low, high minutes, passed checks of each task in the band; 5 = finished)
        (2, 5, [5, 5, 5, 5, 5, 5, 5, 5]),
        (6, 15, [5, 5, 5, 5, 5, 5, 4, 4]),
        (16, 30, [5, 5, 5, 4, 4, 3, 4, 3]),
        (31, 60, [5, 4, 3, 3, 3, 4, 2, 3]),
        (61, 120, [3, 3, 2, 4, 3, 2, 3, 4]),
    ]
    types = ["booking confirmation", "packing list", "commercial invoice check", "delivery note",
             "rate quote", "shipping instruction", "certificate of origin request", "cargo manifest line"]
    rows = []
    for lo, hi, passed in bands:
        mins = sorted(rng.choice(range(lo, hi + 1)) for _ in range(8))
        for m, p in zip(mins, passed):
            rows.append([m, p])
    rng.shuffle(rows)
    out = []
    for i, (m, p) in enumerate(rows, start=1):
        out.append([f"T{i:02d}", types[(i * 3) % len(types)], m, 5, p])
    write_csv(FILES / "agent_runs.csv", ["task_id", "task_type", "clerk_minutes", "checks_total", "checks_passed"], out)
    return out


# ---------------------------------------------------------------- lab 1.2: item scores
def item_scores(rng: random.Random):
    """400 questions; both right, only P, only Q, both wrong, by language (fixed counts)."""
    cells = {"Arabic": (63, 7, 9, 21), "English": (223, 7, 21, 49)}
    rows = []
    for lang, (both, only_p, only_q, none) in cells.items():
        pairs = [(1, 1)] * both + [(1, 0)] * only_p + [(0, 1)] * only_q + [(0, 0)] * none
        rows += [(lang, p, q) for p, q in pairs]
    rng.shuffle(rows)
    out = [[f"Q{i:03d}", lang, p, q] for i, (lang, p, q) in enumerate(rows, start=1)]
    write_csv(FILES / "item_scores.csv", ["item_id", "language", "model_p", "model_q"], out)
    return out


# ---------------------------------------------------------------- lab 1.3: two runs
def two_runs(rng: random.Random):
    """150 benchmark tasks. The vendor ran 120 (30 excluded), three attempts, rubric scores.
    The tracker ran all 150 once, pass or fail by unit checks, under a smaller token budget."""
    ids = [f"E{i:03d}" for i in range(1, 151)]
    excluded = set(rng.sample(ids, 30))
    run = [t for t in ids if t not in excluded]
    # vendor categories over the 120 run tasks (counts fixed):
    #  a1 == 1.0                        54   (attempt 1 finished)
    #  0.8 <= a1 < 1.0                   8   (attempt 1 credited by the 0.8 threshold only)
    #  a1 < 0.8, best of 3 >= 0.8       12   (rescued by a retry)
    #  best of 3 < 0.8                  46
    cats = ["fin"] * 54 + ["thr"] * 8 + ["retry"] * 12 + ["fail"] * 46
    rng.shuffle(cats)
    vendor = []
    for t, c in zip(run, cats):
        if c == "fin":
            a = [1.0, None, None]
        elif c == "thr":
            a = [rng.choice([0.8, 0.85, 0.9, 0.95]), None, None]
        elif c == "retry":
            a1 = rng.choice([0.3, 0.4, 0.5, 0.6, 0.7])
            if rng.random() < 0.5:
                a = [a1, rng.choice([0.8, 0.9, 1.0]), None]
            else:
                a = [a1, rng.choice([0.2, 0.4, 0.6]), rng.choice([0.8, 0.9, 1.0])]
        else:
            a = [rng.choice([0.0, 0.2, 0.4, 0.6, 0.7]), rng.choice([0.0, 0.2, 0.4, 0.6, 0.7]), rng.choice([0.0, 0.2, 0.4, 0.6, 0.7])]
        tokens = []
        for s in a:
            if s is None:
                tokens.append(None)
            else:
                tokens.append(rng.randrange(38_000, 96_000, 500) if s < 1.0 else rng.randrange(30_000, 70_000, 500))
        vendor.append([t] + ["" if s is None else s for s in a] + ["" if k is None else k for k in tokens])
    write_csv(FILES / "runs_vendor.csv",
              ["task_id", "attempt1_score", "attempt2_score", "attempt3_score", "attempt1_tokens", "attempt2_tokens", "attempt3_tokens"],
              vendor)
    # tracker: 50 of the 120 vendor-run tasks pass, 7 of the 30 excluded pass; 57 of 150
    fin_vendor = [r[0] for r in vendor if r[1] == 1.0]
    other_vendor = [r[0] for r in vendor if r[1] != 1.0]
    pass_run = set(rng.sample(fin_vendor, 46)) | set(rng.sample(other_vendor, 4))
    pass_exc = set(rng.sample(sorted(excluded), 7))
    passed = pass_run | pass_exc
    fails = [t for t in ids if t not in passed]
    budget_hit = set(rng.sample(fails, 15))
    tracker = []
    for t in ids:
        ok = 1 if t in passed else 0
        if t in budget_hit:
            tok = 50_000
        elif ok:
            tok = rng.randrange(18_000, 46_000, 500)
        else:
            tok = rng.randrange(24_000, 49_500, 500)
        tracker.append([t, ok, tok, 1 if t in budget_hit else 0])
    write_csv(FILES / "runs_tracker.csv", ["task_id", "passed", "tokens", "stopped_at_budget"], tracker)
    return vendor, tracker, excluded


# ---------------------------------------------------------------- lab 1.4: staff and pilot
def staff(rng: random.Random):
    """1,180 staff. Fixed counts: 610 answered the pulse survey, 330 of them said yes; licence
    logs: 520 had a session in the last 30 days, 224 were active in each of the last 4 weeks."""
    depts = [("Operations", 380), ("Documentation", 290), ("Sales", 210), ("Finance", 120), ("IT", 60), ("HR", 50), ("Management", 70)]
    people = []
    for d, n in depts:
        people += [d] * n
    rng.shuffle(people)
    n = len(people)  # 1,180
    # log activity classes over all staff: weekly (4 weeks) 224, some (1 to 3 weeks) 296, none 660
    # respondents (610): weekly 190, some 176, none 244 ; non-respondents (570): weekly 34, some 120, none 416
    resp_cls = ["weekly"] * 190 + ["some"] * 176 + ["none"] * 244
    non_cls = ["weekly"] * 34 + ["some"] * 120 + ["none"] * 416
    rng.shuffle(resp_cls)
    rng.shuffle(non_cls)
    # self-report yes among respondents: weekly 186, some 120, none 24 (personal tools) = 330
    order = list(range(n))
    rng.shuffle(order)
    responders = set(order[:610])
    rows = []
    ri = ni = 0
    yes_left = {"weekly": 186, "some": 120, "none": 24}
    seen = {"weekly": 0, "some": 0, "none": 0}
    totals = {"weekly": 190, "some": 176, "none": 244}
    for i in range(n):
        if i in responders:
            cls = resp_cls[ri]
            ri += 1
            remaining = totals[cls] - seen[cls]
            yes = rng.random() < yes_left[cls] / remaining
            seen[cls] += 1
            if yes:
                yes_left[cls] -= 1
            answered, said = 1, "yes" if yes else "no"
        else:
            cls = non_cls[ni]
            ni += 1
            answered, said = 0, ""
        if cls == "weekly":
            weeks, sessions = 4, rng.randrange(9, 41)
        elif cls == "some":
            weeks = rng.choice([1, 1, 2, 2, 3])
            sessions = rng.randrange(weeks, weeks * 4 + 1)
        else:
            weeks, sessions = 0, 0
        rows.append([f"S{i + 1:04d}", people[i], answered, said, weeks, sessions])
    write_csv(FILES / "staff.csv", ["staff_id", "department", "pulse_answered", "pulse_used_ai_last_month", "weeks_active_last_4", "sessions_last_30_days"], rows)
    return rows


def _standardise(xs: list[float], mean: float, sd: float) -> list[float]:
    m = sum(xs) / len(xs)
    s = (sum((x - m) ** 2 for x in xs) / (len(xs) - 1)) ** 0.5
    return [mean + (x - m) / s * sd for x in xs]


def pilot(rng: random.Random):
    """80 documentation clerks randomised 40 and 40. Percent change in minutes per document:
    assistant arm mean -6, control -1, both with standard deviation 17 (before rounding)."""
    arms = ["assistant"] * 40 + ["control"] * 40
    rng.shuffle(arms)
    t = _standardise([rng.gauss(0, 1) for _ in range(40)], -6.0, 17.0)
    c = _standardise([rng.gauss(0, 1) for _ in range(40)], -1.0, 17.0)
    rows = []
    ti = ci = 0
    for i, arm in enumerate(arms, start=1):
        base = round(rng.uniform(22, 38), 1)
        if arm == "assistant":
            ch = t[ti]
            ti += 1
            said = max(5, min(60, round(rng.gauss(27, 9))))
        else:
            ch = c[ci]
            ci += 1
            said = ""
        during = round(base * (1 + ch / 100), 1)
        rows.append([f"C{i:02d}", arm, base, during, said])
    # make the self-reported mean exactly 27
    said_rows = [r for r in rows if r[4] != ""]
    gap = 27 * len(said_rows) - sum(r[4] for r in said_rows)
    k = 0
    while gap != 0:
        r = said_rows[k % len(said_rows)]
        step = 1 if gap > 0 else -1
        if 5 <= r[4] + step <= 60:
            r[4] += step
            gap -= step
        k += 1
    write_csv(FILES / "pilot.csv", ["clerk_id", "arm", "minutes_per_doc_before", "minutes_per_doc_during", "self_reported_saving_pct"], rows)
    return rows


# ---------------------------------------------------------------- workbooks
BOLD = Font(bold=True)


def sheet_from_csv(wb, name: str, path: Path, extra_header: list[str] | None = None):
    ws = wb.create_sheet(name)
    with path.open(encoding="utf-8") as f:
        for i, row in enumerate(csv.reader(f)):
            vals = []
            for v in row:
                if v == "":
                    vals.append(None)
                    continue
                try:
                    vals.append(int(v) if v.lstrip("-").isdigit() else float(v))
                except ValueError:
                    vals.append(v)
            if i == 0 and extra_header:
                vals += extra_header
            ws.append(vals)
    for c in ws[1]:
        c.font = BOLD
    return ws


def work_sheet(wb, rows: list[tuple[str, str, str]], solution: bool):
    ws = wb.create_sheet("work", 0)
    ws.append(["Quantity", "Your formula" if not solution else "Formula (solution)", "Hint"])
    for c in ws[1]:
        c.font = BOLD
    for label, formula, hint in rows:
        ws.append([label, formula if solution else None, hint])
    ws.column_dimensions["A"].width = 52
    ws.column_dimensions["B"].width = 22
    ws.column_dimensions["C"].width = 70
    return ws


def book(name: str, data: list[tuple[str, Path, list[str] | None]], rows, helper=None):
    for solution in (False, True):
        wb = openpyxl.Workbook()
        wb.remove(wb.active)
        work_sheet(wb, rows, solution)
        sheets = {}
        for sheet, path, extra in data:
            sheets[sheet] = sheet_from_csv(wb, sheet, path, extra)
        if helper and solution:
            helper(sheets)
        out = (SOL / f"{name}_solution.xlsx") if solution else (FILES / f"{name}_workbook.xlsx")
        out.parent.mkdir(parents=True, exist_ok=True)
        wb.properties.created = FIXED
        wb.properties.modified = FIXED
        wb.properties.creator = "SDAIA Academy"
        buf = io.BytesIO()
        wb.save(buf)
        out.write_bytes(fixed_zip(buf.getvalue()))


def fixed_zip(data: bytes) -> bytes:
    """Rewrite the workbook's zip with a fixed date on every entry, so the bytes repeat."""
    src = zipfile.ZipFile(io.BytesIO(data))
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as dst:
        for info in src.infolist():
            zi = zipfile.ZipInfo(info.filename, date_time=(2026, 11, 1, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            body = src.read(info.filename)
            if info.filename == "docProps/core.xml":
                body = re.sub(rb"<dcterms:modified([^>]*)>[^<]*<", rb"<dcterms:modified\1>2026-11-01T00:00:00Z<", body)
            if info.filename == "docProps/app.xml":
                body = re.sub(rb"<Application>[^<]*</Application>", rb"<Application>openpyxl</Application>", body)
            if info.filename == "xl/theme/theme1.xml":
                # drop the per-script font list of the default theme (product font names); the workbook needs none
                body = re.sub(rb'<a:font script="[^"]*" typeface="[^"]*"/>', b"", body)
            dst.writestr(zi, body)
    return buf.getvalue()


def filler(spec: list[tuple[str, int, int, str]]):
    """spec: (sheet, column, last row, formula with {r}); filled in the solution only."""
    def fill(sheets):
        for sheet, col, last, f in spec:
            ws = sheets[sheet]
            for r in range(2, last + 1):
                ws.cell(row=r, column=col, value=f.format(r=r))
    return fill


def workbooks():
    # Lab 1.1: helper columns F finished (1 or 0) and G share of checks
    rows11 = [
        ("Tasks", "=COUNTA(data!A2:A41)", "Count the task ids"),
        ("Vendor score: mean share of checks passed", "=AVERAGE(data!G2:G41)", "Column G: =E2/D2, filled down; then the average"),
        ("Tasks finished (all checks passed)", "=SUM(data!F2:F41)", "Column F: =IF(E2=D2,1,0), filled down"),
        ("Finished rate", "=B4/B2", "Finished tasks over all tasks"),
        ("Finished rate, clerk time 2 to 5 min", "=COUNTIFS(data!C2:C41,\"<=5\",data!F2:F41,1)/COUNTIF(data!C2:C41,\"<=5\")", "COUNTIFS on clerk_minutes and column F"),
        ("Finished rate, clerk time 6 to 15 min", "=COUNTIFS(data!C2:C41,\">=6\",data!C2:C41,\"<=15\",data!F2:F41,1)/COUNTIFS(data!C2:C41,\">=6\",data!C2:C41,\"<=15\")", ""),
        ("Finished rate, clerk time 16 to 30 min", "=COUNTIFS(data!C2:C41,\">=16\",data!C2:C41,\"<=30\",data!F2:F41,1)/COUNTIFS(data!C2:C41,\">=16\",data!C2:C41,\"<=30\")", ""),
        ("Finished rate, clerk time 31 to 60 min", "=COUNTIFS(data!C2:C41,\">=31\",data!C2:C41,\"<=60\",data!F2:F41,1)/COUNTIFS(data!C2:C41,\">=31\",data!C2:C41,\"<=60\")", ""),
        ("Finished rate, clerk time 61 to 120 min", "=COUNTIFS(data!C2:C41,\">=61\",data!F2:F41,1)/COUNTIF(data!C2:C41,\">=61\")", ""),
        ("Stretch: share of clerk minutes in finished tasks", "=SUMIF(data!F2:F41,1,data!C2:C41)/SUM(data!C2:C41)", "Weight each task by its clerk minutes"),
    ]
    book("D1_1", [("data", FILES / "agent_runs.csv", ["finished", "share_of_checks"])], rows11,
         filler([("data", 6, 41, "=IF(E{r}=D{r},1,0)"), ("data", 7, 41, "=E{r}/D{r}")]))

    # Lab 1.2: helper column E, the per-item difference
    rows12 = [
        ("Items", "=COUNTA(data!A2:A401)", ""),
        ("Accuracy, Model P", "=AVERAGE(data!C2:C401)", ""),
        ("Accuracy, Model Q", "=AVERAGE(data!D2:D401)", ""),
        ("Gap, Q minus P", "=B4-B3", "In proportion; times 100 for points"),
        ("Standard deviation of the per-item differences", "=STDEV(data!E2:E401)", "Column E: =D2-C2, filled down"),
        ("Paired standard error of the gap", "=B6/SQRT(B2)", "sd / square root of n"),
        ("95% interval, lower", "=B5-1.96*B7", "gap - 1.96 x SE"),
        ("95% interval, upper", "=B5+1.96*B7", "gap + 1.96 x SE"),
        ("Arabic items", "=COUNTIF(data!B2:B401,\"Arabic\")", ""),
        ("Arabic gap, Q minus P", "=AVERAGEIF(data!B2:B401,\"Arabic\",data!E2:E401)", "Mean of the differences on Arabic items"),
        ("Arabic: items where the two models disagree", "=COUNTIFS(data!B2:B401,\"Arabic\",data!E2:E401,1)+COUNTIFS(data!B2:B401,\"Arabic\",data!E2:E401,-1)", "A difference is 1 or -1 only there; its square is 1"),
        ("Arabic: standard deviation of differences", "=SQRT((B12-B10*B11^2)/(B10-1))", "From the sum of squares (row 12); or STDEV on a filtered copy"),
        ("Arabic: paired standard error", "=B13/SQRT(B10)", ""),
        ("Arabic 95% interval, lower", "=B11-1.96*B14", ""),
        ("Arabic 95% interval, upper", "=B11+1.96*B14", ""),
        ("Unpaired standard error (overall, for comparison)", "=SQRT(B3*(1-B3)/B2+B4*(1-B4)/B2)", "As if the two models had answered different items"),
        ("Unpaired 95% interval, lower", "=B5-1.96*B17", ""),
        ("Unpaired 95% interval, upper", "=B5+1.96*B17", ""),
    ]
    book("D1_2", [("data", FILES / "item_scores.csv", ["q_minus_p"])], rows12,
         filler([("data", 5, 401, "=D{r}-C{r}")]))

    # Lab 1.3: helper columns vendor H best of three, tracker E ran by the vendor
    rows13 = [
        ("Vendor rule: best of 3 attempts scored 0.8 or more, on 120 tasks", "=SUM(vendor!H2:H121)/COUNTA(vendor!A2:A121)", "Column H: =IF(MAX(B2:D2)>=0.8,1,0); should reproduce the launch note"),
        ("Attempt 1 only, scored 0.8 or more", "=COUNTIF(vendor!B2:B121,\">=0.8\")/COUNTA(vendor!A2:A121)", "Remove the retries"),
        ("Attempt 1 only, finished (score 1.0)", "=COUNTIF(vendor!B2:B121,1)/COUNTA(vendor!A2:A121)", "Remove the 0.8 threshold too"),
        ("Same, over all 150 tasks (excluded tasks counted as not finished)", "=COUNTIF(vendor!B2:B121,1)/150", "The lowest the vendor's run could be on the tracker's denominator"),
        ("Tracker: passed over 150", "=SUM(tracker!B2:B151)/COUNTA(tracker!A2:A151)", ""),
        ("Tracker: passed on the 120 tasks the vendor ran", "=SUMIF(tracker!E2:E151,1,tracker!B2:B151)/SUM(tracker!E2:E151)", "Column E: =IF(COUNTIF(vendor!$A$2:$A$121,A2)>0,1,0)"),
        ("Tracker: passed on the 30 excluded tasks", "=SUMIF(tracker!E2:E151,0,tracker!B2:B151)/COUNTIF(tracker!E2:E151,0)", ""),
        ("Tracker: runs stopped at the token budget", "=SUM(tracker!D2:D151)", ""),
        ("Price, SAR per million tokens (from the run cards)", "=9", "Synthetic list price, the same model in both runs"),
        ("Vendor: tokens, all attempts", "=SUM(vendor!E2:G121)", ""),
        ("Vendor: cost per completed task (its own rule), SAR", "=B11/1000000*B10/SUM(vendor!H2:H121)", ""),
        ("Tracker: tokens", "=SUM(tracker!C2:C151)", ""),
        ("Tracker: cost per completed task, SAR", "=B13/1000000*B10/SUM(tracker!B2:B151)", ""),
    ]
    book("D1_3", [("vendor", FILES / "runs_vendor.csv", ["best_of_3_credited"]), ("tracker", FILES / "runs_tracker.csv", ["ran_by_vendor"])], rows13,
         filler([("vendor", 8, 121, "=IF(MAX(B{r}:D{r})>=0.8,1,0)"), ("tracker", 5, 151, "=IF(COUNTIF(vendor!$A$2:$A$121,A{r})>0,1,0)")]))

    # Lab 1.4: helper columns pilot F percent change and G its square
    rows14 = [
        ("Industry survey: yes over respondents", "=200/220", "From board_paper.md: firms, ever tried"),
        ("Industry survey: response rate", "=220/1400", ""),
        ("Pulse: respondents", "=SUM(staff!C2:C1181)", ""),
        ("Pulse: said yes", "=COUNTIF(staff!D2:D1181,\"yes\")", ""),
        ("Pulse: yes over respondents", "=B5/B4", "The board paper's 54%"),
        ("Pulse: yes over all staff", "=B5/COUNTA(staff!A2:A1181)", "Same answers, all staff as the denominator"),
        ("Logs: active in each of the last 4 weeks, over all staff", "=COUNTIF(staff!E2:E1181,4)/COUNTA(staff!A2:A1181)", "The IT figure"),
        ("Logs: any session in the last 30 days, over all staff", "=COUNTIF(staff!F2:F1181,\">0\")/COUNTA(staff!A2:A1181)", ""),
        ("Logs: any session, respondents", "=COUNTIFS(staff!C2:C1181,1,staff!F2:F1181,\">0\")/B4", "Do respondents differ from the rest?"),
        ("Logs: any session, non-respondents", "=COUNTIFS(staff!C2:C1181,0,staff!F2:F1181,\">0\")/(COUNTA(staff!A2:A1181)-B4)", ""),
        ("Pilot: mean % change, assistant arm", "=AVERAGEIF(pilot!B2:B81,\"assistant\",pilot!F2:F81)", "Column F: =(D2-C2)/C2*100"),
        ("Pilot: mean % change, control arm", "=AVERAGEIF(pilot!B2:B81,\"control\",pilot!F2:F81)", ""),
        ("Pilot: effect, assistant minus control (points)", "=B12-B13", ""),
        ("Pilot: sum of squared deviations, assistant", "=SUMIF(pilot!B2:B81,\"assistant\",pilot!G2:G81)-40*B12^2", "Column G: =F2^2; then subtract n x mean squared"),
        ("Pilot: sum of squared deviations, control", "=SUMIF(pilot!B2:B81,\"control\",pilot!G2:G81)-40*B13^2", ""),
        ("Pilot: standard error of the effect", "=SQRT(B15/39/40+B16/39/40)", "sqrt(s1^2/n1 + s2^2/n2), n = 40 each, s^2 = sum / 39"),
        ("Pilot: 95% interval, lower", "=B14-1.96*B17", ""),
        ("Pilot: 95% interval, upper", "=B14+1.96*B17", ""),
        ("Pilot: mean self-reported saving, assistant arm", "=AVERAGE(pilot!E2:E81)", "Blank cells are skipped"),
    ]
    book("D1_4", [("staff", FILES / "staff.csv", None), ("pilot", FILES / "pilot.csv", ["pct_change", "pct_change_squared"])], rows14,
         filler([("pilot", 6, 81, "=(D{r}-C{r})/C{r}*100"), ("pilot", 7, 81, "=F{r}^2")]))


def main() -> None:
    rng = random.Random(SEED)
    agent_runs(rng)
    item_scores(rng)
    two_runs(rng)
    staff(rng)
    pilot(rng)
    workbooks()
    print("wrote", ", ".join(sorted(p.name for p in FILES.glob("*.*"))))


if __name__ == "__main__":
    main()
