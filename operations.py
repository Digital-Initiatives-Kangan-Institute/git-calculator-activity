"""
operations.py - the "brains" of the calculator.

Right now NONE of these functions work. Each one just raises
NotImplementedError, so the calculator says "This button is broken!".

Your team's job is to fix them - ONE FUNCTION PER BRANCH, ONE BRANCH PER
PULL REQUEST. See README.md for who does which function.

When you fix a function:
  1. Delete the `raise NotImplementedError(...)` line.
  2. Write your code so it returns the correct answer.
  3. Run `python check.py` to see if your function passes.
"""

import random


# ---------------------------------------------------------------------------
# 1. ADDITION
# ---------------------------------------------------------------------------
def add(a, b):
    """
    Return a plus b.

    Examples:
        add(2, 3)    -> 5
        add(-1, 1)   -> 0
        add(2.5, 0.5) -> 3.0
    """
    raise NotImplementedError("add() is broken - fix me!")


# ---------------------------------------------------------------------------
# 2. SUBTRACTION
# ---------------------------------------------------------------------------
def subtract(a, b):
    """
    Return a minus b.

    Examples:
        subtract(10, 4) -> 6
        subtract(4, 10) -> -6
        subtract(5.5, 0.5) -> 5.0
    """
    raise NotImplementedError("subtract() is broken - fix me!")


# ---------------------------------------------------------------------------
# 3. MULTIPLICATION
# ---------------------------------------------------------------------------
def multiply(a, b):
    """
    Return a multiplied by b.

    Examples:
        multiply(3, 4)   -> 12
        multiply(-2, 5)  -> -10
        multiply(7, 0)   -> 0
    """
    raise NotImplementedError("multiply() is broken - fix me!")


# ---------------------------------------------------------------------------
# 4. DIVISION
# ---------------------------------------------------------------------------
def divide(a, b):
    """
    Return a divided by b.

    If b is 0, do NOT crash with Python's ZeroDivisionError.
    Instead:  raise ValueError("Cannot divide by zero")

    Examples:
        divide(10, 2) -> 5.0
        divide(7, 2)  -> 3.5
        divide(5, 0)  -> raises ValueError
    """
    raise NotImplementedError("divide() is broken - fix me!")


# ---------------------------------------------------------------------------
# 5. SQUARED
# ---------------------------------------------------------------------------
def square(x):
    """
    Return x squared (x multiplied by itself).

    Examples:
        square(4)  -> 16
        square(-3) -> 9
        square(0)  -> 0
    """
    raise NotImplementedError("square() is broken - fix me!")


# ---------------------------------------------------------------------------
# 6. POWER OF
# ---------------------------------------------------------------------------
def power(base, exponent):
    """
    Return base raised to the power of exponent.

    Hint: you can use the ** operator, or try writing it with a loop!

    Examples:
        power(2, 3)  -> 8
        power(5, 0)  -> 1
        power(10, 2) -> 100
    """
    raise NotImplementedError("power() is broken - fix me!")


# ---------------------------------------------------------------------------
# 7. FACTORIAL
# ---------------------------------------------------------------------------
def factorial(n):
    """
    Return n! (n factorial) = n * (n-1) * (n-2) * ... * 1

    Rules:
        factorial(0) is 1
        If n is negative:  raise ValueError("Factorial of a negative number is undefined")

    Challenge: write it with a loop - don't use math.factorial()!

    Examples:
        factorial(5) -> 120   (5 * 4 * 3 * 2 * 1)
        factorial(0) -> 1
        factorial(-2) -> raises ValueError
    """
    # raise NotImplementedError("factorial() is broken - fix me!")
    if n < 0:
        raise ValueError("Factorial of a negative number is undefined")
    result = 1
    for i in range(2, n + 1):
        result *= i
        return result
    

# ---------------------------------------------------------------------------
# 8. RANDOM
# ---------------------------------------------------------------------------
def random_number(low, high):
    """
    Return a random WHOLE number between low and high (both included).

    Hint: the random module is already imported at the top of this file.

    Examples:
        random_number(1, 6)   -> any of 1, 2, 3, 4, 5, 6  (like a dice roll)
        random_number(5, 5)   -> 5
    """
    # raise NotImplementedError("random_number() is broken - fix me!")
    return random.randint(low, high)


# ===========================================================================
# NEW BUTTONS 9-13
#
# These buttons are NOT on the calculator menu yet!
# As well as writing the function, you must ADD A MENU ITEM for it in
# calculator.py (see the instructions at the top of the MENU list there).
# Use the menu number given in each function's description.
# ===========================================================================


# ---------------------------------------------------------------------------
# 9. MODULO
# ---------------------------------------------------------------------------
def modulo(a, b):
    """
    Return the remainder when a is divided by b.

    If b is 0:  raise ValueError("Cannot divide by zero")

    Examples:
        modulo(10, 3) -> 1
        modulo(9, 3)  -> 0
        modulo(5, 0)  -> raises ValueError

    ⚠ MENU: you must also add this to the menu in calculator.py as option "9".
    """
    raise NotImplementedError("modulo() is broken - fix me!")


# ---------------------------------------------------------------------------
# 10. NEGATE  (the +/- button)
# ---------------------------------------------------------------------------
def negate(x):
    """
    Return x with its sign flipped.

    Examples:
        negate(5)  -> -5
        negate(-3) -> 3
        negate(0)  -> 0

    ⚠ MENU: you must also add this to the menu in calculator.py as option "10".
    """
    raise NotImplementedError("negate() is broken - fix me!")


# ---------------------------------------------------------------------------
# 11. PERCENTAGE
# ---------------------------------------------------------------------------
def percentage(part, whole):
    """
    Return what percentage `part` is of `whole`.

    If whole is 0:  raise ValueError("Whole cannot be zero")

    Examples:
        percentage(25, 200) -> 12.5
        percentage(1, 4)    -> 25.0
        percentage(50, 50)  -> 100.0

    ⚠ MENU: you must also add this to the menu in calculator.py as option "11".
    """
    raise NotImplementedError("percentage() is broken - fix me!")


# ---------------------------------------------------------------------------
# 12. ABSOLUTE VALUE
# ---------------------------------------------------------------------------
def absolute(x):
    """
    Return the distance of x from zero (always positive or zero).

    Challenge: use an if statement - don't use Python's abs() function!
    (Your reviewer will check.)

    Examples:
        absolute(-7)   -> 7
        absolute(7)    -> 7
        absolute(-2.5) -> 2.5

    ⚠ MENU: you must also add this to the menu in calculator.py as option "12".
    """
    raise NotImplementedError("absolute() is broken - fix me!")


# ---------------------------------------------------------------------------
# 13. CUBED
# ---------------------------------------------------------------------------
def cube(x):
    """
    Return x cubed (x * x * x).

    Examples:
        cube(3)  -> 27
        cube(-2) -> -8
        cube(0)  -> 0

    ⚠ MENU: you must also add this to the menu in calculator.py as option "13".
    """
    raise NotImplementedError("cube() is broken - fix me!")
