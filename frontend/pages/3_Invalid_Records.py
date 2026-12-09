import streamlit as st
import pandas as pd

from api import APIError, get_invalid_records, get_uploads

st.set_page_config(page_title="Invalid Records", page_icon="⚠️", layout="wide")
st.title("⚠️ Invalid Records")
st.caption("Review rejected rows and the reasons they failed validation.")

try:
    uploads = get_uploads()
    options = {"All uploads": None}
    options.update({
        f'{u.get("id")} — {u.get("filename", "upload")}': u.get("id")
        for u in uploads
    })
    selection = st.selectbox("Filter by upload", list(options))
    records = get_invalid_records(options[selection])

    st.metric("Invalid records displayed", len(records))
    if records:
        rows = []
        for item in records:
            raw = item.get("raw_data") or {}
            errors = item.get("errors") or []
            rows.append({
                "ID": item.get("id"),
                "Upload ID": item.get("upload_id"),
                "Excel row": item.get("row_number"),
                "Name": raw.get("name"),
                "Email": raw.get("email"),
                "Phone": raw.get("phone"),
                "Date": raw.get("date"),
                "Errors": "; ".join(errors) if isinstance(errors, list) else str(errors),
            })
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
    else:
        st.success("No invalid records found for this selection.")
except APIError as exc:
    st.error(str(exc))
