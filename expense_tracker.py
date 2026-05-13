expenses = []

while True:
    print("1. Add expense")
    print("2. Show expenses.")
    print("3. Show total.")
    print("4. Exit.")

    choice = input("Choose option: ")

    if choice == "1":
        try:
            ask_name = input("Enter a name of expense: ")
            enter_amount = input("Enter an amount of expense: ")
            amount = int(enter_amount)
            expense = {"name": ask_name, "amount": amount}
            expenses.append(expense)
            print("Expense added successfully!")
        except:
            print("Invalid amount")
    elif choice == "2":
        for expense in expenses:
            print(f"{expense['name']} - ${expense['amount']}")
    elif choice == "3":
        total = 0
        for expense in expenses:
            total += int(expense["amount"])
        print(total)
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid option")
