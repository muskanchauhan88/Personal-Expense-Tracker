#  Personal Expense Tracker

A simple and user-friendly **Personal Expense Tracker** built with Python. This application helps users record daily expenses, categorize spending, view summaries, and visualize expenses using charts.

---

##  Features

- ➕ Add new expenses
- 📋 View all recorded expenses
- 📊 View spending summary
- 🗑️ Delete expenses
- 📅 View current month's expenses
- 📂 Category-wise spending analysis
- 🥧 Pie chart visualization of expenses
- 💾 SQLite database for data storage

---

## 📁 Project Structure

```
Personal-Expense-Tracker/
│
├── main.py          # Main application (Menu Driven)
├── database.py      # Database operations
├── expense.py       # Expense calculations and summaries
├── charts.py        # Expense visualization using pie chart
├── expenses.db      # SQLite database (created automatically)
├── README.md
└── requirements.txt
```

---

## 🛠 Technologies Used

- Python 3
- SQLite3
- Matplotlib
- Datetime

---

## 📦 Required Libraries

Install the required libraries using pip.

```bash
pip install matplotlib
```

SQLite and datetime come pre-installed with Python.

---

## ▶️ How to Run

1. Clone the repository

```bash
git clone https://github.com/yourusername/personal-expense-tracker.git
```

2. Open the project folder

```bash
cd personal-expense-tracker
```

3. Run the application

```bash
python main.py
```

---

## 📋 Menu Options

```
------ Expense Tracker ------

1. Add Expense
2. View All Expenses
3. View Summary
4. Delete Expense
5. Show Pie Chart
6. Exit
```

---

## 📊 Summary Features

The application provides:

- Total amount spent
- Spending by category
- Current month's expenses
- Expense visualization using Pie Chart

---

## 🗄 Database

The project uses **SQLite** database.

Table:

```
expenses
```

Columns:

| Column | Type |
|----------|---------|
| id | INTEGER |
| amount | REAL |
| category | TEXT |
| description | TEXT |
| date | TEXT |

---

## 📈 Charts

The application generates a Pie Chart showing:

- Food
- Shopping
- Travel
- Bills
- Entertainment
- Other Categories

using **Matplotlib**.

---

## 📷 Sample Workflow

```
Start Program
      │
      ▼
Display Menu
      │
      ▼
User Selects Option
      │
      ├── Add Expense
      ├── View Expenses
      ├── Summary
      ├── Delete Expense
      ├── Pie Chart
      └── Exit
```

---

## 📚 Modules Description

### main.py

- Displays menu
- Takes user input
- Calls all required functions

### database.py

Handles:

- Create database
- Insert expense
- Fetch expenses
- Delete expense

### expense.py

Calculates:

- Total spending
- Category-wise spending
- Current month's expenses

### charts.py

Creates Pie Chart using Matplotlib.

---

## 🎯 Future Improvements

- GUI using Tkinter
- User Login
- Export to Excel
- Export to PDF
- Monthly Reports
- Budget Limit Alerts
- Expense Search
- Data Backup
- Dark Mode
- Dashboard

---

## 💡 Learning Outcomes

This project demonstrates:

- Python Functions
- Modular Programming
- SQLite Database
- CRUD Operations
- Data Visualization
- File Organization
- Python Packages
- Matplotlib Charts

---

## 👩‍💻 Author

**Muskan**

AI Application Developer Student

---

## 📜 License

This project is developed for educational purposes and is free to use and modify.
