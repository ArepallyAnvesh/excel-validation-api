import streamlit as st
from api import APIError, upload_excel

st.set_page_config(page_title="Upload Excel", page_icon="📤", layout="wide")
st.title("📤 Upload Excel Dataset")
st.write("Upload an `.xlsx` file. The FastAPI backend validates and stores its records.")

uploaded_file = st.file_uploader(
    "Choose an Excel file",
    type=["xlsx"],
    help="The workbook must contain: name, email, phone, date."
)

with st.expander("Expected Excel columns"):
    st.code("name | email | phone | date", language="text")
    st.caption("Column names are case-insensitive. All four columns are required.")

if uploaded_file and st.button("Upload and validate", type="primary"):
    with st.spinner("Uploading and validating your Excel file..."):
        try:
            result = upload_excel(uploaded_file)
            st.success(result.get("message", "Upload completed."))
            a, b, c, d = st.columns(4)
            a.metric("Upload ID", result.get("upload_id", "-"))
            b.metric("Total rows", result.get("total_records", 0))
            c.metric("Valid rows", result.get("valid_records_count", 0))
            d.metric("Invalid rows", result.get("invalid_records_count", 0))
            st.json(result)
        except APIError as exc:
            st.error(str(exc))
