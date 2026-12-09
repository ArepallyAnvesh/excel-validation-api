
import pandas as pd
import re


REQUIRED_COLUMNS = ["name", "email", "phone", "date"]


def validate_excel_data(df):

    # Normalize column names
    df.columns = [str(col).strip().lower() for col in df.columns]

    # Check required columns
    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    valid_records = []
    invalid_records = []
    seen_emails = set()

    for index, row in df.iterrows():

        errors = []

        name = row["name"]
        email = row["email"]
        phone = row["phone"]
        date = row["date"]

        # Excel row number (header is row 1)
        row_number = index + 2

        # 1. Validate name
        if pd.isna(name) or str(name).strip() == "":
            errors.append("Name is missing")

        # 2. Validate email
        email = "" if pd.isna(email) else str(email).strip().lower()

        if not email:
            errors.append("Email is missing")

        elif not re.match(
            r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$",
            email
        ):
            errors.append("Invalid email format")

        elif email in seen_emails:
            errors.append("Duplicate email")

        else:
            seen_emails.add(email)

        # 3. Validate phone
        if pd.isna(phone):
            phone = ""
        else:
            phone = str(phone).strip()

            if phone.endswith(".0"):
                phone = phone[:-2]

        phone_digits = re.sub(r"\D", "", phone)

        if not phone_digits:
            errors.append("Phone number is missing")

        elif len(phone_digits) != 10:
            errors.append("Phone number must contain 10 digits")

        # 4. Validate date
        parsed_date = pd.to_datetime(date, errors="coerce")

        if pd.isna(date):
            errors.append("Date is missing")

        elif pd.isna(parsed_date):
            errors.append("Invalid date format")

        # Prepare record
        raw_data = {
            "name": None if pd.isna(name) else str(name),
            "email": email,
            "phone": phone,
            "date": None if pd.isna(date) else str(date)
        }

        if errors:
            invalid_records.append({
                "row_number": row_number,
                "raw_data": raw_data,
                "errors": errors
            })

        else:
            valid_records.append({
                "name": str(name).strip(),
                "email": email,
                "phone": phone_digits,
                "date": parsed_date.date().isoformat()
            })

    return valid_records, invalid_records
