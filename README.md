# Mini Project: Canteen Pre-Order System

> **Getting started:** click **Use this template → Create a new repository**, then in *your* new repo click **Code → Codespaces → Create codespace on main**. It opens with this README and your design document ready. Nothing to install.
>
> Save your work often: **Source Control** (left sidebar) → type a message → **Commit** → **Sync changes**.

## The brief

> *"The lunch queue is twenty minutes long and half the sixth form miss their food. I want students to pre-order by 11 o'clock and just collect. I need to know what to cook, who's collecting what, and how much we took. And I'm not giving anyone food they can't pay for."*
> (Canteen manager)

### Requirements
1. Show today's menu with prices, diet labels (V / VG) and how many of each item are left.
2. A student identifies themselves with their student ID.
3. A student places **one order per day** of **1 to 3 items**. They can't order more of an item than are left.
4. The total is taken from the student's balance. Refuse the order if they can't afford it.
5. A student can view their order, or cancel it for a full refund (and the stock goes back).
6. A kitchen report shows how many of each item to make, a collection list (who gets what), and today's takings.
7. Everything is saved to file so nothing is lost when the program closes.

## What's in the folder

| File | What it is |
|---|---|
| `README.md` | This brief |
| `design.md` | **Your design document.** Fill it in first. |
| `canteen.py` | Your program. Start it only after the design checkpoint. |
| `test_canteen.py` | Your tests: one test function per row of your test plan |
| `data_io.py` | **Provided.** Loads and saves the CSV files, plus `money()` for printing pence as £. Read the docstrings. |
| `menu.csv`, `students.csv`, `orders.csv` | The data |

## Hour 1: Design (no code!)

Fill in `design.md` sections 1–7:
1. Requirements (R1–R7)
2. Data: the records and fields
3. Structure chart: at least two levels
4. IPO charts for your two most important modules
5. Refinement to lines in OCR Exam Reference Language for your trickiest module
6. Test plan: at least 8 tests, with normal, boundary and erroneous data
7. A trace table for one algorithm

**Checkpoint:** show your teacher before you start coding.

## Hour 2: Build and test (bottom-up)

Suggested order: build each module, test it, then move on.
1. Find helpers (find a student, find an item, find an order)
2. Show the menu → R1
3. Order total → test it
4. Validate an order → test every rule, especially the boundaries
5. Place an order → R3, R4
6. View / cancel → R5
7. Kitchen report → R6
8. `main()`: the menu loop that ties it all together, saving after every change → R7

Run your program:   `python3 canteen.py`
Run your tests:     `python3 test_canteen.py`

> Your data files change every time you run the program. To reset them to the originals, run:
> `git checkout -- menu.csv students.csv orders.csv`
>
> **Tip:** open `design.md` and press **Ctrl+Shift+V** to see your tables and charts formatted.

## Success criteria

| Level | You have… |
|---|---|
| **Working** | A complete design, plus R1–R4 working and tested |
| **Secure** | All of R1–R7, with at least 8 passing tests |
| **Excellent** | Everything above, plus one or more extensions, and a completed evaluation (design.md section 8) |

## Extensions
- **Diet filter:** show only V or VG items.
- **Meal deal:** a main + snack + drink costs £3.50 (if that's cheaper).
- **Low stock warning** in the kitchen report when 3 or fewer of an item are left.
- **Order cut-off:** refuse orders after 11:00 (look up the `datetime` module).
- **Top-up:** let a student add money to their balance (validate the amount!).
