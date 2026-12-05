# Grade Checker
**Name:** Kukua Eshun
**Cohort:** A
**Chosen Brief:** Grade Checker
## How to run the Python Program
1. Download the main.py file from this repository.
2. Open the file using Python IDLE.
3. Press F5 to run the program.
4. Enter your Mathematics, Computing and FDE scores.
5. View the grades, average score and overall verdict.

## Testing Results

The same five test inputs were used in the Python program and the web application to compare their outputs.

| Test | Mathematics | Computing | FDE | Python Output | Web App Output | Match? |
|---|---|---|---|---|---|---|
| 1 | 85 | 75 | 65 | A-Pass, B-Pass, C-Pass, Average: 75.0, Overall: Pass | A-Pass, B-Pass, C-Pass, Average: 75.0, Overall: Pass | Yes |
| 2 | 80 | 70 | 60 | A-Pass, B-Pass, C-Pass, Average: 70.0, Overall: Pass | A-Pass, B-Pass, C-Pass, Average: 70.0, Overall: Pass | Yes |
| 3 | 45 | 55 | 49 | F-Fail, D-Pass, F-Fail, Average: 49.67, Overall: Fail | F-Fail, D-Pass, F-Fail, Average: 49.67, Overall: Fail | Yes |
| 4 | 0 | 100 | 50 | F-Fail, A-Pass, D-Pass, Average: 50.0, Overall: Fail | F-Fail, A-Pass, D-Pass, Average: 50.0, Overall: Fail | Yes |
| 5 | 105 | 70 | 60 | Invalid score warning | Invalid score warning | Yes |
## Application link
[Open Grade Checker](https://kceshun.github.io/give-code-face/index.html)

## Part 3: Reflection
All the grading conditions, average calculations and validation checks remained. However, instead of typing scores into Python, the scores can be entered directly on the web page. During testing, I discovered that the app still used Mathematics scores, giving Computing A instead of B, unlike my corrected Python. The duplicate FDE input originated from my Python code and was not added by the AI itself, so it didn’t add any unnecessary features. Lecturers and students would have access to this app. Before giving the app to them, I would allow users to choose the grading system used by their school.
