import json

expenses = []


def show_total():
    total = 0

    for expense in expenses:
        total += expense["amount"]
    print(f"Total expenses: ${total}")


def add_expense():
    ask_name = input("Enter a name of expense: ")
    enter_amount = input("Enter an amount of expense: ")
    amount = int(enter_amount)
    expense = {"name": ask_name, "amount": amount}
    expenses.append(expense)
    save_expenses()
    print("Expense added successfully!")


def show_expenses():
    if not expenses:
        print("No expenses found.")
    else:
        for expense in expenses:
            print(f"{expense['name']} - ${expense['amount']}")


def save_expenses():
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)


while True:
    print("1. Add expense")
    print("2. Show expenses.")
    print("3. Show total.")
    print("4. Exit.")

    choice = input("Choose option: ")

    if choice == "1":
        try:
            add_expense()
        except ValueError:
            print("Invalid amount")
    elif choice == "2":
        show_expenses()
    elif choice == "3":
        show_total()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid option")
