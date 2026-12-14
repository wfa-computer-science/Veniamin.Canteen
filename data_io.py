"""
data_io.py: loading and saving the canteen data.

This module is PROVIDED for you. You don't need to change it, but you do
need to read the docstrings so you know what each function gives you.

All money is stored as a whole number of PENCE (e.g. 260 means £2.60).
That avoids floating-point rounding errors: try 0.1 + 0.2 in Python!
"""
import csv


def load_menu(filename="menu.csv"):
    """Return a list of item records (dictionaries) with the keys:
    item_id, name, category ("main"/"snack"/"drink"), diet ("V", "VG" or ""),
    price (int, pence), stock (int)."""
    menu = []
    with open(filename, newline="") as f:
        for row in csv.DictReader(f):
            row["price"] = int(row["price"])
            row["stock"] = int(row["stock"])
            menu.append(row)
    return menu


def load_students(filename="students.csv"):
    """Return a list of student records with the keys:
    student_id, name, balance (int, pence)."""
    students = []
    with open(filename, newline="") as f:
        for row in csv.DictReader(f):
            row["balance"] = int(row["balance"])
            students.append(row)
    return students


def load_orders(filename="orders.csv"):
    """Return a list of order records with the keys:
    student_id, items (a list of item_ids), total (int, pence)."""
    orders = []
    with open(filename, newline="") as f:
        for row in csv.DictReader(f):
            row["items"] = row["items"].split(";") if row["items"] else []
            row["total"] = int(row["total"])
            orders.append(row)
    return orders


def save_menu(menu, filename="menu.csv"):
    """Write the menu (including updated stock levels) back to the file."""
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["item_id", "name", "category", "diet", "price", "stock"])
        writer.writeheader()
        writer.writerows(menu)


def save_students(students, filename="students.csv"):
    """Write the students (including updated balances) back to the file."""
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["student_id", "name", "balance"])
        writer.writeheader()
        writer.writerows(students)


def save_orders(orders, filename="orders.csv"):
    """Write today's orders back to the file."""
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["student_id", "items", "total"])
        writer.writeheader()
        for order in orders:
            writer.writerow({"student_id": order["student_id"],
                             "items": ";".join(order["items"]),
                             "total": order["total"]})


def money(pence):
    """Format a number of pence as pounds, e.g. money(260) returns '£2.60'."""
    return f"£{pence // 100}.{pence % 100:02d}"
