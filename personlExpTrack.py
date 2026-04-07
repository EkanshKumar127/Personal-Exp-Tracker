import json
from datetime import datetime

class ExpenseTracker:
    def __init__(self):
        self.transactions = []
        self.load_data()

    # ---------- LOAD DATA ----------
    def load_data(self):
        try:
            with open("expenses.json", "r") as f:
                self.transactions = json.load(f)
        except:
            self.transactions = []

    # ---------- SAVE DATA ----------
    def save_data(self):
        with open("expenses.json", "w") as f:
            json.dump(self.transactions, f, indent=4)

    # ---------- ADD INCOME ----------
    def add_income(self, amount, source):
        transaction = {
            "type": "income",
            "amount": amount,
            "category": source,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.transactions.append(transaction)
        print("Income added successfully!")
        self.save_data()

    # ---------- ADD EXPENSE ----------
    def add_expense(self, amount, category):
        transaction = {
            "type": "expense",
            "amount": amount,
            "category": category,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.transactions.append(transaction)
        print("Expense added successfully!")
        self.save_data()

    # ---------- SHOW BALANCE ----------
    def show_balance(self):
        balance = 0
        for t in self.transactions:
            if t["type"] == "income":
                balance += t["amount"]
            else:
                balance -= t["amount"]

        print(f"\n Current Balance: {balance}")

    # ---------- SHOW HISTORY ----------
    def show_history(self):
        if not self.transactions:
            print("\n No transactions found!")
            return

        print("\nTransaction History:")
        for t in self.transactions:
            print(f"{t['date']} | {t['type'].upper()} | {t['amount']} | {t['category']}")

    # ---------- MONTHLY SUMMARY ----------
    def monthly_summary(self):
        summary = {}

        for t in self.transactions:
            month = t["date"][:7]  # YYYY-MM

            if month not in summary:
                summary[month] = 0

            if t["type"] == "income":
                summary[month] += t["amount"]
            else:
                summary[month] -= t["amount"]

        print("\nMonthly Summary:")
        for m, val in summary.items():
            print(f"{m} : {val}")


# ---------- MAIN PROGRAM ----------
tracker = ExpenseTracker()

while True:
    print("\n===== Personal Expense Tracker =====")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. Show Balance")
    print("4. Show History")
    print("5. Monthly Summary")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amt = int(input("Enter income amount: "))
        src = input("Enter source: ")
        tracker.add_income(amt, src)

    elif choice == "2":
        amt = int(input("Enter expense amount: "))
        cat = input("Enter category (food, travel, etc): ")
        tracker.add_expense(amt, cat)

    elif choice == "3":
        tracker.show_balance()

    elif choice == "4":
        tracker.show_history()

    elif choice == "5":
        tracker.monthly_summary()

    elif choice == "6":
        print("Exiting... Data saved!")
        break

    else:
        print("Invalid choice! Try again.")