import streamlit as st
import pandas as pd
from datetime import date

from api import (
    APIError, get_valid_records, get_uploads,
    create_valid_record, update_valid_record, delete_valid_record
)

st.set_page_config(page_title="Valid Records", page_icon="✅", layout="wide")
st.title("✅ Valid Records")
st.caption("View, add, update, and delete records stored by the API.")

try:
    records = get_valid_records()
    uploads = get_uploads()
    if records:
        st.dataframe(pd.DataFrame(records), use_container_width=True, hide_index=True)
    else:
        st.info("No valid records found.")

    st.divider()
    st.subheader("Add a valid record")
    upload_options = {
        f'{u.get("id")} — {u.get("filename", "upload")}': u.get("id")
        for u in uploads
    }
    if not upload_options:
        st.warning("Upload an Excel file first. A valid upload ID is required.")
    else:
        with st.form("create_record"):
            selected_upload = st.selectbox("Upload", list(upload_options))
            name = st.text_input("Name")
            email = st.text_input("Email")
            phone = st.text_input("10-digit phone")
            record_date = st.date_input("Date", value=date.today())
            submitted = st.form_submit_button("Create record")
            if submitted:
                payload = {
                    "upload_id": upload_options[selected_upload],
                    "name": name.strip(),
                    "email": email.strip(),
                    "phone": phone.strip(),
                    "date": record_date.isoformat(),
                }
                try:
                    result = create_valid_record(payload)
                    st.success(result.get("message", "Record created."))
                    st.rerun()
                except APIError as exc:
                    st.error(str(exc))

    st.divider()
    st.subheader("Update or delete a record")
    record_ids = [r.get("id") for r in records if r.get("id") is not None]
    if record_ids:
        selected_id = st.selectbox("Select record ID", record_ids)
        selected = next(r for r in records if r.get("id") == selected_id)
        upload_ids = [u.get("id") for u in uploads]
        with st.form("update_record"):
            current_upload = selected.get("upload_id")
            upload_index = upload_ids.index(current_upload) if current_upload in upload_ids else 0
            new_upload_id = st.selectbox("Upload ID", upload_ids, index=upload_index)
            new_name = st.text_input("Name", value=str(selected.get("name", "")))
            new_email = st.text_input("Email", value=str(selected.get("email", "")))
            new_phone = st.text_input("Phone", value=str(selected.get("phone", "")))
            try:
                current_date = date.fromisoformat(str(selected.get("date"))[:10])
            except (ValueError, TypeError):
                current_date = date.today()
            new_date = st.date_input("Date", value=current_date, key="edit_date")
            update_clicked = st.form_submit_button("Save changes")
            if update_clicked:
                payload = {
                    "upload_id": new_upload_id,
                    "name": new_name.strip(),
                    "email": new_email.strip(),
                    "phone": new_phone.strip(),
                    "date": new_date.isoformat(),
                }
                try:
                    result = update_valid_record(selected_id, payload)
                    st.success(result.get("message", "Record updated."))
                    st.rerun()
                except APIError as exc:
                    st.error(str(exc))

        if st.button("Delete selected record", type="secondary"):
            try:
                result = delete_valid_record(selected_id)
                st.success(result.get("message", "Record deleted."))
                st.rerun()
            except APIError as exc:
                st.error(str(exc))
    else:
        st.caption("There are no records available to update or delete.")

except APIError as exc:
    st.error(str(exc))
