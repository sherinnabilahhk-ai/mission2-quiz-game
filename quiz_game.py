def show_menu():
    print()
    print("=" * 40)
    print("My Quiz Game")
    print("=" * 40)
    print("1. Play Quiz")
    print("2. Add Quiz")
    print("3. Quiz List")
    print("4. Check Score")
    print("5. Exit")
    print("=" * 40)


def ask_number(prompt, min_value, max_value):
    """Ask until the user types a valid number between min_value and max_value."""
    while True:
        text = input(prompt).strip()

        if text == "":
            print("Input is empty. Please type a number.")
            continue

        try:
            number = int(text)
        except ValueError:
            print(f"Invalid input. Enter a number from {min_value} to {max_value}.")
            continue

        if number < min_value or number > max_value:
            print(f"Out of range. Enter a number from {min_value} to {max_value}.")
            continue

        return number


def main():
    try:
        while True:
            show_menu()
            choice = ask_number("Choose: ", 1, 5)

            if choice == 1:
                print("Play Quiz (coming soon)")
            elif choice == 2:
                print("Add Quiz (coming soon)")
            elif choice == 3:
                print("Quiz List (coming soon)")
            elif choice == 4:
                print("Check Score (coming soon)")
            elif choice == 5:
                print("Goodbye!")
                break
    except (KeyboardInterrupt, EOFError):
        print()
        print("Program stopped. Exiting safely...")


if __name__ == "__main__":
    main()
    