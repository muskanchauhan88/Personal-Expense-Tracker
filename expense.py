from datetime import datetime
from database import get_all_expenses

def total_spent():
    expenses = get_all_expenses()
    return sum(e[1] for e in expenses)  # e[1] = amount

def spending_by_category():
    expenses = get_all_expenses()
    summary = {}
    for e in expenses:
        category = e[2]
        summary[category] = summary.get(category, 0) + e[1]
    return summary

def spending_this_month():
    expenses = get_all_expenses()
    current_month = datetime.now().strftime("%Y-%m")
    total = sum(e[1] for e in expenses if e[3].startswith(current_month))
    return total