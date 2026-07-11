# 💰 Personal Expense Tracker

A Python command-line application to track daily personal expenses, categorize spending, and generate monthly reports automatically.

## 🛠️ Tech Stack
- **Python 3.8+**
- **Pandas** — data storage, grouping, analysis
- **CSV** — lightweight file-based data persistence

## ✨ Features
- ➕ Add expenses with date, category, description, and amount
- 📋 View all expenses in a clean formatted table
- 📊 Spending summary grouped by category
- 📅 Monthly report — total spent and transaction count per month
- 🗑️ Delete any expense record
- 💾 All data saved automatically to `expenses.csv`

## 🚀 How to Run

```bash
# Step 1 — Install dependency
pip install pandas

# Step 2 — Run the program
python expense_tracker.py
```

## 📸 Sample Output

```
--- SPENDING BY CATEGORY ---
-----------------------------------
  Food               Rs.   2,450.00
  Transport          Rs.   1,200.00
  Shopping           Rs.   3,800.00
  Bills              Rs.   1,500.00
-----------------------------------
  GRAND TOTAL        Rs.   8,950.00
```

## 📁 Project Structure
```
expense_tracker/
│
├── expense_tracker.py   # Main application
├── expenses.csv         # Auto-generated data file
└── README.md
```

## 💡 What I Learned
- Working with **Pandas DataFrames** for real data management
- **CSV file handling** for persistent storage without a database
- Grouping and aggregating data using `groupby()`
- Building a clean **menu-driven CLI application** in Python

## 👨‍💻 Author
**Vishal Bhardwaj** — MCA (Graduating March 2026)  
[LinkedIn](https://www.linkedin.com/in/vishalbhardwaj-290bb3386)
