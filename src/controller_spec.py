"""Executable specification of the simulated digital controller (synthetic practice case).

Logic:  Y = (NOT reset) AND enable AND input_a AND input_b
Reset has priority over everything else (active-high).
Any blank / non-binary input is rejected (returns 'INVALID'); never silently replaced.
"""
import csv, os

def controller(reset, enable, a, b):
    vals = [reset, enable, a, b]
    for v in vals:
        if v is None or str(v).strip() not in ("0", "1"):
            return "INVALID"
    reset, enable, a, b = (int(str(v).strip()) for v in vals)
    return 0 if reset == 1 else (enable & a & b)

def show(v):
    """Make blank values visible in the printed output."""
    return "<blank>" if str(v) == "" else str(v)

def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out = []                      # everything printed is also saved to evidence/run_log.txt
    def p(line=""):
        print(line); out.append(line)

    p("=" * 66)
    p(" DIGITAL CONTROLLER - SPECIFY LOGIC (synthetic practice data)")
    p(" Rule: output = (NOT reset) AND enable AND input_a AND input_b")
    p("=" * 66)

    # ---------- PART 1: truth table ----------
    rows = list(csv.DictReader(open(f"{root}/input/practice-data.csv")))
    assert len(rows) == 16 and len(rows[0]) == 6, "unexpected input shape"
    p("\nPART 1: TRUTH TABLE (16 rows from practice-data.csv)\n")
    p(f" {'case':<5}| {'reset':^5} | {'enable':^6} | {'a':^3} | {'b':^3} | {'expected':^8} | {'model':^5} | result")
    p("-" * 66)
    fails = 0
    with open(f"{root}/output/truth_table.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["case_id","reset","enable","input_a","input_b","expected_output","model_output","match"])
        for r in rows:
            m = controller(r["reset"], r["enable"], r["input_a"], r["input_b"])
            ok = "PASS" if str(m) == r["expected_output"] else "FAIL"
            fails += ok == "FAIL"
            w.writerow([r["case_id"], r["reset"], r["enable"], r["input_a"], r["input_b"], r["expected_output"], m, ok])
            p(f" {r['case_id']:<5}| {r['reset']:^5} | {r['enable']:^6} | {r['input_a']:^3} | {r['input_b']:^3} | {r['expected_output']:^8} | {str(m):^5} | {ok}")
    p("-" * 66)
    p(f" SUMMARY: {16 - fails} PASS, {fails} FAIL out of 16 rows")

    # ---------- PART 2: validation cases ----------
    cases = [
        ("T01", "Normal input",          dict(reset="0", enable="1", input_a="1", input_b="1"), "1"),
        ("T02", "Missing/empty input",   dict(reset="0", enable="1", input_a="1", input_b=""),  "INVALID"),
        ("T03", "Constraint violation",  dict(reset="0", enable="1", input_a="2", input_b="1"), "INVALID"),
        ("T04", "Reset priority (extra)", dict(reset="1", enable="1", input_a="1", input_b="1"), "0"),
    ]
    p("\nPART 2: VALIDATION CASES (expected vs observed)\n")
    with open(f"{root}/output/validation-results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["test_id","test_case","expected","observed","pass_fail","evidence"])
        for tid, name, inp, exp in cases:
            obs = str(controller(inp["reset"], inp["enable"], inp["input_a"], inp["input_b"]))
            pf = "PASS" if obs == exp else "FAIL"
            w.writerow([tid, name, exp, obs, pf, f"evidence/run_log.txt; inputs={inp}"])
            p(f"[{tid}] {name}")
            p(f"      inputs  : reset={show(inp['reset'])}, enable={show(inp['enable'])}, "
              f"a={show(inp['input_a'])}, b={show(inp['input_b'])}")
            p(f"      expected: {exp}")
            p(f"      observed: {obs}")
            p(f"      result  : {pf}\n")
    p("INVALID = input was blank or not 0/1, so it is rejected (never silently replaced).")
    p("Saved: output/truth_table.csv, output/validation-results.csv, evidence/run_log.txt")

    open(f"{root}/evidence/run_log.txt", "w").write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()