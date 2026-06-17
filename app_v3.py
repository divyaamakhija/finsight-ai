import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
from datetime import date

st.set_page_config(
    page_title="FinSight AI",
    page_icon="💎",
    layout="wide"
)

st.markdown("""
<style>

.stApp{
    background: linear-gradient(135deg,#0f172a,#111827,#1e293b);
}

.main-title{
    text-align:center;
    font-size:60px;
    font-weight:800;
    background: linear-gradient(90deg,#38bdf8,#818cf8,#ec4899);
    -webkit-background-clip:text;
    -webkit-text-fill-color:transparent;
}

.subtitle{
    text-align:center;
    color:#cbd5e1;
    font-size:18px;
    margin-bottom:20px;
}

.metric-card{
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(10px);
    border-radius:20px;
    padding:20px;
    border:1px solid rgba(255,255,255,0.1);
}

.insight-box{
    background: rgba(255,255,255,0.05);
    padding:15px;
    border-radius:15px;
    border-left:4px solid #38bdf8;
    margin-bottom:10px;
}

section[data-testid="stSidebar"]{
    background-color:#111827;
}

</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="main-title">💎 FinSight AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Personal Finance Intelligence Platform</div>',
    unsafe_allow_html=True
)

FILE = "transactions.csv"

columns = [
    "Date",
    "Type",
    "Category",
    "Amount"
]

if os.path.exists(FILE):
    df = pd.read_csv(FILE)

    if "Date" not in df.columns:
        df["Date"] = date.today()

else:
    df = pd.DataFrame(columns=columns)

st.sidebar.title("💰 Add Transaction")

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
        "Education",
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
            [[
                transaction_date,
                transaction_type,
                category,
                amount
            ]],
            columns=columns
        )

        df = pd.concat(
            [df,new_row],
            ignore_index=True
        )

        df.to_csv(
            FILE,
            index=False
        )

        st.sidebar.success(
            "Transaction Added!"
        )

income = (
    df[df["Type"]=="Income"]["Amount"]
    .sum()
)

expense = (
    df[df["Type"]=="Expense"]["Amount"]
    .sum()
)

savings = income - expense

if income > 0:
    score = int(
        min(
            100,
            (savings/income)*100
        )
    )
else:
    score = 0

col1,col2,col3,col4 = st.columns(4)

with col1:
    st.metric(
        "💰 Income",
        f"₹{income:,.0f}"
    )

with col2:
    st.metric(
        "💸 Expenses",
        f"₹{expense:,.0f}"
    )

with col3:
    st.metric(
        "🏦 Savings",
        f"₹{savings:,.0f}"
    )

with col4:
    st.metric(
        "📊 Health Score",
        f"{score}/100"
    )

st.divider()
expense_df = df[df["Type"] == "Expense"]

left, right = st.columns([2, 1])

with left:

    st.subheader("📈 Financial Health Gauge")

    gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        title={"text": "Financial Health"},
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"thickness": 0.3},
            "steps": [
                {"range": [0, 40], "color": "#ef4444"},
                {"range": [40, 70], "color": "#f59e0b"},
                {"range": [70, 100], "color": "#10b981"}
            ]
        }
    ))

    gauge.update_layout(
        height=350,
        paper_bgcolor="rgba(0,0,0,0)",
        font={"color": "white"}
    )

    st.plotly_chart(
        gauge,
        use_container_width=True
    )

with right:

    st.subheader("🏆 Achievement Badge")

    if score >= 90:
        st.success("💎 Financial Legend")

    elif score >= 75:
        st.success("🥇 Savings Master")

    elif score >= 50:
        st.info("🥈 Budget Keeper")

    else:
        st.warning("🥉 Finance Starter")

st.divider()

if not expense_df.empty:

    chart1, chart2 = st.columns(2)

    with chart1:

        st.subheader("🍩 Spending Distribution")

        pie = px.pie(
            expense_df,
            names="Category",
            values="Amount",
            hole=0.6
        )

        pie.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="white"
        )

        st.plotly_chart(
            pie,
            use_container_width=True
        )

    with chart2:

        st.subheader("📊 Category Analysis")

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

        bar.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="white"
        )

        st.plotly_chart(
            bar,
            use_container_width=True
        )

st.divider()

st.subheader("🏅 Top Spending Leaderboard")

if not expense_df.empty:

    leaderboard = (
        expense_df
        .groupby("Category")["Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    rank = 1

    for category, amount in leaderboard.items():

        st.write(
            f"#{rank} • {category} — ₹{amount:,.0f}"
        )

        rank += 1

st.divider()

st.subheader("🤖 AI Recommendations")

if income > 0:

    savings_rate = (savings / income) * 100

    if savings_rate >= 60:
        st.success(
            "Excellent savings behaviour. Your financial discipline is outstanding."
        )

    elif savings_rate >= 30:
        st.info(
            "Good financial balance. Continue monitoring discretionary spending."
        )

    else:
        st.warning(
            "Savings rate is relatively low. Consider reducing non-essential expenses."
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