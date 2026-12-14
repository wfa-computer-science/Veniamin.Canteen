"""
test_canteen.py: your tests. Run with:  python3 test_canteen.py

Turn each row of your test plan (design.md section 6) into a test function.
Each test makes its OWN small sample data, so tests never touch the real
CSV files and don't depend on each other.
"""
# from canteen import find_item, ...      <- import your subroutines as you write them
from data_io import money


def sample_data():
    """Small, predictable data for testing. Add to it if you need to."""
    menu = [
        {"item_id": "M01", "name": "Jacket potato", "category": "main", "diet": "V", "price": 260, "stock": 5},
        {"item_id": "D03", "name": "Hot chocolate", "category": "drink", "diet": "V", "price": 120, "stock": 2},
        {"item_id": "S03", "name": "Crisps", "category": "snack", "diet": "VG", "price": 60, "stock": 10},
    ]
    students = [
        {"student_id": "S1", "name": "Amira", "balance": 1000},
        {"student_id": "S2", "name": "Ben", "balance": 380},
    ]
    orders = []
    return menu, students, orders


def test_money():
    """An example test: this one is about the provided money() function."""
    assert money(260) == "£2.60"
    assert money(5) == "£0.05"


# def test_order_total():
#     menu, students, orders = sample_data()
#     assert order_total(menu, ["M01", "S03"]) == 320


# Runs every function whose name starts with test_
if __name__ == "__main__":
    tests = [f for name, f in list(globals().items()) if name.startswith("test_")]
    for test in tests:
        test()
        print("PASS", test.__name__)
    print(f"\nAll {len(tests)} tests passed ✅")
