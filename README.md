# The Epic Team

IntelliGrade is a project for organizing text-based grading. The repository
contains a browser demo and a Python command-line grader.

## Try the browser demo

Open the deployed app: <https://rizzo973.github.io/The-Epic-Team/>

The demo includes a sample World Capitals assignment, an answer key, and
synthetic submissions. You can also create an assignment, import supported text
or document files, review suggested scores, and export a CSV. Refreshing the
page resets the demo.

## Project presentation

[View or download the IntelliGrade presentation](docs/presentations/IntelliGrade_Presentation.pdf).

## Run the Python grader

The command-line grader reads structured `.txt` submissions and a JSON answer
key, then writes question-level results to a CSV. It compares submitted code as
text and **does not execute student code**. Different but correct answers may
need instructor review.

Requirements: Python 3. No third-party packages are needed.

From the repository root, run:

```bash
python grade_submissions.py \
  --submissions assignment-automation-starter/submissions \
  --key assignment-automation-starter/solution_key.json \
  --output results/grades.csv
```

The example submission is in `assignment-automation-starter/submissions/`.
Expected statuses for `DEMO001` are:

| Question | Status | Points |
| --- | --- | ---: |
| Q1 | `matches_key` | 1 |
| Q2 | `review_needed` | 0 |
| Q3 | `missing` | 0 |

Open `results/grades.csv` in a spreadsheet program to review the output. Each
run replaces that generated CSV. A checked-in example report is available at
`results/example-grades.csv`.

## Student submission format

Copy `assignment-automation-starter/student_answer_template.txt`, replace the
student ID and placeholder answers, and save one `.txt` file per student in
`assignment-automation-starter/submissions/`. Keep the `QUESTION:`, `CODE:`,
`END_CODE`, `EXPLANATION:`, and `END_EXPLANATION` markers unchanged. See
`assignment-automation-starter/TESTING_INSTRUCTIONS.txt` for the testing
walkthrough.

## Export answers without grading

To export submitted code and explanations for manual review:

```bash
python export_answers.py \
  --submissions assignment-automation-starter/submissions \
  --output results/answers.csv
```

## Project files

- `index.html` — static browser app used by GitHub Pages.
- `grade_submissions.py` — command-line grader.
- `export_answers.py` — submission-to-CSV exporter.
- `assignment-automation-starter/` — sample questions, answer key, template,
  testing instructions, and demo submission.
- `docs/scrum-meetings/` — project meeting notes, numbered in order.
- `docs/presentations/` — project presentation PDF.
- `results/example-grades.csv` — example grading report.

The solution key is labeled as an example. Review and adapt it before using the
grader for real assignments.
