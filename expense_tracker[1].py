"""
========================================
  Personal Expense Tracker
  Author : Vishal Bhardwaj
  Tech   : Python, Pandas, CSV
  GitHub : github.com/vishalbhardwaj
========================================

WHAT THIS PROJECT DOES:
  - Add daily expenses with category and date
  - View all expenses in a clean table
  - See total spending per category
  - Get a monthly summary report
  - Save all data to a CSV file automatically
"""

import pandas as pd
import os
from datetime import datetime


# ── File where all expenses are saved ──────────────────────────────────────
DATA_FILE = "expenses.csv"

# ── Expense categories ──────────────────────────────────────────────────────
CATEGORIES = ["Food", "Transport", "Shopping", "Bills", "Entertainment", "Health", "Other"]


# ═══════════════════════════════════════════════════════════
#  LOAD DATA — Read existing expenses from CSV
# ═══════════════════════════════════════════════════════════
def load_expenses():
    """Load expenses from CSV. If file doesn't exist, create empty DataFrame."""
    if os.path.exists(DATA_FILE):
        df = pd.read_csv(DATA_FILE)
        df['Date'] = pd.to_datetime(df['Date'])  # convert Date column to datetime
        return df
    else:
        # Create a fresh empty DataFrame with correct columns
        return pd.DataFrame(columns=['Date', 'Category', 'Description', 'Amount'])


# ═══════════════════════════════════════════════════════════
#  SAVE DATA — Write all expenses to CSV
# ═══════════════════════════════════════════════════════════
def save_expenses(df):
    """Save the DataFrame to CSV file."""
    df.to_csv(DATA_FILE, index=False)


# ═══════════════════════════════════════════════════════════
#  ADD EXPENSE — Get input from user and save
# ═══════════════════════════════════════════════════════════
def add_expense(df):
    print("\n--- ADD NEW EXPENSE ---")

    # Get date (default = today)
    date_input = input("Enter date (DD-MM-YYYY) or press Enter for today: ").strip()
    if date_input == "":
        date = datetime.today().strftime('%Y-%m-%d')
    else:
        try:
            date = datetime.strptime(date_input, "%d-%m-%Y").strftime('%Y-%m-%d')
        except ValueError:
            print("Invalid date format. Using today's date.")
            date = datetime.today().strftime('%Y-%m-%d')

    # Show categories and get choice
    print("\nCategories:")
    for i, cat in enumerate(CATEGORIES, 1):
        print(f"  {i}. {cat}")
    try:
        cat_choice = int(input("Choose category number: "))
        if cat_choice < 1 or cat_choice > len(CATEGORIES):
            raise ValueError
        category = CATEGORIES[cat_choice - 1]
    except ValueError:
        print("Invalid choice. Setting category to 'Other'.")
        category = "Other"

    # Get description
    description = input("Enter description (e.g. Lunch, Auto fare): ").strip()
    if description == "":
        description = "No description"

    # Get amount
    try:
        amount = float(input("Enter amount (Rs.): "))
        if amount <= 0:
            print("Amount must be greater than 0.")
            return df
    except ValueError:
        print("Invalid amount.")
        return df

    # Add new row to DataFrame
    new_row = {
        'Date': date,
        'Category': category,
        'Description': description,
        'Amount': amount
    }
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df['Date'] = pd.to_datetime(df['Date'])

    save_expenses(df)
    print(f"\nExpense added! Rs.{amount:.2f} for {description} under {category}.")
    return df


# ═══════════════════════════════════════════════════════════
#  VIEW ALL — Show all expenses in table format
# ═══════════════════════════════════════════════════════════
def view_all_expenses(df):
    print("\n--- ALL EXPENSES ---")

    if df.empty:
        print("No expenses recorded yet.")
        return

    # Format for display
    display = df.copy()
    display['Date'] = display['Date'].dt.strftime('%d-%m-%Y')
    display['Amount'] = display['Amount'].apply(lambda x: f"Rs. {x:,.2f}")
    display.index = range(1, len(display) + 1)  # start index from 1

    print(display[['Date', 'Category', 'Description', 'Amount']].to_string())
    print(f"\nTotal Records: {len(df)}")


# ═══════════════════════════════════════════════════════════
#  CATEGORY SUMMARY — Total spending per category
# ═══════════════════════════════════════════════════════════
def category_summary(df):
    print("\n--- SPENDING BY CATEGORY ---")

    if df.empty:
        print("No expenses to summarize.")
        return

    summary = (
        df.groupby('Category')['Amount']
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )
    summary.columns = ['Category', 'Total Spent (Rs.)']

    print("-" * 35)
    for _, row in summary.iterrows():
        print(f"  {row['Category']:<18} Rs. {row['Total Spent (Rs.)']:>8,.2f}")
    print("-" * 35)
    print(f"  {'GRAND TOTAL':<18} Rs. {df['Amount'].sum():>8,.2f}")


# ═══════════════════════════════════════════════════════════
#  MONTHLY REPORT — Spending grouped by month
# ═══════════════════════════════════════════════════════════
def monthly_report(df):
    print("\n--- MONTHLY REPORT ---")

    if df.empty:
        print("No expenses to report.")
        return

    df['Month'] = df['Date'].dt.to_period('M')  # extract year-month e.g. 2024-03

    monthly = (
        df.groupby('Month')['Amount']
        .agg(['sum', 'count'])
        .reset_index()
    )
    monthly.columns = ['Month', 'Total Spent', 'No. of Transactions']

    print("-" * 50)
    for _, row in monthly.iterrows():
        print(f"  {str(row['Month']):<12}  Rs. {row['Total Spent']:>8,.2f}   ({int(row['No. of Transactions'])} transactions)")
    print("-" * 50)

    # Best and worst month
    best  = monthly.loc[monthly['Total Spent'].idxmin(), 'Month']
    worst = monthly.loc[monthly['Total Spent'].idxmax(), 'Month']
    print(f"\n  Lowest Spending Month  : {best}")
    print(f"  Highest Spending Month : {worst}")

    df.drop(columns=['Month'], inplace=True)  # clean up temp column


# ═══════════════════════════════════════════════════════════
#  DELETE EXPENSE
# ═══════════════════════════════════════════════════════════
def delete_expense(df):
    print("\n--- DELETE EXPENSE ---")

    if df.empty:
        print("No expenses to delete.")
        return df

    view_all_expenses(df)

    try:
        index = int(input("\nEnter the record number to delete: "))
        if index < 1 or index > len(df):
            print("Invalid record number.")
            return df

        # Drop the row (index in display starts from 1, DataFrame from 0)
        df = df.drop(index=index - 1).reset_index(drop=True)
        save_expenses(df)
        print("Expense deleted successfully!")

    except ValueError:
        print("Invalid input.")

    return df


# ═══════════════════════════════════════════════════════════
#  MAIN MENU
# ═══════════════════════════════════════════════════════════
def main():
    print("=" * 45)
    print("    PERSONAL EXPENSE TRACKER")
    print("    Developed by: Vishal Bhardwaj")
    print("=" * 45)

    df = load_expenses()

    while True:
        print("\n--- MENU ---")
        print("1. Add New Expense")
        print("2. View All Expenses")
        print("3. Spending by Category")
        print("4. Monthly Report")
        print("5. Delete an Expense")
        print("6. Exit")
        print(f"\nTotal saved expenses: {len(df)}")

        choice = input("\nEnter choice (1-6): ").strip()

        if choice == '1':
            df = add_expense(df)
        elif choice == '2':
            view_all_expenses(df)
        elif choice == '3':
            category_summary(df)
        elif choice == '4':
            monthly_report(df)
        elif choice == '5':
            df = delete_expense(df)
        elif choice == '6':
            print("\nGoodbye! Keep tracking your expenses!")
            break
        else:
            print("Invalid choice. Please enter 1-6.")


# ── Entry point ─────────────────────────────────────────────
if __name__ == "__main__":
    main()
