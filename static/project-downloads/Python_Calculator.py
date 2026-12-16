<<<<<<< HEAD
"""Command-line calculator with input and division-by-zero checks."""


def calculate(first, operator, second):
    operations = {
        "+": first + second,
        "-": first - second,
        "*": first * second,
    }
    if operator == "/":
        if second == 0:
            raise ValueError("Cannot divide by zero.")
        return first / second
    if operator not in operations:
        raise ValueError("Use one of: +, -, *, /.")
    return operations[operator]


def main():
    print("Calculator: enter q to quit.")
    while True:
        first_value = input("\nFirst number: ").strip()
        if first_value.lower() == "q":
            break
        operator = input("Operator (+, -, *, /): ").strip()
        second_value = input("Second number: ").strip()
        try:
            result = calculate(float(first_value), operator, float(second_value))
            print(f"Result: {result:g}")
        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()
=======
"""Command-line calculator with input and division-by-zero checks."""


def calculate(first, operator, second):
    operations = {
        "+": first + second,
        "-": first - second,
        "*": first * second,
    }
    if operator == "/":
        if second == 0:
            raise ValueError("Cannot divide by zero.")
        return first / second
    if operator not in operations:
        raise ValueError("Use one of: +, -, *, /.")
    return operations[operator]


def main():
    print("Calculator: enter q to quit.")
    while True:
        first_value = input("\nFirst number: ").strip()
        if first_value.lower() == "q":
            break
        operator = input("Operator (+, -, *, /): ").strip()
        second_value = input("Second number: ").strip()
        try:
            result = calculate(float(first_value), operator, float(second_value))
            print(f"Result: {result:g}")
        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()
>>>>>>> origin/main
