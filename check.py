"""
check.py - your team's progress scoreboard.

    python check.py            show which calculator buttons work
    python check.py --strict   also fail if any button is still not started
                               (use this at the very end!)

Exit code is 1 if any function is FAILING (written but wrong).
"Not started" functions don't count as failures unless you use --strict,
so a pull request that fixes one function can still get a green tick.

Note: this checks the FUNCTIONS only. It can't check that you've added
menu items to calculator.py - test those yourself with `python calculator.py`.
"""

import sys
import unittest

import test_operations as to

try:  # make the emoji print safely on Windows terminals
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# (name shown on scoreboard, TestCase class)
CHECKS = [
    ("add", to.TestAdd),
    ("subtract", to.TestSubtract),
    ("multiply", to.TestMultiply),
    ("divide", to.TestDivide),
    ("square", to.TestSquare),
    ("power", to.TestPower),
    ("factorial", to.TestFactorial),
    ("random_number", to.TestRandomNumber),
    ("modulo", to.TestModulo),
    ("negate", to.TestNegate),
    ("percentage", to.TestPercentage),
    ("absolute", to.TestAbsolute),
    ("cube", to.TestCube),
]

ICONS = {"PASS": "✅", "FAIL": "❌", "TODO": "⏳"}
WORDS = {"PASS": "WORKING", "FAIL": "FAILING", "TODO": "NOT STARTED"}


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


def run_section(checks):
    counts = {"PASS": 0, "FAIL": 0, "TODO": 0}
    for name, test_class in checks:
        status, reason = run_one(test_class)
        counts[status] += 1
        print(f"  {ICONS[status]}  {name:<22} {WORDS[status]}")
        if reason:
            print(f"        -> {reason}")
    return counts


def main():
    strict = "--strict" in sys.argv

    print()
    print("  CALCULATOR PROGRESS")
    print("  " + "-" * 46)
    req = run_section(CHECKS)
    print("  " + "-" * 46)
    print(f"  Score: {req['PASS']} / {len(CHECKS)} buttons working")

    if req["PASS"] == len(CHECKS):
        print("\n  🎉  The calculator is FIXED! Great teamwork!  🎉")
        print("      (Did you add menu items for buttons 9-13 in calculator.py?)")
    print()

    if req["FAIL"] or (strict and req["TODO"]):
        sys.exit(1)


if __name__ == "__main__":
    main()
