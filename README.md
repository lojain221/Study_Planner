# Study Planner and Grade Tracker

A command-line Python tool for tracking courses, assessment weights and scores, current grades, target grade requirements, `"what-if"` grade scenarios, weekly study schedules, and progress over time.

---

## Project Files

* `Study_Planner_and_Grade_Tracker_.ipynb` — Main Jupyter / Google Colab notebook with the interactive menu, grade tracker, schedule generator, and progress chart.
* `test_planner.py` — Separate test file with 10 `assert` tests covering normal calculations, edge cases, file handling, and invalid inputs.
* `README.md` — Setup, usage, testing, and sample data instructions.

---

## Run in Under 5 Minutes

### 1. Prerequisites
* Python 3.8 or higher
* `matplotlib` (used for plotting cumulative grade progress over time)

### 2. Install Dependencies
```bash
pip install matplotlib
```

### 3. Run the Main Code
* **In Google Colab / Jupyter:** Open `Study_Planner_and_Grade_Tracker_.ipynb` and run the code cells.
* **From a Python script (if exported to `.py`):**
  ```bash
  python study_planner.py
  ```

### 4. Run the Tests
In the same folder as `test_planner.py`, run:
```bash
python test_planner.py
```
If all 10 tests pass, it prints `All 10 tests passed!`.

---

## Features Overview

1. **Add Course:** Create a course with a custom target grade (`0–100`) or use the default (`85.0%`).
2. **Add Assessment Score:** Add graded assessments (quizzes, labs, midterms, finals) with percentage weights and scores (`0–100`), automatically preventing total course weight from exceeding `100%`.
3. **View Grades & Target Requirements:** Shows completed weight, remaining weight, current grade on completed work, weighted points earned out of `100`, and the average score needed on remaining work to reach the target grade.
4. **Run "What-If" Grade Scenario:** Simulates hypothetical scores across upcoming assessments to project the final course grade.
5. **Generate Weekly Study Schedule:** Allocates weekly study hours proportionally based on target-grade gap and remaining weight, then distributes study blocks across the week.
6. **Plot Progress Over Time:** Displays a `matplotlib` line chart of cumulative weighted points across assessments for each course.
7. **Save & Load Data:** Saves course data to `study_planner_data.json` manually or automatically upon exit, with error handling for missing or corrupted files.

---

## Sample Data

To test the program immediately without typing courses manually, save the following as `study_planner_data.json` in the project directory before running the app:

```json
{
  "Programming": {
    "target_grade": 85.0,
    "assessments": [
      {
        "title": "Quiz 1",
        "weight": 15.0,
        "score": 90.0
      },
      {
        "title": "Midterm",
        "weight": 25.0,
        "score": 82.0
      }
    ]
  },
  "Discrete Math": {
    "target_grade": 80.0,
    "assessments": [
      {
        "title": "Homework & Quiz",
        "weight": 30.0,
        "score": 74.0
      }
    ]
  }
}
```

---

## Bonus & Extensions

* **"What-If" Grade Scenarios:** Allows students to test hypothetical scores on remaining coursework before exams take place.
* **Progress Over Time Plot:** Visualizes cumulative weighted grade progression across assessments using `matplotlib`.
* **Priority-Weighted Weekly Study Planner:** Distributes weekly study hours across courses based on target-grade deficit and remaining course weight.
