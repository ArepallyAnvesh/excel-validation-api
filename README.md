# Excel Data Validation System

A web-based Excel Data Validation System built using **Python, FastAPI, Streamlit, MySQL, and Pandas**. The application allows users to upload Excel files, validate records, identify invalid data, and store valid and invalid records separately in a MySQL database.

## Project Overview

The main objective of this project is to automate Excel data validation and reduce manual errors.

Users can upload `.xlsx` files through the Streamlit frontend. The FastAPI backend processes the uploaded Excel file using Pandas, validates the records, and stores the results in MySQL.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| Streamlit | Frontend dashboard |
| MySQL | Database management |
| SQLAlchemy | Database ORM |
| Pandas | Excel file processing |
| Pydantic | Data validation |
| OpenPyXL | Excel file reading |
| Pytest | API and unit testing |

## Project Features

- Upload Excel files (`.xlsx`).
- Validate required columns.
- Identify missing values.
- Validate email formats.
- Validate 10-digit phone numbers.
- Detect duplicate email addresses.
- Validate date formats.
- Store valid records in MySQL.
- Store invalid records with error descriptions.
- Retrieve all valid records.
- Retrieve invalid records.
- Create, update, and delete valid records.
- View upload history.
- Generate validation summary reports.
- Interactive Streamlit dashboard.

## Project Structure

```text
excel-validation-api/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── upload.py
│   │   └── records.py
│   │
│   └── services/
│       └── validation.py
│
├── frontend/
│   ├── api.py
│   ├── dashboard.py
│   └── pages/
│       ├── 1_Upload_Excel.py
│       ├── 2_Valid_Records.py
│       ├── 3_Invalid_Records.py
│       └── 4_Upload_History.py
│
├── tests/
│   ├── test_validation.py
│   └── test_api.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Database Design

The application uses three main MySQL tables:

**1. uploads**
- id
- filename
- total_records
- valid_records
- invalid_records
- uploaded_at

**2. valid_records**
- id
- upload_id
- name
- email
- phone
- date

**3. invalid_records**
- id
- upload_id
- row_number
- raw_data
- errors

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd excel-validation-api
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the database

Create a MySQL database:

```sql
CREATE DATABASE excel_validation_db;
```

Create a `.env` file in the project root:

```env
DATABASE_URL=mysql+pymysql://USERNAME:PASSWORD@localhost:3306/excel_validation_db
```

Replace the username and password with your own MySQL credentials. URL-encode special characters in the password when necessary.

### 5. Start the FastAPI backend

```bash
python -m uvicorn app.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Swagger API documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Start the Streamlit frontend

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run frontend/dashboard.py
```

The frontend will open in your browser.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| GET | `/db-check` | Check database connection |
| POST | `/upload-excel` | Upload and validate Excel |
| GET | `/uploads` | Retrieve upload history |
| GET | `/valid-records` | Retrieve all valid records |
| GET | `/valid-records/{record_id}` | Retrieve one valid record |
| POST | `/valid-records` | Create a valid record |
| PUT | `/valid-records/{record_id}` | Update a valid record |
| DELETE | `/valid-records/{record_id}` | Delete a valid record |
| GET | `/invalid-records` | Retrieve invalid records |
| GET | `/invalid-records/{upload_id}` | Retrieve invalid records by upload |
| GET | `/validation-summary` | View validation summary |

## Testing

Run validation unit tests:

```bash
python -m pytest tests/test_validation.py -v
```

Run API tests:

```bash
python -m pytest tests/test_api.py -v
```

## Application Workflow

1. User uploads an Excel file.
2. FastAPI receives the uploaded file.
3. Pandas reads the Excel data.
4. Validation service checks each record.
5. Valid and invalid records are separated.
6. SQLAlchemy stores the records in MySQL.
7. Streamlit displays records and validation reports.

## Future Enhancements

- Deploy the application to cloud platforms.
- Add user authentication and authorization.
- Support additional Excel formats.
- Add downloadable validation reports.
- Add advanced data quality analytics.
- Integrate AI-based data anomaly detection.

## Author

**Python Backend Development Project**

Technologies: Python | FastAPI | Streamlit | MySQL | Pandas | SQLAlchemy
