# Task 01 – Specify Logic (VLSI Design Internship, Swynex Curriculum V2)

Project: Digital controller (simulated). **All data is synthetic/fictional practice data. No credentials, personal or confidential data are included.**

## Deliverable: Truth table
Full table: `output/truth_table.csv` (16 rows, all 16 match the supplied `expected_output`).

| reset | enable | input_a | input_b | output |
|:-----:|:------:|:-------:|:-------:|:------:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 | **1** |
| 1 | x | x | x | 0 (reset overrides; rows T09–T16 all 0) |

**Logic equation:** `output = (NOT reset) AND enable AND input_a AND input_b`
The output is 1 in exactly one of 16 input combinations (T08).

## Clock / reset assumptions
The supplied data has no clock column, so the following are *documented assumptions*:
1. The truth table specifies the **next-value (D-input) logic** of a single-bit output register; the inputs are combinational with respect to it.
2. **Single clock domain, rising-edge (posedge) triggered.** Inputs are assumed stable around the active edge (setup/hold met); no timing analysis is done here.
3. **Reset is active-high and synchronous**: when `reset = 1` at a clock edge, the output becomes 0 regardless of `enable`, `input_a`, `input_b` (reset has priority). Confirmed by T09–T16 (incl. T16 where all inputs are 1 but output is 0).
4. All signals are 1-bit, valid values only `0` or `1`.
5. Blank/missing or non-binary values are **not silently replaced**; the model reports `INVALID`.

## Tools & steps (reproducible)
Tool: Python 3 (standard library only, no installs).
1. Original input saved unchanged: `input/practice-data.csv` (16 records, 6 fields) + `input/data-dictionary.csv`.
2. Run: `python3 src/controller_spec.py`
3. Workflow: `input/practice-data.csv` → `src/controller_spec.py` → `output/truth_table.csv` (working output) + `output/validation-results.csv` + `evidence/run_log.txt`.

## Validation (expected vs observed vs evidence)
| test_id | test_case | expected | observed | result | evidence |
|---|---|---|---|---|---|
| T01 | Normal input (reset=0,en=1,a=1,b=1) | 1 | 1 | PASS | evidence/run_log.txt |
| T02 | Missing input (input_b blank) | INVALID | INVALID | PASS | evidence/run_log.txt |
| T03 | Constraint violation (input_a=2, not 0/1) | INVALID | INVALID | PASS | evidence/run_log.txt |
| T04 | Extra: reset priority (reset=1, all others 1) | 0 | 0 | PASS | evidence/run_log.txt |

Also: all 16 supplied rows compared to the model → 16 PASS, 0 FAIL. Results recorded in `output/validation-results.csv` (same columns as `validation-template`). Observed values come from actually running the script.

## Limitations
- Behavioural specification only; no RTL, synthesis or timing simulation.
- Clock/reset behaviour is assumed (data has no clock/time dimension); asynchronous reset or multi-cycle behaviour is not covered.
- Only 1-bit signals and the 16 supplied combinations (plus 3 synthetic invalid-input cases) are tested.

## Changes to original data
None. The input was only read; the working output is a separate file.
