
from operations import calculate
from history import add_history, show_history
from interface import get_input, display_result

while True:
    print("\n--- Team Calculator ---")
    print("1. Calculate")
    print("2. View History")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        a, operator, b = get_input()

        result = calculate(a, operator, b)

        display_result(result)

        add_history(a, operator, b, result)

    elif choice == "2":
        show_history()

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice")
