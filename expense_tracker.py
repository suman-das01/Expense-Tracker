import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import date


# ============================================================
# SETTINGS
# ============================================================

DATA_FILE = "expenses.json"


# ============================================================
# LOAD DATA
# ============================================================

def load_expenses():
    """Load expenses from the JSON file."""

    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            return []

        # Make old/incomplete data safe
        cleaned_data = []

        for expense in data:
            if not isinstance(expense, dict):
                continue

            cleaned_expense = {
                "title": expense.get("title", "Unknown"),
                "amount": float(expense.get("amount", 0)),
                "category": expense.get("category", "Other"),
                "date": expense.get(
                    "date",
                    date.today().strftime("%Y-%m-%d")
                )
            }

            cleaned_data.append(cleaned_expense)

        return cleaned_data

    except (json.JSONDecodeError, OSError, ValueError):
        return []


# ============================================================
# SAVE DATA
# ============================================================

def save_expenses():
    """Save all expenses to the JSON file."""

    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(expenses, file, indent=4)

    except OSError:
        messagebox.showerror(
            "Error",
            "Could not save expense data."
        )


# ============================================================
# CLEAR INPUTS
# ============================================================

def clear_fields():
    """Clear the input fields."""

    title_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    category_box.set("")

    date_entry.delete(0, tk.END)
    date_entry.insert(
        0,
        date.today().strftime("%Y-%m-%d")
    )

    title_entry.focus()


# ============================================================
# ADD EXPENSE
# ============================================================

def add_expense():
    """Add a new expense."""

    title = title_entry.get().strip()
    amount_text = amount_entry.get().strip()
    category = category_box.get().strip()
    expense_date = date_entry.get().strip()

    # Check title
    if not title:
        messagebox.showwarning(
            "Missing Information",
            "Please enter an expense title."
        )
        return

    # Check amount
    try:
        amount = float(amount_text)

        if amount <= 0:
            raise ValueError

    except ValueError:
        messagebox.showwarning(
            "Invalid Amount",
            "Please enter a valid amount greater than 0."
        )
        return

    # Check category
    if not category:
        messagebox.showwarning(
            "Missing Information",
            "Please select a category."
        )
        return

    # Check date
    if not expense_date:
        messagebox.showwarning(
            "Missing Information",
            "Please enter a date."
        )
        return

    # Create expense
    new_expense = {
        "title": title,
        "amount": amount,
        "category": category,
        "date": expense_date
    }

    # Add expense
    expenses.append(new_expense)

    # Save
    save_expenses()

    # Update UI
    refresh_table()
    update_summary()

    # Clear form
    clear_fields()

    messagebox.showinfo(
        "Success",
        "Expense added successfully!"
    )


# ============================================================
# REFRESH TABLE
# ============================================================

def refresh_table():
    """Display all expenses in the table."""

    # Remove existing rows
    for item in expense_table.get_children():
        expense_table.delete(item)

    # Add expenses
    for index, expense in enumerate(expenses):

        expense_table.insert(
            "",
            "end",
            iid=str(index),
            values=(
                expense.get("date", "N/A"),
                expense.get("title", "Unknown"),
                expense.get("category", "Other"),
                f"₹{float(expense.get('amount', 0)):.2f}"
            )
        )


# ============================================================
# DELETE EXPENSE
# ============================================================

def delete_expense():
    """Delete the selected expense."""

    selected = expense_table.selection()

    if not selected:
        messagebox.showwarning(
            "No Selection",
            "Please select an expense first."
        )
        return

    index = int(selected[0])

    selected_expense = expenses[index]

    confirm = messagebox.askyesno(
        "Confirm Delete",
        f"Delete '{selected_expense.get('title', 'Unknown')}'?"
    )

    if not confirm:
        return

    expenses.pop(index)

    save_expenses()
    refresh_table()
    update_summary()

    messagebox.showinfo(
        "Deleted",
        "Expense deleted successfully!"
    )


# ============================================================
# UPDATE SUMMARY
# ============================================================

def update_summary():
    """Update dashboard statistics."""

    total = sum(
        float(expense.get("amount", 0))
        for expense in expenses
    )

    count = len(expenses)

    if expenses:
        highest = max(
            float(expense.get("amount", 0))
            for expense in expenses
        )
    else:
        highest = 0

    total_label.config(
        text=f"₹{total:.2f}"
    )

    count_label.config(
        text=str(count)
    )

    highest_label.config(
        text=f"₹{highest:.2f}"
    )


# ============================================================
# CATEGORY SUMMARY
# ============================================================

def show_category_summary():
    """Show total spending for each category."""

    if not expenses:
        messagebox.showinfo(
            "Category Summary",
            "No expenses available."
        )
        return

    category_totals = {}

    for expense in expenses:

        category = expense.get(
            "category",
            "Other"
        )

        amount = float(
            expense.get("amount", 0)
        )

        if category not in category_totals:
            category_totals[category] = 0

        category_totals[category] += amount

    summary = "CATEGORY-WISE EXPENSES\n"
    summary += "==============================\n\n"

    for category, amount in category_totals.items():

        summary += (
            f"{category:<18} ₹{amount:.2f}\n"
        )

    messagebox.showinfo(
        "Category Summary",
        summary
    )


# ============================================================
# MAIN WINDOW
# ============================================================

root = tk.Tk()

root.title("Expense Tracker")

root.geometry("950x680")

root.minsize(850, 600)

root.configure(
    bg="#F4F6F8"
)


# ============================================================
# COLORS
# ============================================================

BG_COLOR = "#F4F6F8"
HEADER_COLOR = "#1F2937"
CARD_COLOR = "#FFFFFF"
TEXT_COLOR = "#111827"
BLUE = "#2563EB"
RED = "#DC2626"
PURPLE = "#7C3AED"
GRAY = "#6B7280"


# ============================================================
# TREEVIEW STYLE
# ============================================================

style = ttk.Style()

style.theme_use("clam")

style.configure(
    "Treeview",
    background="white",
    foreground=TEXT_COLOR,
    rowheight=35,
    fieldbackground="white",
    font=("Arial", 10)
)

style.configure(
    "Treeview.Heading",
    font=("Arial", 10, "bold")
)


# ============================================================
# HEADER
# ============================================================

header = tk.Frame(
    root,
    bg=HEADER_COLOR,
    height=90
)

header.pack(
    fill="x"
)


tk.Label(
    header,
    text="💰 Expense Tracker",
    font=("Arial", 25, "bold"),
    bg=HEADER_COLOR,
    fg="white"
).pack(
    pady=(15, 2)
)


tk.Label(
    header,
    text="Track and manage your daily expenses easily",
    font=("Arial", 11),
    bg=HEADER_COLOR,
    fg="#D1D5DB"
).pack()


# ============================================================
# DASHBOARD
# ============================================================

dashboard = tk.Frame(
    root,
    bg=BG_COLOR
)

dashboard.pack(
    fill="x",
    padx=25,
    pady=20
)


def create_card(parent, title, value):
    """Create a dashboard card."""

    card = tk.Frame(
        parent,
        bg=CARD_COLOR,
        bd=1,
        relief="solid"
    )

    card.pack(
        side="left",
        expand=True,
        fill="both",
        padx=7
    )

    tk.Label(
        card,
        text=title,
        font=("Arial", 10),
        bg=CARD_COLOR,
        fg="#6B7280"
    ).pack(
        pady=(15, 5)
    )

    value_label = tk.Label(
        card,
        text=value,
        font=("Arial", 20, "bold"),
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    )

    value_label.pack(
        pady=(0, 15)
    )

    return value_label


total_label = create_card(
    dashboard,
    "Total Expense",
    "₹0.00"
)


count_label = create_card(
    dashboard,
    "Number of Expenses",
    "0"
)


highest_label = create_card(
    dashboard,
    "Highest Expense",
    "₹0.00"
)


# ============================================================
# ADD EXPENSE SECTION
# ============================================================

input_frame = tk.LabelFrame(
    root,
    text=" Add New Expense ",
    font=("Arial", 11, "bold"),
    bg=BG_COLOR,
    fg=TEXT_COLOR
)

input_frame.pack(
    fill="x",
    padx=25,
    pady=5
)


# -------------------- TITLE --------------------

tk.Label(
    input_frame,
    text="Title",
    bg=BG_COLOR
).grid(
    row=0,
    column=0,
    padx=10,
    pady=(15, 5),
    sticky="w"
)


title_entry = tk.Entry(
    input_frame,
    width=25,
    font=("Arial", 10)
)

title_entry.grid(
    row=1,
    column=0,
    padx=10,
    pady=(0, 15)
)


# -------------------- AMOUNT --------------------

tk.Label(
    input_frame,
    text="Amount",
    bg=BG_COLOR
).grid(
    row=0,
    column=1,
    padx=10,
    pady=(15, 5),
    sticky="w"
)


amount_entry = tk.Entry(
    input_frame,
    width=18,
    font=("Arial", 10)
)

amount_entry.grid(
    row=1,
    column=1,
    padx=10,
    pady=(0, 15)
)


# -------------------- CATEGORY --------------------

tk.Label(
    input_frame,
    text="Category",
    bg=BG_COLOR
).grid(
    row=0,
    column=2,
    padx=10,
    pady=(15, 5),
    sticky="w"
)


category_box = ttk.Combobox(
    input_frame,
    values=[
        "Food",
        "Transport",
        "Shopping",
        "Education",
        "Entertainment",
        "Bills",
        "Health",
        "Other"
    ],
    state="readonly",
    width=18
)

category_box.grid(
    row=1,
    column=2,
    padx=10,
    pady=(0, 15)
)


# -------------------- DATE --------------------

tk.Label(
    input_frame,
    text="Date",
    bg=BG_COLOR
).grid(
    row=0,
    column=3,
    padx=10,
    pady=(15, 5),
    sticky="w"
)


date_entry = tk.Entry(
    input_frame,
    width=15,
    font=("Arial", 10)
)

date_entry.grid(
    row=1,
    column=3,
    padx=10,
    pady=(0, 15)
)


date_entry.insert(
    0,
    date.today().strftime("%Y-%m-%d")
)


# -------------------- ADD BUTTON --------------------

tk.Button(
    input_frame,
    text="➕ Add Expense",
    command=add_expense,
    bg=BLUE,
    fg="white",
    font=("Arial", 10, "bold"),
    relief="flat",
    padx=15,
    pady=7,
    cursor="hand2"
).grid(
    row=1,
    column=4,
    padx=10,
    pady=(0, 15)
)


# ============================================================
# EXPENSE HISTORY
# ============================================================

history_frame = tk.LabelFrame(
    root,
    text=" Expense History ",
    font=("Arial", 11, "bold"),
    bg=BG_COLOR,
    fg=TEXT_COLOR
)

history_frame.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=15
)


columns = (
    "date",
    "title",
    "category",
    "amount"
)


expense_table = ttk.Treeview(
    history_frame,
    columns=columns,
    show="headings",
    selectmode="browse"
)


expense_table.heading(
    "date",
    text="Date"
)

expense_table.heading(
    "title",
    text="Title"
)

expense_table.heading(
    "category",
    text="Category"
)

expense_table.heading(
    "amount",
    text="Amount"
)


expense_table.column(
    "date",
    width=140,
    anchor="center"
)

expense_table.column(
    "title",
    width=280
)

expense_table.column(
    "category",
    width=180,
    anchor="center"
)

expense_table.column(
    "amount",
    width=150,
    anchor="center"
)


expense_table.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)


# ============================================================
# BUTTONS
# ============================================================

button_frame = tk.Frame(
    root,
    bg=BG_COLOR
)

button_frame.pack(
    fill="x",
    padx=25,
    pady=(0, 20)
)


# Delete Button

tk.Button(
    button_frame,
    text="🗑 Delete Selected",
    command=delete_expense,
    bg=RED,
    fg="white",
    font=("Arial", 10, "bold"),
    relief="flat",
    padx=15,
    pady=8,
    cursor="hand2"
).pack(
    side="left",
    padx=5
)


# Category Summary Button

tk.Button(
    button_frame,
    text="📊 Category Summary",
    command=show_category_summary,
    bg=PURPLE,
    fg="white",
    font=("Arial", 10, "bold"),
    relief="flat",
    padx=15,
    pady=8,
    cursor="hand2"
).pack(
    side="left",
    padx=5
)


# Clear Button

tk.Button(
    button_frame,
    text="↻ Clear",
    command=clear_fields,
    bg=GRAY,
    fg="white",
    font=("Arial", 10, "bold"),
    relief="flat",
    padx=15,
    pady=8,
    cursor="hand2"
).pack(
    side="right",
    padx=5
)


# ============================================================
# START APPLICATION
# ============================================================

expenses = load_expenses()

refresh_table()

update_summary()

title_entry.focus()

root.mainloop()