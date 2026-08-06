from database import create_table, add_expense, get_all_expenses, delete_expense
from expense import total_spent, spending_by_category, spending_this_month
from charts import show_category_pie_chart
from datetime import datetime
name='''   
______  _____  _____   _____   ____   _   _    ___    _     
| ___ \| ____||  _  \ /  ___| / __ \ | \ | |  / _ \  | |    
| |_/ /|  _|  | |_| || |___  | |  | ||  \| | / /_\ \ | |    
|  __/ | |___ |  _  / \___ \ | |  | || |\  | |  _  | | |___ 
|_|    |_____||_| \_\ ____/ / |____|_||_| \_| |_| |_| |_____|
 _____ __  __ ____  _____ _   _ ____  _____
| ____|  \/  |  _ \| ____| \ | / ___|| ____|
|  _| | |\/| | |_) |  _| |  \| \___ \|  _|
| |___| |  | |  __/| |___| |\  |___) | |___
|_____|_|  |_|_|   |_____|_| \_|____/|_____|
______  _____    ___    _____  _   __ _____  _____  _____
|_   _||  _  \  / _ \  /  ___|| | / /| ____||  _  \|  _  \
  | |  | |_| | / /_\ \ | |    | |/ / |  _|  | |_| || |_| |
  | |  |  _ < |  _  | | |___ |   <  | |___ |  _ < |  _  /
  |_|  |_| \_\|_| |_|  \_____||_|\_\ |_____||_| \_\|_| \_'''
print(f"{name}")

def menu():
    create_table()
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Summary")
        print("4. View Chart")
        print("5. Delete Expense")
        print("6. Exit")
        
        choice = input("Choose an option: ")

        if choice == "1":
            amount = float(input("Amount: "))
            category = input("Category: ")
            date = input("Date (YYYY-MM-DD) [Enter for today]: ") or datetime.now().strftime("%Y-%m-%d")
            note = input("Note (optional): ")
            add_expense(amount, category, date, note)
            print("✅ Expense added!")

        elif choice == "2":
            for e in get_all_expenses():
                print(f"[{e[0]}] {e[3]} | {e[2]} | ₹{e[1]} | {e[4]}")

        elif choice == "3":
            print(f"Total spent: ₹{total_spent()}")
            print(f"This month: ₹{spending_this_month()}")
            print("By category:")
            for cat, amt in spending_by_category().items():
                print(f"  {cat}: ₹{amt}")

        elif choice == "4":
            show_category_pie_chart()

        elif choice == "5":
            expense_id = int(input("Enter expense ID to delete: "))
            delete_expense(expense_id)
            print("🗑️ Deleted.")

        elif choice == "6":
            break

if __name__ == "__main__":
    menu()
