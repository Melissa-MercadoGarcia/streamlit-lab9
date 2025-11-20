# Lab 9 – Streamlit Dashboard
# This Streamlit app analyzes patient admission trends over time.

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title
st.title("Patient Admission Trends Dashboard")

# 1. File Upload
# Allows the user to upload the hospital data
uploaded_file = st.file_uploader("Upload your hospital dataset (CSV)", type=["csv"])

if uploaded_file is not None:

    # Read file into a DataFrame
    df = pd.read_csv(uploaded_file)

    # 2. Show head and tail
    st.subheader("Data Preview")
    st.write("First 5 rows of the data:")
    st.dataframe(df.head())

    st.write("Last 5 rows of the data:")
    st.dataframe(df.tail())

    # 3. Summary statistics on numerical columns
    st.subheader("Summary Statistics")
    st.write(df.describe())

    # 4. Admissions per month
    st.subheader("Admissions Per Month")

    # Convert to datetime (assumes column is 'admission_date')
    # If your file has a different column name, tell me and I'll fix it.
    df["admission_date"] = pd.to_datetime(df["admission_date"])

    # Extract Month-Year
    df["Month"] = df["admission_date"].dt.to_period("M")

    # Count admissions per month
    monthly_counts = df["Month"].value_counts().sort_index()

    st.write("Number of admissions each month:")
    st.write(monthly_counts)

    # 5. Bar chart of monthly admissions
    st.subheader("Monthly Admissions Chart")

    fig, ax = plt.subplots()
    monthly_counts.plot(kind="bar", ax=ax)

    ax.set_title("Admissions Per Month")
    ax.set_xlabel("Month")
    ax.set_ylabel("Admissions")

    # Display chart
    st.pyplot(fig)

else:
    st.write("Please upload a CSV file to start.")
