
import pytest
import pandas as pd

from app.services.validation import validate_excel_data


# Test 1: All records are valid
def test_valid_records():

    df = pd.DataFrame({
        "name": ["Anvesh", "Kiran"],
        "email": ["anvesh@gmail.com", "kiran@gmail.com"],
        "phone": ["9876543210", "9876543211"],
        "date": ["2026-12-09", "2026-12-10"]
    })

    valid, invalid = validate_excel_data(df)

    assert len(valid) == 2
    assert len(invalid) == 0


# Test 2: Invalid email
def test_invalid_email():

    df = pd.DataFrame({
        "name": ["Rahul"],
        "email": ["rahulgmail.com"],
        "phone": ["9876543210"],
        "date": ["2026-12-09"]
    })

    valid, invalid = validate_excel_data(df)

    assert len(valid) == 0
    assert len(invalid) == 1
    assert "Invalid email format" in invalid[0]["errors"]


# Test 3: Invalid phone number
def test_invalid_phone():

    df = pd.DataFrame({
        "name": ["Priya"],
        "email": ["priya@gmail.com"],
        "phone": ["98765"],
        "date": ["2026-12-09"]
    })

    valid, invalid = validate_excel_data(df)

    assert len(valid) == 0
    assert len(invalid) == 1
    assert "Phone number must contain 10 digits" in invalid[0]["errors"]


# Test 4: Duplicate email
def test_duplicate_email():

    df = pd.DataFrame({
        "name": ["Anvesh", "Kiran"],
        "email": ["same@gmail.com", "same@gmail.com"],
        "phone": ["9876543210", "9876543211"],
        "date": ["2026-12-09", "2026-12-10"]
    })

    valid, invalid = validate_excel_data(df)

    assert len(valid) == 1
    assert len(invalid) == 1
    assert "Duplicate email" in invalid[0]["errors"]


# Test 5: Missing required columns
def test_missing_columns():

    df = pd.DataFrame({
        "name": ["Anvesh"],
        "email": ["anvesh@gmail.com"]
    })

    with pytest.raises(ValueError):
        validate_excel_data(df)
