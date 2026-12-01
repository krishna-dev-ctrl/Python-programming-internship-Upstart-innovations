
import csv
from datetime import datetime

expenses = []

def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    try:
        datetime.strptime(date, "%Y-%m-%d")
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Invalid amount!")
            return
        category = input("Enter category: ")

        expenses.append({
            "date": date,
            "category": category,
            "amount": amount
        })
        print("Expense added!")
    except ValueError:
        print("Invalid date or amount!")

def show_totals():
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]

    for category, total in totals.items():
        print(category, ":", total)

def save_csv():
    with open("expenses.csv", "w", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=["date", "category", "amount"]
        )
        writer.writeheader()
        writer.writerows(expenses)
    print("CSV saved!")

while True:
    print("\n1.Add Expense  2.Show Totals  3.Save CSV  4.Exit")
    choice = input("Choose: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        show_totals()
    elif choice == "3":
        save_csv()
    elif choice == "4":
        save_csv()
        break
    else:
        print("Invalid choice!")

