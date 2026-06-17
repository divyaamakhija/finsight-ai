import streamlit as st
import pandas as pd
import plotly.express as px
import os
from datetime import date

st.set_page_config(
    page_title="FinSight AI",
    page_icon="💎",
    layout="wide"
)

st.markdown("""
<style>
.main-title{
    text-align:center;
    font-size:55px;
    font-weight:bold;
    background: linear-gradient(90deg,#00C6FF,#0072FF);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}

.subtitle{
    text-align:center;
    color:gray;
    font-size:18px;
    margin-bottom:25px;
}

.card{
    padding:20px;
    border-radius:15px;
    background: rgba(255,255,255,0.08);
    border:1px solid rgba(255,255,255,0.1);
    text-align:center;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">💎 FinSight AI</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="subtitle">Personal Finance Intelligence Platform</div>',
    unsafe_allow_html=True
)

FILE = "transactions.csv"

columns = ["Date","Type","Category","Amount"]

if os.path.exists(FILE):
    df = pd.read_csv(FILE)

    if "Date" not in df.columns:
        df["Date"] = date.today()
else:
    df = pd.DataFrame(columns=columns)

st.sidebar.title("➕ Add Transaction")

transaction_date = st.sidebar.date_input(
    "Date",
    value=date.today()
)

transaction_type = st.sidebar.selectbox(
    "Type",
    ["Income","Expense"]
)

category = st.sidebar.selectbox(
    "Category",
    [
        "Salary",
        "Freelance",
        "Food",
        "Shopping",
        "Transport",
        "Entertainment",
        "Bills",
        "Healthcare",
        "Investment",
        "Other"
    ]
)

amount = st.sidebar.number_input(
    "Amount (₹)",
    min_value=0.0,
    step=100.0
)

if st.sidebar.button("Add Transaction"):

    if amount > 0:

        new_row = pd.DataFrame(
            [[transaction_date,transaction_type,category,amount]],
            columns=columns
        )

        df = pd.concat(
            [df,new_row],
            ignore_index=True
        )

        df.to_csv(FILE,index=False)

        st.sidebar.success("Transaction Added!")

income = df[df["Type"]=="Income"]["Amount"].sum()
expense = df[df["Type"]=="Expense"]["Amount"].sum()
savings = income - expense

if income > 0:
    score = min(
        100,
        int((savings/income)*100)
    )
else:
    score = 0

col1,col2,col3,col4 = st.columns(4)

col1.metric(
    "💰 Income",
    f"₹{income:,.0f}"
)

col2.metric(
    "💸 Expenses",
    f"₹{expense:,.0f}"
)

col3.metric(
    "🏦 Savings",
    f"₹{savings:,.0f}"
)

col4.metric(
    "📈 Health Score",
    f"{score}/100"
)

st.divider()

left,right = st.columns(2)

with left:

    st.subheader("🍩 Spending Distribution")

    expense_df = df[df["Type"]=="Expense"]

    if not expense_df.empty:

        pie = px.pie(
            expense_df,
            names="Category",
            values="Amount",
            hole=0.55
        )

        st.plotly_chart(
            pie,
            use_container_width=True
        )

with right:

    st.subheader("📊 Category Analysis")

    if not expense_df.empty:

        summary = (
            expense_df
            .groupby("Category")["Amount"]
            .sum()
            .reset_index()
        )

        bar = px.bar(
            summary,
            x="Category",
            y="Amount"
        )

        st.plotly_chart(
            bar,
            use_container_width=True
        )

st.divider()

st.subheader("🤖 AI Insights")

if income > 0:

    savings_rate = (savings/income)*100

    if savings_rate >= 60:
        st.success(
            "Excellent financial discipline. Your savings rate is outstanding."
        )

    elif savings_rate >= 30:
        st.info(
            "Good savings habits. Continue maintaining your spending patterns."
        )

    else:
        st.warning(
            "Your savings rate is low. Consider reducing discretionary expenses."
        )

if not expense_df.empty:

    summary = (
        expense_df
        .groupby("Category")["Amount"]
        .sum()
        .reset_index()
    )

    highest = summary.sort_values(
        by="Amount",
        ascending=False
    ).iloc[0]

    st.info(
        f"Highest spending category: {highest['Category']} (₹{highest['Amount']:,.0f})"
    )

st.divider()

st.subheader("🏆 Achievement Badges")

if score >= 80:
    st.success("🥇 Savings Master")

elif score >= 50:
    st.success("🥈 Budget Keeper")

else:
    st.warning("🥉 Finance Starter")

st.divider()

st.subheader("📝 Transaction History")

st.dataframe(
    df.sort_index(ascending=False),
    use_container_width=True
)

csv = df.to_csv(index=False)

st.download_button(
    "⬇ Download Financial Report",
    csv,
    "finance_report.csv",
    "text/csv"
)