"""Calculation history module for TeamCalculator."""

# List to store calculation history while the program is running
history = []


def add_history(a, operator, b, result):
    """Format a calculation as a readable string and add it to history."""
    entry = f"{a} {operator} {b} = {result}"
    history.append(entry)


def show_history():
    """Display all stored calculations, or a message if history is empty."""
    if not history:
        print("No calculation history")
        return

    for entry in history:
        print(entry)
