import matplotlib.pyplot as plt
from expense import spending_by_category

def show_category_pie_chart():
    data = spending_by_category()
    plt.pie(data.values(), labels=data.keys(), autopct='%1.1f%%')
    plt.title("Spending by Category")
    plt.show()