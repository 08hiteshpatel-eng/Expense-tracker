import datetime
from collections import defaultdict

class ExpenseTracker:
    def __init__(self):
        self.expenses = []  # List of (date, category, amount, description)

    def add_expense(self, category, amount, description=""):
        date = datetime.date.today()
        self.expenses.append((date, category, amount, description))
        print(f"✅ Added: {amount:.2f} in '{category}' — {description}")

    def show_summary(self):
        if not self.expenses:
            print("No expenses recorded yet.")
            return
        
        total = sum(amount for _, _, amount, _ in self.expenses)
        by_category = defaultdict(float)
        for _, category, amount, _ in self.expenses:
            by_category[category] += amount
        
        print("\n📊 Expense Summary")
        for category, amount in by_category.items():
            print(f" - {category}: {amount:.2f}")
        print(f"Total: {total:.2f}\n")

    def monthly_report(self, year, month):
        monthly_expenses = [
            (date, category, amount, description)
            for date, category, amount, description in self.expenses
            if date.year == year and date.month == month
        ]
        if not monthly_expenses:
            print("No expenses for this month.")
            return
        
        total = sum(amount for _, _, amount, _ in monthly_expenses)
        by_category = defaultdict(float)
        for _, category, amount, _ in monthly_expenses:
            by_category[category] += amount

        print(f"\n📅 Monthly Report — {year}-{month:02d}")
        for category, amount in by_category.items():
            print(f" - {category}: {amount:.2f}")
        print(f"Total: {total:.2f}\n")

def main():
    tracker = ExpenseTracker()
    
    while True:
        print("\n1. Add Expense")
        print("2. Show Summary")
        print("3. Monthly Report")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            category = input("Category: ")
            try:
                amount = float(input("Amount: "))
            except ValueError:
                print("❌ Invalid amount.")
                continue
            description = input("Description (optional): ")
            tracker.add_expense(category, amount, description)
        elif choice == "2":
            tracker.show_summary()
        elif choice == "3":
            try:
                year = int(input("Year (YYYY): "))
                month = int(input("Month (1-12): "))
            except ValueError:
                print("❌ Invalid date.")
                continue
            tracker.monthly_report(year, month)
        elif choice == "4":
            print("Goodbye! 💰")
            break
        else:
            print("❌ Invalid choice.")

if __name__ == "__main__":
    main()