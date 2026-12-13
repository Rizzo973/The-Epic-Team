"Export student answers to a CSV for manual review."

import argparse
import csv
from pathlib import Path

from grade_submissions import parse_submission


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--submissions", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("results/answers.csv"))
    args = parser.parse_args()

    submissions = sorted(args.submissions.glob("*.txt"))
    if not submissions:
        parser.error(f"No .txt submissions found in {args.submissions}")

    rows = []
    failed_files = 0

    for submission in submissions:
        try:
            student_id, answers = parse_submission(submission)
        except (ValueError, OSError) as error:
            print(f"Skipped {submission.name}: {error}")
            failed_files += 1
            continue

        for question_id, answer in answers.items():
            rows.append({"student_id": student_id, "question_id": question_id, "code": answer["code"], "explanation": answer["explanation"],})

    if failed_files == len(submissions):
        parser.exit(1, "No submissions could be read. No CSV was written.\n")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    columns = ["student_id", "question_id", "code", "explanation"]
    with args.output.open("w", encoding="utf-8-sig", newline="") as output_file:
        writer = csv.DictWriter(output_file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} answers to {args.output}. Skipped {failed_files} file(s).")
    if failed_files:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
