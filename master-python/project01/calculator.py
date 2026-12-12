import operator

OPERATIONS = {"+": operator.add, "-": operator.sub,
              "*": operator.mul, "/": operator.truediv}

def read_number(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  ✗ Not a number, try again.")

def calculate(a: float, op: str, b: float) -> float:
    if op not in OPERATIONS:
        raise ValueError(f"Unknown operator: {op}")
    return OPERATIONS[op](a, b)

def main() -> None:
    a = read_number("First number : ")
    op = input("Operator (+ - * /): ").strip()
    b = read_number("Second number: ")
    try:
        print(f"Result = {calculate(a, op, b):g}")
    except ZeroDivisionError:
        print("  ✗ Cannot divide by zero.")
    except ValueError as err:
        print(f"  ✗ {err}")

if __name__ == "__main__":
    main()
