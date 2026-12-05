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
        def add():
            expenses.append(float(input("Enter expense: ")))
            return expenses
        add()
        def exp():
            print(expenses)
            return exp
        def balance():
            balance=income - expenses[0]
            return balance
        balance()
    elif choice=="2":
        try:
            exp()
        except NameError:
            print("Expenses not available")
    elif choice =="3":
        pass
    elif choice=="4":
        pass
    elif choice=="5":
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid choice. Try again")