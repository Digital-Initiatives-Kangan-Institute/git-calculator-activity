"""
calculator.py - the calculator you run.

    python calculator.py

You should NOT need to change this file. All the real work happens in
operations.py.
"""

import operations

MENU = [
    # key, label, function, number of inputs, input type
    ("1", "Add             a + b", operations.add, 2, float),
    ("2", "Subtract        a - b", operations.subtract, 2, float),
    ("3", "Multiply        a x b", operations.multiply, 2, float),
    ("4", "Divide          a / b", operations.divide, 2, float),
    ("5", "Squared         x^2", operations.square, 1, float),
    ("6", "Power of        a^b", operations.power, 2, float),
    ("7", "Factorial       n!", operations.factorial, 1, int),
    ("8", "Random number   between a and b", operations.random_number, 2, int),
]


def ask_number(prompt, kind):
    """Keep asking until the user types a valid number."""
    while True:
        text = input(prompt).strip()
        try:
            return kind(text)
        except ValueError:
            if kind is int:
                print("   Please type a whole number (e.g. 5).")
            else:
                print("   Please type a number (e.g. 3 or 2.5).")


def tidy(value):
    """Show 5.0 as 5, but keep 3.5 as 3.5."""
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return value


def show_menu():
    print()
    print("=" * 42)
    print("        THE (BROKEN) CALCULATOR")
    print("=" * 42)
    for key, label, _func, _count, _kind in MENU:
        print(f"  {key}. {label}")
    print("  q. Quit")
    print("-" * 42)


def main():
    while True:
        show_menu()
        choice = input("Choose an option: ").strip().lower()

        if choice in ("q", "quit", "exit"):
            print("Goodbye!")
            break

        match = [item for item in MENU if item[0] == choice]
        if not match:
            print("That's not an option - try again.")
            continue

        _key, label, func, count, kind = match[0]
        if count == 1:
            args = [ask_number("Enter a number: ", kind)]
        else:
            args = [
                ask_number("Enter the first number:  ", kind),
                ask_number("Enter the second number: ", kind),
            ]

        try:
            result = func(*args)
        except NotImplementedError:
            print(f"\n   *** This button is broken! {func.__name__}() hasn't been written yet. ***")
        except ValueError as error:
            print(f"\n   Error: {error}")
        else:
            print(f"\n   Answer: {tidy(result)}")

        input("\n(press Enter to continue)")


if __name__ == "__main__":
    main()
