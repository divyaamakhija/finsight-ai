import streamlit as st
import pandas as pd
import plotly.express as px
import os
from datetime import date

st.set_page_config(
    page_title="Finance Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Finance Analytics Dashboard")
st.markdown("Track income, expenses, and financial performance.")

FILE = "transactions.csv"

columns = ["Date", "Type", "Category", "Amount"]

if os.path.exists(FILE):
    df = pd.read_csv(FILE)

    if "Date" not in df.columns:
        df["Date"] = date.today()

else:
    df = pd.DataFrame(columns=columns)

st.sidebar.header("Add Transaction")

transaction_date = st.sidebar.date_input(
    "Date",
    value=date.today()
)

transaction_type = st.sidebar.selectbox(
    "Transaction Type",
    ["Income", "Expense"]
)

categories = [
    "Salary",
    "Freelance",
    "Food",
    "Transport",
    "Shopping",
    "Entertainment",
    "Bills",
    "Healthcare",
    "Investment",
    "Other"
]

category = st.sidebar.selectbox(
    "Category",
    categories
)

amount = st.sidebar.number_input(
    "Amount (₹)",
    min_value=0.0,
    step=100.0
)

if st.sidebar.button("Add Transaction"):

    if amount > 0:

        new_row = pd.DataFrame(
            [[transaction_date, transaction_type, category, amount]],
            columns=columns
        )

        df = pd.concat([df, new_row], ignore_index=True)

        df.to_csv(FILE, index=False)

        st.sidebar.success("Transaction Added Successfully!")

income = df[df["Type"] == "Income"]["Amount"].sum()
expense = df[df["Type"] == "Expense"]["Amount"].sum()
savings = income - expense

c1, c2, c3 = st.columns(3)

c1.metric("Total Income", f"₹{income:,.0f}")
c2.metric("Total Expense", f"₹{expense:,.0f}")
c3.metric("Net Savings", f"₹{savings:,.0f}")

st.divider()

st.subheader("Transaction Records")

st.dataframe(
    df.sort_index(ascending=False),
    width="stretch"
)

if not df.empty:

    expense_df = df[df["Type"] == "Expense"]

    if not expense_df.empty:

        st.subheader("Expense Distribution")

        pie_chart = px.pie(
            expense_df,
            names="Category",
            values="Amount",
            hole=0.4
        )

        st.plotly_chart(
            pie_chart,
            width="stretch"
        )

        category_summary = (
            expense_df.groupby("Category")["Amount"]
            .sum()
            .reset_index()
        )

        st.subheader("Expense by Category")

        bar_chart = px.bar(
            category_summary,
            x="Category",
            y="Amount"
        )

        st.plotly_chart(
            bar_chart,
            width="stretch"
        )

        top_category = category_summary.sort_values(
            by="Amount",
            ascending=False
        ).iloc[0]

        st.info(
            f"Highest spending category: "
            f"{top_category['Category']} "
            f"(₹{top_category['Amount']:,.0f})"
        )

st.divider()

st.subheader("Export Data")

csv = df.to_csv(index=False)

st.download_button(
    "Download CSV Report",
    csv,
    "finance_report.csv",
    "text/csv"
)