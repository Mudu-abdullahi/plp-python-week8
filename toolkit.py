
import random


# TOOL 1: Simple Calculator
# Performs basic mathematical operations.
def calculator():
    print("\n--- SIMPLE CALCULATOR ---")

    try:
        num1 = float(input("Enter the first number: "))
        operator = input("Choose an operator (+, -, *, /): ")
        num2 = float(input("Enter the second number: "))

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 == 0:
                print("Sorry, division by zero is not allowed.")
                return
            result = num1 / num2
        else:
            print("Invalid operator. Please try again.")
            return

        print(f"Result: {num1} {operator} {num2} = {result}")

    except ValueError:
        print("Please enter valid numbers.")


# TOOL 2: To-Do List
# Allows users to add, view and remove tasks.
def todo_list():
    tasks = []

    while True:
        print("\n--- TO-DO LIST ---")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Remove a task")
        print("4. Back to main menu")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            task = input("Enter your task: ").strip()

            if task:
                tasks.append(task)
                print(f"Task '{task}' added successfully!")
            else:
                print("Task cannot be empty.")

        elif choice == "2":
            if len(tasks) == 0:
                print("Your to-do list is empty.")
            else:
                print("\nYour Tasks:")
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

        elif choice == "3":
            if not tasks:
                print("There are no tasks to remove.")
            else:
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

                try:
                    task_number = int(input("Enter task number to remove: "))

                    if 1 <= task_number <= len(tasks):
                        removed = tasks.pop(task_number - 1)
                        print(f"Task '{removed}' removed successfully!")
                    else:
                        print("Invalid task number.")

                except ValueError:
                    print("Please enter a valid number.")

        elif choice == "4":
            print("Returning to the main menu...")
            break

        else:
            print("Invalid choice. Please select 1-4.")


# TOOL 3: Even and Odd Checker
# Determines whether a number is even or odd.
def even_odd_checker():
    print("\n--- EVEN AND ODD CHECKER ---")

    try:
        number = int(input("Enter a whole number: "))

        if number % 2 == 0:
            print(f"{number} is an EVEN number.")
        else:
            print(f"{number} is an ODD number.")

    except ValueError:
        print("Please enter a valid whole number.")


# TOOL 4: Number Guessing Game
# Allows the user to guess a randomly selected number.
def guessing_game():
    print("\n--- NUMBER GUESSING GAME ---")

    secret_number = random.randint(1, 10)
    attempts = 0

    print("I have selected a number between 1 and 10.")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < 1 or guess > 10:
                print("Please choose a number between 1 and 10.")

            elif guess < secret_number:
                print("Too low! Try a higher number.")

            elif guess > secret_number:
                print("Too high! Try a lower number.")

            else:
                print(f"Congratulations! You guessed it in {attempts} attempts.")
                break

        except ValueError:
            print("Please enter a valid whole number.")


# MAIN PROGRAM
# Displays the menu and runs tools until the user quits.
def main():

    print("=" * 40)
    print("       WELCOME TO MY PYTHON TOOLKIT")
    print("=" * 40)

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Simple Calculator")
        print("2. To-Do List")
        print("3. Even and Odd Checker")
        print("4. Number Guessing Game")
        print("5. Quit")
        print("=" * 32)

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            calculator()

        elif choice == "2":
            todo_list()

        elif choice == "3":
            even_odd_checker()

        elif choice == "4":
            guessing_game()

        elif choice == "5":
            print("\nThank you for using my Python Toolkit!")
            print("Goodbye. Have a wonderful day!")
            break

        else:
            print("Invalid choice! Please select a number from 1 to 5.")


# Start the program.
if __name__ == "__main__":
    main()
