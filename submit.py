"""
Local stand-in for HackerRank's "Submit Code" button.

Usage:
    python3 submit.py window_shopping

Runs <problem>.py once per test case, feeding the input on stdin, and compares
what it writes to OUTPUT_PATH with the expected answer. Sample cases are shown
in full; hidden cases only report their status, like on HackerRank.

Test data lives in .hidden/<problem>.json. Don't open it: that's the point.
"""

import json
import os
import subprocess
import sys
import tempfile

TIME_LIMIT_SECONDS = 2


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("usage: python3 submit.py <problem>")
    problem = sys.argv[1].removesuffix(".py")
    here = os.path.dirname(os.path.abspath(__file__))
    solution = os.path.join(here, f"{problem}.py")
    with open(os.path.join(here, ".hidden", f"{problem}.json")) as f:
        cases = json.load(f)

    passed = 0
    for i, case in enumerate(cases):
        with tempfile.NamedTemporaryFile("r", suffix=".txt") as out:
            try:
                proc = subprocess.run(
                    [sys.executable, solution],
                    input=case["input"],
                    env={**os.environ, "OUTPUT_PATH": out.name},
                    capture_output=True,
                    text=True,
                    timeout=TIME_LIMIT_SECONDS,
                )
            except subprocess.TimeoutExpired:
                status, got, error = "Terminated due to timeout", None, None
            else:
                got = out.read().strip()
                error = proc.stderr.strip() if proc.returncode != 0 else None
                if error:
                    status = "Runtime Error"
                elif got == case["expected"]:
                    status = "Success"
                else:
                    status = "Wrong Answer"

        ok = status == "Success"
        passed += ok
        label = f"Test case {i}" + (" (sample)" if case["sample"] else "")
        print(f"{'✔' if ok else '✘'} {label}: {status}")
        if case["sample"] and not ok:
            print("    input:   ", case["input"].strip().replace("\n", " | "))
            print("    expected:", case["expected"])
            print("    got:     ", got)
        if error and case["sample"]:
            print("    " + error.splitlines()[-1])

    print(f"\nScore: {passed}/{len(cases)} test cases passed")


if __name__ == "__main__":
    main()
