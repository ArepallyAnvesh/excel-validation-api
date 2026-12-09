import requests

API_URL = "http://127.0.0.1:8000"
TIMEOUT = 30


class APIError(Exception):
    pass


def _request(method, path, **kwargs):
    try:
        response = requests.request(
            method, f"{API_URL}{path}", timeout=TIMEOUT, **kwargs
        )
        if not response.ok:
            try:
                detail = response.json().get("detail", response.text)
            except ValueError:
                detail = response.text
            raise APIError(f"API returned {response.status_code}: {detail}")
        if response.status_code == 204 or not response.content:
            return None
        return response.json()
    except requests.ConnectionError as exc:
        raise APIError(
            "Cannot connect to FastAPI. Start the backend with "
            "`python -m uvicorn app.main:app --reload`."
        ) from exc
    except requests.Timeout as exc:
        raise APIError("The API request timed out.") from exc


def get_summary():
    return _request("GET", "/validation-summary")


def get_uploads():
    data = _request("GET", "/uploads")
    return data.get("uploads", []) if isinstance(data, dict) else data


def get_valid_records():
    data = _request("GET", "/valid-records")
    if isinstance(data, dict):
        return data.get("records", [])
    return data or []


def get_invalid_records(upload_id=None):
    path = f"/invalid-records/{upload_id}" if upload_id else "/invalid-records"
    data = _request("GET", path)
    if isinstance(data, dict):
        return data.get("records", [])
    return data or []


def upload_excel(uploaded_file):
    return _request(
        "POST",
        "/upload-excel",
        files={
            "file": (
                uploaded_file.name,
                uploaded_file.getvalue(),
                uploaded_file.type or
                "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )
        },
    )


def create_valid_record(payload):
    return _request("POST", "/valid-records", json=payload)


def update_valid_record(record_id, payload):
    return _request("PUT", f"/valid-records/{record_id}", json=payload)


def delete_valid_record(record_id):
    return _request("DELETE", f"/valid-records/{record_id}")
