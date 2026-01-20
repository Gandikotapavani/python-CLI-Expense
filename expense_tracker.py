import csv
import os

FILE_NAME = "expenses.csv"

def add_expense():
    desc = input("Enter expense description: ")
    amount = float(input("Enter amount: "))

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([desc, amount])

    print("✅ Expense added successfully!")

def view_expenses():
    if not os.path.exists(FILE_NAME):
        print("No expenses found.")
        return

    print("\n📋 All Expenses:")
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(f"Description: {row[0]}, Amount: ₹{row[1]}")

def total_expenses():
    if not os.path.exists(FILE_NAME):
        print("No expenses found.")
        return

    total = 0
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            total += float(row[1])

    print(f"\n💰 Total Amount Spent: ₹{total}")

def menu():
    while True:
        print("\n==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Total Spent")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            print("👋 Exiting... Thank you!")
            break
        else:
            print("Invalid choice")


menu()
