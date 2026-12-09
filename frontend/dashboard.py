import streamlit as st
import pandas as pd

from api import APIError, get_summary, get_uploads

st.set_page_config(
    page_title="Excel Validation | Dashboard",
    page_icon="📊",
    layout="wide",
)

st.title("📊 Excel Validation Dashboard")
st.caption("Monitor Excel uploads, data quality, and validation results.")

if st.button("↻ Refresh dashboard"):
    st.rerun()

try:
    summary = get_summary()
    uploads = get_uploads()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total uploads", summary.get("total_uploads", 0))
    c2.metric("Total records", summary.get("total_records", 0))
    c3.metric("Valid records", summary.get("valid_records", 0))
    c4.metric("Invalid records", summary.get("invalid_records", 0))

    st.subheader("Validation performance")
    valid_pct = float(summary.get("success_percentage", 0))
    invalid_pct = float(summary.get("failure_percentage", 0))
    st.progress(max(0, min(100, int(round(valid_pct)))) / 100)
    p1, p2 = st.columns(2)
    p1.metric("Success rate", f"{valid_pct:.2f}%")
    p2.metric("Failure rate", f"{invalid_pct:.2f}%")

    st.subheader("Recent uploads")
    if uploads:
        df = pd.DataFrame(uploads)
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("No Excel uploads have been recorded yet.")

except APIError as exc:
    st.error(str(exc))
