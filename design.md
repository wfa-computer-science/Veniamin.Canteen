# Canteen Pre-Order System: Design Document

> Complete sections 1–7 **before** you write any code in `canteen.py`.
> Show your teacher at the checkpoint. Section 8 is done at the end.

## 1. Requirements
Copy the requirements from the brief (README.md) and give each an ID (R1, R2 …).

| ID | Requirement |
|---|---|
| R1 | |
| R2 | |

## 2. Data (abstraction)
What records does the system need? List every field and its data type.
*Hint: look at the CSV files and the docstrings in `data_io.py`. Why is money stored in pence?*

| Record | Fields (type) | Notes |
|---|---|---|
| | | |

## 3. Structure chart
At least **two levels** below the top box. Put the requirement IDs next to the boxes that meet them.
Look for jobs that appear more than once (e.g. finding a student), and make them one reusable module.

```
Canteen Pre-Order System  (main)
├──
│   ├──
│   └──
├──
└──
```

## 4. IPO charts
One IPO chart for each of your **two** most important modules.

**Module:**

| Input | Process | Output |
|---|---|---|
| | | |

**Module:**

| Input | Process | Output |
|---|---|---|
| | | |

## 5. Refinement to lines
Take your trickiest module (probably the one that checks an order is allowed).
Write the level 1 steps, then refine them in **OCR Exam Reference Language** until every step is one line of code.

Level 1:

```
function ...

endfunction
```

## 6. Test plan
At least **8 tests**, including normal, boundary and erroneous data. Link each one to a requirement.

| # | Test | Data | Type | Expected | Req |
|---|---|---|---|---|---|
| 1 | | | Normal | | |
| 2 | | | Boundary | | |
| 3 | | | Erroneous | | |

## 7. Trace table
Trace one of your algorithms from section 5 (or the order total) with sample data.

| | | |
|---|---|---|
| | | |

---

## 8. Evaluation (fill in AFTER building)
- Did your code match your design? What did you change, and why?
- Which tests failed the first time? What fixed them?
- Which requirements are fully met, partly met or not met?
