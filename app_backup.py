import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="Finance Dashboard", layout="wide")

st.title("💰 Personal Finance Dashboard")

FILE = "transactions.csv"

if os.path.exists(FILE):
    df = pd.read_csv(FILE)
else:
    df = pd.DataFrame(columns=["Type", "Category", "Amount"])

st.sidebar.header("Add Transaction")

transaction_type = st.sidebar.selectbox(
    "Type",
    ["Income", "Expense"]
)

category = st.sidebar.text_input("Category")

amount = st.sidebar.number_input(
    "Amount",
    min_value=0.0,
    step=1.0
)

if st.sidebar.button("Add Transaction"):

    if category and amount > 0:

        new_data = pd.DataFrame(
            [[transaction_type, category, amount]],
            columns=["Type", "Category", "Amount"]
        )

        df = pd.concat([df, new_data], ignore_index=True)
        df.to_csv(FILE, index=False)

        st.sidebar.success("Transaction Added!")

income = df[df["Type"] == "Income"]["Amount"].sum()
expense = df[df["Type"] == "Expense"]["Amount"].sum()
savings = income - expense

col1, col2, col3 = st.columns(3)

col1.metric("Total Income", f"₹{income:,.0f}")
col2.metric("Total Expense", f"₹{expense:,.0f}")
col3.metric("Savings", f"₹{savings:,.0f}")

st.subheader("Transactions")

st.dataframe(df, use_container_width=True)

if not df.empty:

    expense_df = df[df["Type"] == "Expense"]

    if not expense_df.empty:

        st.subheader("Expense Breakdown")

        pie = px.pie(
            expense_df,
            names="Category",
            values="Amount"
        )

        st.plotly_chart(
            pie,
            use_container_width=True
        )

        category_summary = (
            expense_df
            .groupby("Category")["Amount"]
            .sum()
            .reset_index()
        )

        st.subheader("Category Spending")

        bar = px.bar(
            category_summary,
            x="Category",
            y="Amount"
        )

        st.plotly_chart(
            bar,
            use_container_width=True
        )

st.subheader("Download Data")

csv = df.to_csv(index=False)

st.download_button(
    label="Download CSV",
    data=csv,
    file_name="finance_data.csv",
    mime="text/csv"
)