# Personal Expense Tracker

expenses = []

print("===== PERSONAL EXPENSE TRACKER =====")

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))

        if amount < 0:
            print("Amount cannot be negative!")
            continue

        expenses.append((name, amount))
        print("Expense added successfully!")

    elif choice == "2":
        print("\nYour Expenses:")

        if not expenses:
            print("No expenses found.")
        else:
            for name, amount in expenses:
                print(name, ":", amount)

    elif choice == "3":
        total = sum(amount for name, amount in expenses)
        print("Total Expenses:", total)

    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice!")