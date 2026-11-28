def get_input():
    """Prompt the user for two numbers and an operator, then return (a, operator, b)."""
    a = float(input("Enter the first number: "))
    operator = input("Enter an operator (+, -, *, /): ").strip()
    b = float(input("Enter the second number: "))
    return a, operator, b


def display_result(result):
    """Print the calculation result in a readable format."""
    print(f"Result: {result}")
