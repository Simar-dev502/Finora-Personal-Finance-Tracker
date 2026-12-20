
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

from database.db import (
    initialize_database,
    add_transaction,
    get_all_transactions,
    delete_transaction
)

from utils.finance import (
    calculate_summary,
    get_category_expenses,
    get_monthly_summary
)

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="Finora | Personal Finance",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

initialize_database()

# ---------------------------------
# CUSTOM CSS
# ---------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #f5f7fb;
}

.block-container {
    padding: 2rem 2.5rem;
    max-width: 1600px;
}

[data-testid="stSidebar"] {
    background: #14213d;
    border-right: none;
}

[data-testid="stSidebar"] * {
    color: #ffffff;
}

[data-testid="stSidebar"] .stRadio label {
    font-size: 14px;
    font-weight: 500;
}

.sidebar-brand {
    font-size: 25px;
    font-weight: 800;
    color: white;
    padding: 12px 0 4px 0;
}

.sidebar-subtitle {
    color: #aab8d0;
    font-size: 12px;
    margin-bottom: 28px;
}

.dashboard-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 25px;
}

.dashboard-title {
    color: #14213d;
    font-size: 29px;
    font-weight: 800;
    margin-bottom: 5px;
}

.dashboard-subtitle {
    color: #7b879b;
    font-size: 13px;
}

.metric-card {
    background: #ffffff;
    border: 1px solid #e8edf4;
    border-radius: 15px;
    padding: 21px;
    min-height: 130px;
    box-shadow: 0 4px 15px rgba(20, 33, 61, 0.035);
}

.metric-label {
    color: #7b879b;
    font-size: 13px;
    font-weight: 600;
    margin-bottom: 12px;
}

.metric-value {
    color: #14213d;
    font-size: 27px;
    font-weight: 800;
    margin-bottom: 7px;
}

.metric-note {
    color: #8b96a8;
    font-size: 11px;
}

.metric-icon {
    font-size: 20px;
    margin-bottom: 8px;
}

.section-heading {
    color: #14213d;
    font-size: 19px;
    font-weight: 700;
    margin-top: 18px;
    margin-bottom: 5px;
}

.stButton > button {
    background: #087f5b;
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #066b4d;
    color: white;
}

.stDownloadButton > button {
    background: #14213d;
    color: white;
    border: none;
    border-radius: 9px;
}

div[data-testid="stForm"] {
    background: white;
    padding: 24px;
    border: 1px solid #e8edf4;
    border-radius: 15px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #e8edf4;
    border-radius: 12px;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 15px;
    border-radius: 12px;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------
# SIDEBAR
# ---------------------------------

with st.sidebar:

    st.markdown(
        '<div class="sidebar-brand">💰 FINORA</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-subtitle">PERSONAL FINANCE MANAGER</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.caption("MAIN MENU")

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Add Transaction",
            "Transaction History",
            "Monthly Reports"
        ],
        label_visibility="collapsed",
        format_func=lambda x: {
            "Dashboard": "🏠  Dashboard",
            "Add Transaction": "➕  Add Transaction",
            "Transaction History": "📋  Transactions",
            "Monthly Reports": "📊  Monthly Reports"
        }[x]
    )

    st.divider()

    st.markdown("### 💡 Smart Money Tip")

    st.caption(
        "Track every expense and review your monthly "
        "spending to improve your financial habits."
    )

    st.divider()

    st.caption("FINORA v1.0")
    st.caption("Made with Python & Streamlit")

# ---------------------------------
# LOAD DATA
# ---------------------------------

transactions = get_all_transactions()
summary = calculate_summary(transactions)

# Convert data into DataFrame
if transactions:
    df = pd.DataFrame(transactions)
    df["transaction_date"] = pd.to_datetime(
        df["transaction_date"],
        errors="coerce"
    )
else:
    df = pd.DataFrame()

# ---------------------------------
# HELPER: METRIC CARD
# ---------------------------------

def metric_card(icon, label, value, note):

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-icon">{icon}</div>
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-note">{note}</div>
    </div>
    """, unsafe_allow_html=True)


# ---------------------------------
# DASHBOARD
# ---------------------------------

if page == "Dashboard":

    st.markdown("""
    <div class="dashboard-header">
        <div>
            <div class="dashboard-title">Dashboard Overview</div>
            <div class="dashboard-subtitle">
                Welcome back! Here's your financial summary.
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.caption(f"Today: {date.today().strftime('%d %B %Y')}")

    # Metric Cards

    c1, c2, c3 = st.columns(3)

    with c1:
        metric_card(
            "💵",
            "TOTAL INCOME",
            f"₹{summary['total_income']:,.2f}",
            "Your total recorded earnings"
        )

    with c2:
        metric_card(
            "💸",
            "TOTAL EXPENSES",
            f"₹{summary['total_expenses']:,.2f}",
            "Your total recorded spending"
        )

    with c3:
        metric_card(
            "💰",
            "AVAILABLE BALANCE",
            f"₹{summary['balance']:,.2f}",
            "Income minus expenses"
        )

    st.markdown(
        '<div class="section-heading">Financial Analytics</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns([1.5, 1])

    with left:

        st.markdown("##### Monthly Cashflow")

        monthly_data = get_monthly_summary(transactions)

        if not monthly_data.empty:

            monthly_long = monthly_data.melt(
                id_vars="month",
                value_vars=["Income", "Expense"],
                var_name="Type",
                value_name="Amount"
            )

            fig = px.bar(
                monthly_long,
                x="month",
                y="Amount",
                color="Type",
                barmode="group",
                color_discrete_map={
                    "Income": "#087f5b",
                    "Expense": "#f08c46"
                }
            )

            fig.update_layout(
                plot_bgcolor="white",
                paper_bgcolor="white",
                font_color="#526078",
                margin=dict(l=15, r=15, t=25, b=15),
                legend_title_text="",
                xaxis_title="Month",
                yaxis_title="Amount (₹)",
                bargap=0.35
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:
            st.info("Add transactions to see your cashflow.")

    with right:

        st.markdown("##### Spending Breakdown")

        category_data = get_category_expenses(transactions)

        if not category_data.empty:

            fig = px.pie(
                category_data,
                names="category",
                values="amount",
                hole=0.60,
                color_discrete_sequence=[
                    "#087f5b",
                    "#4dabf7",
                    "#f08c46",
                    "#9775fa",
                    "#e64980",
                    "#20c997",
                    "#fab005"
                ]
            )

            fig.update_layout(
                paper_bgcolor="white",
                font_color="#526078",
                margin=dict(l=5, r=5, t=15, b=5),
                legend_title_text=""
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:
            st.info("No expenses recorded yet.")

    # Recent Transactions

    st.markdown(
        '<div class="section-heading">Recent Transactions</div>',
        unsafe_allow_html=True
    )

    if transactions:

        recent = df.head(5).copy()

        recent["transaction_date"] = (
            recent["transaction_date"].dt.strftime("%d %b %Y")
        )

        recent["amount"] = recent.apply(
            lambda row: (
                "+ ₹" if row["transaction_type"] == "Income"
                else "- ₹"
            ) + f"{row['amount']:,.2f}",
            axis=1
        )

        recent = recent.rename(columns={
            "transaction_type": "Type",
            "amount": "Amount",
            "category": "Category",
            "description": "Description",
            "transaction_date": "Date"
        })

        st.dataframe(
            recent[
                ["Type", "Amount", "Category", "Description", "Date"]
            ],
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("Your recent transactions will appear here.")

# ---------------------------------
# ADD TRANSACTION
# ---------------------------------

elif page == "Add Transaction":

    st.markdown(
        '<div class="dashboard-title">Add Transaction</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="dashboard-subtitle">Record your income and expenses.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    with st.form("transaction_form"):

        transaction_type = st.selectbox(
            "Transaction Type",
            ["Income", "Expense"]
        )

        if transaction_type == "Income":

            categories = [
                "Salary",
                "Freelance",
                "Business",
                "Investment",
                "Gift",
                "Other"
            ]

        else:

            categories = [
                "Food",
                "Shopping",
                "Travel",
                "Education",
                "Bills",
                "Healthcare",
                "Entertainment",
                "Rent",
                "Other"
            ]

        col1, col2 = st.columns(2)

        with col1:

            amount = st.number_input(
                "Amount (₹)",
                min_value=0.0,
                step=100.0,
                format="%.2f"
            )

            category = st.selectbox(
                "Category",
                categories
            )

        with col2:

            transaction_date = st.date_input(
                "Transaction Date",
                value=date.today()
            )

            description = st.text_input(
                "Description",
                placeholder="Enter transaction details"
            )

        submitted = st.form_submit_button(
            "💾 Save Transaction",
            use_container_width=True
        )

        if submitted:

            if amount <= 0:

                st.error("Amount must be greater than zero.")

            else:

                add_transaction(
                    transaction_type,
                    amount,
                    category,
                    description,
                    transaction_date.isoformat()
                )

                st.success("Transaction saved successfully!")
                st.rerun()

# ---------------------------------
# TRANSACTION HISTORY
# ---------------------------------

elif page == "Transaction History":

    st.markdown(
        '<div class="dashboard-title">Transactions</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="dashboard-subtitle">Search, filter and export your records.</div>',
        unsafe_allow_html=True
    )

    if transactions:

        search_df = df.copy()

        st.write("")

        col1, col2 = st.columns(2)

        with col1:

            search_text = st.text_input(
                "🔎 Search",
                placeholder="Search category or description"
            )

            type_filter = st.selectbox(
                "Transaction Type",
                ["All", "Income", "Expense"]
            )

        with col2:

            category_options = [
                "All"
            ] + sorted(df["category"].dropna().unique().tolist())

            category_filter = st.selectbox(
                "Category",
                category_options
            )

            date_filter = st.selectbox(
                "Date Range",
                ["All Dates", "This Month", "This Year", "Custom Range"]
            )

        filtered = search_df.copy()

        if type_filter != "All":

            filtered = filtered[
                filtered["transaction_type"] == type_filter
            ]

        if category_filter != "All":

            filtered = filtered[
                filtered["category"] == category_filter
            ]

        if search_text:

            mask = (
                filtered["description"].fillna("").str.contains(
                    search_text,
                    case=False,
                    regex=False
                )
                |
                filtered["category"].fillna("").str.contains(
                    search_text,
                    case=False,
                    regex=False
                )
            )

            filtered = filtered[mask]

        if date_filter == "This Month":

            today = date.today()

            filtered = filtered[
                (filtered["transaction_date"].dt.month == today.month)
                &
                (filtered["transaction_date"].dt.year == today.year)
            ]

        elif date_filter == "This Year":

            filtered = filtered[
                filtered["transaction_date"].dt.year == date.today().year
            ]

        elif date_filter == "Custom Range":

            c1, c2 = st.columns(2)

            with c1:
                start_date = st.date_input(
                    "Start Date",
                    value=date.today().replace(day=1),
                    key="history_start"
                )

            with c2:
                end_date = st.date_input(
                    "End Date",
                    value=date.today(),
                    key="history_end"
                )

            if start_date > end_date:

                st.error("Start date cannot be after end date.")
                filtered = filtered.iloc[0:0]

            else:

                filtered = filtered[
                    (filtered["transaction_date"].dt.date >= start_date)
                    &
                    (filtered["transaction_date"].dt.date <= end_date)
                ]

        st.divider()

        st.write(f"**{len(filtered)} transactions found**")

        display_df = filtered[
            [
                "id",
                "transaction_type",
                "amount",
                "category",
                "description",
                "transaction_date"
            ]
        ].copy()

        display_df["transaction_date"] = (
            display_df["transaction_date"].dt.strftime("%Y-%m-%d")
        )

        display_df = display_df.rename(columns={
            "id": "ID",
            "transaction_type": "Type",
            "amount": "Amount",
            "category": "Category",
            "description": "Description",
            "transaction_date": "Date"
        })

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "📥 Download CSV",
            data=display_df.to_csv(index=False).encode("utf-8-sig"),
            file_name="finance_transactions.csv",
            mime="text/csv"
        )

        st.divider()

        if not filtered.empty:

            st.subheader("Delete Transaction")

            selected_id = st.selectbox(
                "Select Transaction ID",
                filtered["id"].tolist()
            )

            if st.button("🗑️ Delete Selected Transaction"):

                delete_transaction(int(selected_id))
                st.success("Transaction deleted!")
                st.rerun()

    else:

        st.info("No transactions available. Add your first transaction.")

# ---------------------------------
# MONTHLY REPORTS
# ---------------------------------

elif page == "Monthly Reports":

    st.markdown(
        '<div class="dashboard-title">Monthly Reports</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="dashboard-subtitle">Analyze your monthly financial performance.</div>',
        unsafe_allow_html=True
    )

    if transactions:

        report_df = df.dropna(
            subset=["transaction_date"]
        ).copy()

        if not report_df.empty:

            report_df["month"] = (
                report_df["transaction_date"].dt.strftime("%Y-%m")
            )

            months = sorted(
                report_df["month"].unique().tolist(),
                reverse=True
            )

            selected_month = st.selectbox(
                "Select Month",
                months
            )

            monthly_df = report_df[
                report_df["month"] == selected_month
            ]

            monthly_income = monthly_df.loc[
                monthly_df["transaction_type"] == "Income",
                "amount"
            ].sum()

            monthly_expense = monthly_df.loc[
                monthly_df["transaction_type"] == "Expense",
                "amount"
            ].sum()

            monthly_savings = monthly_income - monthly_expense

            st.write("")

            c1, c2, c3 = st.columns(3)

            with c1:
                metric_card(
                    "💵",
                    "MONTHLY INCOME",
                    f"₹{monthly_income:,.2f}",
                    "Selected month's earnings"
                )

            with c2:
                metric_card(
                    "💸",
                    "MONTHLY EXPENSES",
                    f"₹{monthly_expense:,.2f}",
                    "Selected month's spending"
                )

            with c3:
                metric_card(
                    "💰",
                    "MONTHLY SAVINGS",
                    f"₹{monthly_savings:,.2f}",
                    "Income minus expenses"
                )

            st.divider()

            expense_df = monthly_df[
                monthly_df["transaction_type"] == "Expense"
            ]

            if not expense_df.empty:

                category_summary = (
                    expense_df.groupby("category")["amount"]
                    .sum()
                    .reset_index()
                    .sort_values("amount", ascending=False)
                )

                highest = category_summary.iloc[0]

                st.success(
                    f"Highest spending: {highest['category']} "
                    f"– ₹{highest['amount']:,.2f}"
                )

                fig = px.pie(
                    category_summary,
                    names="category",
                    values="amount",
                    hole=0.55,
                    title="Monthly Spending Breakdown"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            else:

                st.info("No expenses recorded for this month.")

            comparison = pd.DataFrame({
                "Type": ["Income", "Expense"],
                "Amount": [monthly_income, monthly_expense]
            })

            fig = px.bar(
                comparison,
                x="Type",
                y="Amount",
                color="Type",
                title="Income vs Expenses",
                color_discrete_map={
                    "Income": "#087f5b",
                    "Expense": "#f08c46"
                }
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.subheader("Monthly Transactions")

            st.dataframe(
                monthly_df[
                    [
                        "transaction_type",
                        "amount",
                        "category",
                        "description",
                        "transaction_date"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("No valid transaction dates found.")

    else:

        st.info("Add transactions to generate monthly reports.")

