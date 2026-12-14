"""
canteen.py: Sixth Form Canteen Pre-Order System

Build this FROM YOUR DESIGN (design.md):
  * every bottom-level box on your structure chart becomes a subroutine here
  * write the numbered refinement steps as comments first, then the code
  * pass menu / students / orders into your subroutines as parameters,
    so you can test them with small sample data in test_canteen.py

Run it with:  python3 canteen.py
"""
from data_io import (load_menu, load_students, load_orders,
                     save_menu, save_students, save_orders, money)


# Your subroutines go here, in the order you build them (bottom-up).


def main():
    """The top box of your structure chart."""
    menu = load_menu()
    students = load_students()
    orders = load_orders()

    print(f"Loaded {len(menu)} menu items and {len(students)} students.")
    print("The first item is", menu[0]["name"], "at", money(menu[0]["price"]))
    # Replace the two lines above with your menu loop.


if __name__ == "__main__":
    main()
