
# PERSONAL MINI-TOOLKIT - WEEK 8

print("===================================")
print(" WELCOME TO MY PERSONAL MINI-TOOLKIT")
print("===================================")


# TOOL 1: SIMPLE CALCULATOR
# Performs basic mathematical operations.

def calculator():
    print("\n--- SIMPLE CALCULATOR ---")

    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))

        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        operation = input("Choose operation: ")

        if operation == "1":
            print(f"Answer: {num1 + num2}")
        elif operation == "2":
            print(f"Answer: {num1 - num2}")
        elif operation == "3":
            print(f"Answer: {num1 * num2}")
        elif operation == "4":
            if num2 != 0:
                print(f"Answer: {num1 / num2}")
            else:
                print("Division by zero is not allowed.")
        else:
            print("Invalid operation.")

    except ValueError:
        print("Please enter valid numbers.")


# TOOL 2: TO-DO LIST
# Allows users to add, view and remove tasks.

def todo_list():
    tasks = []

    while True:
        print("\n--- TO-DO LIST ---")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Remove a task")
        print("4. Return to main menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            task = input("Enter your task: ")
            tasks.append(task)
            print(f"Task '{task}' added successfully!")

        elif choice == "2":
            if not tasks:
                print("Your task list is empty.")
            else:
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

        elif choice == "3":
            if not tasks:
                print("There are no tasks to remove.")
            else:
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

                try:
                    number = int(input("Enter task number to remove: "))

                    if 1 <= number <= len(tasks):
                        removed = tasks.pop(number - 1)
                        print(f"Removed: {removed}")
                    else:
                        print("Invalid task number.")

                except ValueError:
                    print("Please enter a valid number.")

        elif choice == "4":
            break

        else:
            print("Invalid choice. Please try again.")


# TOOL 3: NUMBER GUESSING GAME
# Lets users guess a secret number.

def guessing_game():
    secret_number = 7
    attempts = 0

    print("\n--- NUMBER GUESSING GAME ---")
    print("Guess a number between 1 and 10.")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < 1 or guess > 10:
                print("Choose a number between 1 and 10.")
            elif guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You won in {attempts} attempts.")
                break

        except ValueError:
            print("Please enter a whole number.")


# TOOL 4: NAME FORMATTER
# Displays names in different formats.

def name_formatter():
    print("\n--- NAME FORMATTER ---")

    name = input("Enter your full name: ").strip()

    if name:
        print(f"Original name: {name}")
        print(f"Uppercase: {name.upper()}")
        print(f"Lowercase: {name.lower()}")
        print(f"Title case: {name.title()}")
    else:
        print("Please enter a name.")


# MAIN MENU
# Repeats until the user chooses to quit.

while True:
    print("\n===================================")
    print("           MAIN MENU")
    print("===================================")
    print("1. Simple Calculator")
    print("2. To-Do List")
    print("3. Number Guessing Game")
    print("4. Name Formatter")
    print("5. Quit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        calculator()

    elif choice == "2":
        todo_list()

    elif choice == "3":
        guessing_game()

    elif choice == "4":
        name_formatter()

    elif choice == "5":
        print("\nThank you for using my Personal Mini-Toolkit!")
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please select a number between 1 and 5.")
