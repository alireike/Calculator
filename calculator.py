import operator


OPERATIONS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "%": operator.mod,
    "**": operator.pow,
}


def calculate(a: float, op: str, b: float) -> float:
    if op not in OPERATIONS:
        raise ValueError(f"Unsupported operator: {op}")
    if op in ("/", "%") and b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return OPERATIONS[op](a, b)


def read_number(prompt: str) -> float:
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print(f"  '{raw}' is not a valid number. Try again.")


def read_operator() -> str:
    valid = ", ".join(OPERATIONS.keys())
    while True:
        op = input(f"Operator ({valid}): ").strip()
        if op in OPERATIONS:
            return op
        print(f"  '{op}' is not a valid operator. Try again.")


def main() -> None:
    print("Simple Calculator  (type 'q' at the first prompt to quit)")
    print("-" * 55)
    while True:
        first = input("First number (or 'q' to quit): ").strip()
        if first.lower() in ("q", "quit", "exit"):
            print("Goodbye!")
            return
        try:
            a = float(first)
        except ValueError:
            print(f"  '{first}' is not a valid number. Try again.")
            continue

        op = read_operator()
        b = read_number("Second number: ")

        try:
            result = calculate(a, op, b)
        except ZeroDivisionError as e:
            print(f"  Error: {e}")
            continue

        if result == int(result):
            result = int(result)
        print(f"  Result: {a} {op} {b} = {result}\n")


if __name__ == "__main__":
    main()
