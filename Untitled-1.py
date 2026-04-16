expensesList = []
print("Welcome to Expense Tracker:")

while True:
    print("\n==== MENU ====")
    print("1. ADD EXPENSE")
    print("2. VIEW ALL EXPENSES")
    print("3. VIEW TOTAL EXPENSE")
    print("4. EXIT")

    try:
        choice = int(input("Please Enter Your Choice: "))
    except:
        print("Invalid input! Enter a number.")
        continue

    # ADD Expense
    if choice == 1:
        date = input("Date of Expense: ")
        category = input("Spending On: ")
        description = input("Description: ")

        try:
            amount = float(input("Enter Amount: "))
        except:
            print("Invalid amount!")
            continue

        expense = {
            "Date": date,
            "Category": category,
            "Description": description,
            "Amount": amount
        }

        expensesList.append(expense)
        print("\n✅ Expense added successfully!")

    # VIEW ALL EXPENSES
    elif choice == 2:
        if len(expensesList) == 0:
            print("No Expenses Added. KEEP SAVING.")
        else:
            print("\n===== ALL EXPENSES =====")
            count = 1
            for eachExpence in expensesList:
                print(f"{count}. {eachExpence['Date']} | {eachExpence['Category']} | {eachExpence['Description']} | {eachExpence['Amount']}")
                count += 1

    # VIEW TOTAL
    elif choice == 3:
        total = 0
        for eachExpence in expensesList:
            total += eachExpence["Amount"]

        print(f"\n💰 TOTAL EXPENSE = {total}")

    # EXIT
    elif choice == 4:
        print("Thank you for using our service!")
        break

    else:
        print("Invalid choice. Try again.")        