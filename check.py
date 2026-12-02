"""
check.py - your team's progress scoreboard.

    python check.py            show which calculator buttons work
    python check.py --strict   also fail if any button is still not started
                               (use this at the very end!)

Exit code is 1 if any function is FAILING (written but wrong).
"Not started" functions don't count as failures unless you use --strict,
so a pull request that fixes one function can still get a green tick.
"""

import sys
import unittest

import test_operations

try:  # make the emoji print safely on Windows terminals
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# (name shown on scoreboard, TestCase class)
CHECKS = [
    ("add", test_operations.TestAdd),
    ("subtract", test_operations.TestSubtract),
    ("multiply", test_operations.TestMultiply),
    ("divide", test_operations.TestDivide),
    ("square", test_operations.TestSquare),
    ("power", test_operations.TestPower),
    ("factorial", test_operations.TestFactorial),
    ("random_number", test_operations.TestRandomNumber),
]


def short_reason(traceback_text):
    """Pull the most useful last line out of a traceback."""
    lines = [line.strip() for line in traceback_text.strip().splitlines() if line.strip()]
    return lines[-1] if lines else "unknown error"


def run_one(test_class):
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(test_class)
    result = unittest.TestResult()
    suite.run(result)

    problems = result.failures + result.errors
    if not problems:
        return "PASS", ""

    if all("NotImplementedError" in tb for _test, tb in problems):
        return "TODO", ""

    test, tb = problems[0]
    return "FAIL", f"{test._testMethodName}: {short_reason(tb)}"


def main():
    strict = "--strict" in sys.argv
    icons = {"PASS": "✅", "FAIL": "❌", "TODO": "⏳"}
    words = {"PASS": "WORKING", "FAIL": "FAILING", "TODO": "NOT STARTED"}

    print()
    print("  CALCULATOR PROGRESS")
    print("  " + "-" * 40)

    counts = {"PASS": 0, "FAIL": 0, "TODO": 0}
    for name, test_class in CHECKS:
        status, reason = run_one(test_class)
        counts[status] += 1
        print(f"  {icons[status]}  {name:<15} {words[status]}")
        if reason:
            print(f"        -> {reason}")

    print("  " + "-" * 40)
    print(f"  Score: {counts['PASS']} / {len(CHECKS)} buttons working")

    if counts["PASS"] == len(CHECKS):
        print("\n  🎉  The calculator is FIXED! Great teamwork!  🎉")
    print()

    if counts["FAIL"] or (strict and counts["TODO"]):
        sys.exit(1)


if __name__ == "__main__":
    main()
