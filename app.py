import streamlit as st
import pandas as pd
from detector import analyze_logs
from database import create_database, save_logs, get_logs

create_database()

st.set_page_config(
    page_title="Smart Log Analyzer",
    page_icon="🔎"
)

st.title("🔎 Smart Log Analyzer")
st.write("Upload a CSV file to detect unusual logs.")

file = st.file_uploader(
    "Upload CSV file",
    type=["csv"]
)

if file is not None:

    data = pd.read_csv(file)

    st.subheader("Uploaded Logs")
    st.dataframe(data)

    if st.button("Analyze Logs"):

        try:

            result = analyze_logs(data)

            save_logs(result)

            total = len(result)
            flagged = int(result["flagged"].sum())
            normal = total - flagged

            st.success("Analysis completed successfully!")

            col1, col2, col3 = st.columns(3)

            col1.metric("Total Logs", total)
            col2.metric("Flagged Logs", flagged)
            col3.metric("Normal Logs", normal)

            st.subheader("Analysis Results")

            st.dataframe(
                result[
                    [
                        "timestamp",
                        "ip_address",
                        "status",
                        "message",
                        "anomaly_score",
                        "flagged",
                        "reason"
                    ]
                ]
            )

            st.subheader("🚩 Flagged Logs")

            flagged_logs = result[
                result["flagged"] == True
            ]

            if len(flagged_logs) > 0:
                st.dataframe(flagged_logs)
            else:
                st.success("No anomalies found.")

        except Exception as e:
            st.error("Error: " + str(e))

st.divider()

st.subheader("💾 Stored Logs")

stored = get_logs()

if len(stored) > 0:
    st.dataframe(stored)
else:
    st.info("No stored logs yet.")