# Lab 9 – Streamlit Dashboard
# This Streamlit app analyzes patient admission trends over time.

import streamlit as st
import pandas as pd

st.title("Patient Admission Trends Dashboard")

# 1. File upload
uploaded_file = st.file_uploader("Upload your hospital dataset (CSV)", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    # 2. Head and tail of data
    st.subheader("Data Preview")
    st.write("First 5 rows of the data:")
    st.dataframe(df.head())

    st.write("Last 5 rows of the data:")
    st.dataframe(df.tail())

    # 3. Summary statistics
    st.subheader("Summary Statistics")
    st.write(df.describe())

    # 4. Admissions per month
    st.subheader("Admissions Per Month")

    # Convert date column
    df["admission_date"] = pd.to_datetime(df["admission_date"])

    # Extract year-month
    df["Month"] = df["admission_date"].dt.to_period("M")

    # Count admissions
    monthly_counts = df["Month"].value_counts().sort_index()

    st.write("Number of admissions each month:")
    st.write(monthly_counts)

    # 5. Streamlit bar chart (no matplotlib)
    st.subheader("Monthly Admissions Chart")

    monthly_df = monthly_counts.to_frame(name="Admissions")
    monthly_df.index = monthly_df.index.astype(str)

    st.bar_chart(monthly_df)

else:
    st.write("Please upload a CSV file to start.")
