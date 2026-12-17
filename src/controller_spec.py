"""Executable specification of the simulated digital controller (synthetic practice case).

Logic:  Y = (NOT reset) AND enable AND input_a AND input_b
Reset has priority over everything else (active-high).
Any blank / non-binary input is rejected (returns 'INVALID'); never silently replaced.
"""
import csv, sys, os

def controller(reset, enable, a, b):
    vals = [reset, enable, a, b]
    for v in vals:
        if v is None or str(v).strip() not in ("0", "1"):
            return "INVALID"
    reset, enable, a, b = (int(str(v).strip()) for v in vals)
    return 0 if reset == 1 else (enable & a & b)

def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    log = []
    # ---- Step 1: original input -> truth table (working output) ----
    rows = list(csv.DictReader(open(f"{root}/input/practice-data.csv")))
    assert len(rows) == 16 and len(rows[0]) == 6, "unexpected input shape"
    mism = 0
    with open(f"{root}/output/truth_table.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["case_id","reset","enable","input_a","input_b","expected_output","model_output","match"])
        for r in rows:
            m = controller(r["reset"], r["enable"], r["input_a"], r["input_b"])
            ok = "PASS" if str(m) == r["expected_output"] else "FAIL"
            mism += ok == "FAIL"
            w.writerow([r["case_id"], r["reset"], r["enable"], r["input_a"], r["input_b"], r["expected_output"], m, ok])
    log.append(f"[TRUTH TABLE] 16 rows compared against supplied expected_output: {16-mism} PASS, {mism} FAIL")

    # ---- Step 2: three validation cases ----
    cases = [
        ("T01", "Normal input", dict(reset="0", enable="1", input_a="1", input_b="1"), "1"),
        ("T02", "Missing or empty input", dict(reset="0", enable="1", input_a="1", input_b=""), "INVALID"),
        ("T03", "Constraint violation", dict(reset="0", enable="1", input_a="2", input_b="1"), "INVALID"),
        ("T04", "Reset priority (extra)", dict(reset="1", enable="1", input_a="1", input_b="1"), "0"),
    ]
    with open(f"{root}/output/validation-results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["test_id","test_case","expected","observed","pass_fail","evidence"])
        for tid, name, inp, exp in cases:
            obs = str(controller(inp["reset"], inp["enable"], inp["input_a"], inp["input_b"]))
            pf = "PASS" if obs == exp else "FAIL"
            ev = f"evidence/run_log.txt; inputs={inp}"
            w.writerow([tid, name, exp, obs, pf, ev])
            log.append(f"[{tid}] {name}: inputs={inp} expected={exp} observed={obs} -> {pf}")
    open(f"{root}/evidence/run_log.txt", "w").write("\n".join(log) + "\n")
    print("\n".join(log))

if __name__ == "__main__":
    main()
