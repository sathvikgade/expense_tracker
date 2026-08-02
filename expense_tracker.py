"""
================================================================================
MINI-PROJECT 3: Personal Expense Tracker & Budget Manager
File: expense_tracker.py
================================================================================
Features:
- Records daily income and expenses by category (Food, Rent, Shopping, Utilities, Travel).
- Calculates total balance, savings rate, and category breakdowns.
- Persists financial records to JSON database.
"""

import os
import json
from datetime import datetime

DATA_FILE = "expense_db.json"

DEFAULT_DATA = {
    "monthly_budget": 5000.0,
    "transactions": [
        {"id": 1, "type": "income", "category": "Salary", "amount": 5000.0, "date": "2026-08-01", "note": "Monthly Paycheck"},
        {"id": 2, "type": "expense", "category": "Rent", "amount": 1200.0, "date": "2026-08-01", "note": "Apartment Rent"},
        {"id": 3, "type": "expense", "category": "Food", "amount": 150.0, "date": "2026-08-02", "note": "Grocery Shopping"},
        {"id": 4, "type": "expense", "category": "Utilities", "amount": 85.0, "date": "2026-08-02", "note": "Electricity & Wi-Fi"}
    ]
}

def load_data():
    if not os.path.exists(DATA_FILE):
        save_data(DEFAULT_DATA)
        return DEFAULT_DATA
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except Exception:
        return DEFAULT_DATA

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_transaction(t_type, category, amount, note=""):
    data = load_data()
    new_id = max([t["id"] for t in data["transactions"]], default=0) + 1
    new_t = {
        "id": new_id,
        "type": t_type,
        "category": category,
        "amount": float(amount),
        "date": datetime.now().strftime("%Y-%m-%d"),
        "note": note
    }
    data["transactions"].append(new_t)
    save_data(data)
    print(f"-> Added {t_type.upper()}: ${amount:.2f} under '{category}'")

def display_summary():
    data = load_data()
    income = sum(t["amount"] for t in data["transactions"] if t["type"] == "income")
    expenses = sum(t["amount"] for t in data["transactions"] if t["type"] == "expense")
    balance = income - expenses
    savings_rate = (balance / income * 100) if income > 0 else 0
    
    print("\n" + "="*60)
    print("           PERSONAL FINANCIAL SUMMARY DASHBOARD          ")
    print("="*60)
    print(f" Total Income Recorded  : ${income:,.2f}")
    print(f" Total Expenses Incurred: ${expenses:,.2f}")
    print(f" Net Remaining Balance  : ${balance:,.2f}")
    print(f" Savings Rate           : {savings_rate:.1f}%")
    print("-" * 60)
    
    print("EXPENSE BREAKDOWN BY CATEGORY:")
    categories = {}
    for t in data["transactions"]:
        if t["type"] == "expense":
            cat = t["category"]
            categories[cat] = categories.get(cat, 0.0) + t["amount"]
            
    for cat, amt in categories.items():
        pct = (amt / expenses * 100) if expenses > 0 else 0
        bar = "=" * int(pct / 5)
        print(f"  -> {cat:<12}: ${amt:8.2f} [{bar:<20}] ({pct:5.1f}%)")
    print("="*60 + "\n")

def main():
    print("==================================================")
    print("     INTELLIGENT EXPENSE TRACKER & BUDGET APP     ")
    print("==================================================")
    
    display_summary()
    
    print("Demo Action: Adding sample expense ($45.50 for Shopping)...")
    add_transaction("expense", "Shopping", 45.50, "New Headphones")
    
    print("\nUpdated Summary:")
    display_summary()

if __name__ == "__main__":
    main()
