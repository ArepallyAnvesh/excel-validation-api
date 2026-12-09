import streamlit as st
import pandas as pd

from api import APIError, get_uploads

st.set_page_config(page_title="Upload History", page_icon="🗂️", layout="wide")
st.title("🗂️ Excel Upload History")

try:
    uploads = get_uploads()
    st.metric("Total uploads", len(uploads))
    if uploads:
        df = pd.DataFrame(uploads)
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.subheader("Records per upload")
        chart_df = df.set_index("filename")[["valid_records", "invalid_records"]]
        st.bar_chart(chart_df)
    else:
        st.info("No upload history available.")
except APIError as exc:
    st.error(str(exc))
