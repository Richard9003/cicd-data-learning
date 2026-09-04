import csv
from datetime import datetime
from pathlib import Path
import sys

DATA_FILE = Path("data/customers.csv")
REQUIRED_COLUMNS = {
    "customer_id",
    "customer_name",
    "amount",
    "registration_date",
}


def fail(message: str) -> None:
    print(f"VALIDATION FAILED: {message}")
    sys.exit(1)


def main() -> None:
    if not DATA_FILE.exists():
        fail(f"Required file not found: {DATA_FILE}")

    with DATA_FILE.open(mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames is None:
            fail("CSV file has no header row.")

        columns = set(reader.fieldnames)
        missing_columns = REQUIRED_COLUMNS - columns

        if missing_columns:
            fail(
                "Missing required columns: "
                + ", ".join(sorted(missing_columns))
            )

        customer_ids = set()
        row_count = 0

        for row_number, row in enumerate(reader, start=2):
            row_count += 1

            customer_id = row["customer_id"].strip()
            customer_name = row["customer_name"].strip()
            amount_text = row["amount"].strip()
            registration_date = row["registration_date"].strip()

            if not customer_id:
                fail(f"Row {row_number}: customer_id is required.")

            if customer_id in customer_ids:
                fail(
                    f"Row {row_number}: duplicate customer_id "
                    f"'{customer_id}'."
                )

            customer_ids.add(customer_id)

            if not customer_name:
                fail(f"Row {row_number}: customer_name is required.")

            try:
                amount = float(amount_text)
            except ValueError:
                fail(
                    f"Row {row_number}: amount '{amount_text}' "
                    "is not a valid number."
                )

            if amount <= 0:
                fail(f"Row {row_number}: amount must be greater than 0.")

            try:
                datetime.strptime(registration_date, "%Y-%m-%d")
            except ValueError:
                fail(
                    f"Row {row_number}: registration_date "
                    f"'{registration_date}' must use YYYY-MM-DD."
                )

        if row_count == 0:
            fail("CSV file has no data rows.")

        print(
            f"VALIDATION PASSED: {row_count} rows checked; "
            "all data-quality rules passed."
        )


if __name__ == "__main__":
    main()