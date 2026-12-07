income =float(input("Enter your monthly income (Ksh): "))

expenses=[]
while True:
    print("\n==== EXPENSE TRACKER ====")
    print("1. Add expense")
    print("2. View expenses")
    print("3. View total spending")
    print("4. Check remaining balance")
    print("5. Exit")

    choice =input("Choose an option: ")
    if choice=="1":
        total=sum(expenses)
        while total>income:
            print("Expenses exceed your income")
            break
        def add():
            expenses.append(float(input("Enter expense: ")))
            return expenses
        add()
        def exp():
            print(expenses)
            return exp
        def bal():
            balance=income - sum(expenses)
            return balance
    elif choice=="2":
        try:
            print("Your expenses are as follows: ")
            exp()
        except NameError:
            print("Expenses not available")
        print(f"Your balance is: {bal()}")
    elif choice =="3":
        if not expenses:
            print("You have no expenses!")
            print(f"Your balance is: {balance}")
        else:
            print(f"Your spendings are as follows: {expenses}")
            total=sum(expenses)
            print(f"Total: {total}")
            print(f"Your balance is: {bal()}")
    elif choice=="4":
        try:
            balance=income-sum(expenses)
        finally:
            print(f"Your balance is: {balance}")
    elif choice=="5":
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid choice. Try again")