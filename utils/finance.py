
import pandas as pd


def calculate_summary(transactions):
    """Calculate total income, expenses and balance."""

    if not transactions:
        return {
            "total_income": 0,
            "total_expenses": 0,
            "balance": 0,
            "savings": 0
        }

    df = pd.DataFrame(transactions)

    total_income = df.loc[
        df["transaction_type"] == "Income", "amount"
    ].sum()

    total_expenses = df.loc[
        df["transaction_type"] == "Expense", "amount"
    ].sum()

    balance = total_income - total_expenses

    return {
        "total_income": round(float(total_income), 2),
        "total_expenses": round(float(total_expenses), 2),
        "balance": round(float(balance), 2),
        "savings": round(float(balance), 2)
    }


def get_category_expenses(transactions):
    """Calculate expenses category-wise."""

    if not transactions:
        return pd.DataFrame(columns=["category", "amount"])

    df = pd.DataFrame(transactions)

    expenses = df[df["transaction_type"] == "Expense"]

    if expenses.empty:
        return pd.DataFrame(columns=["category", "amount"])

    category_data = (
        expenses.groupby("category")["amount"]
        .sum()
        .reset_index()
        .sort_values("amount", ascending=False)
    )

    return category_data


def get_monthly_summary(transactions):
    """Calculate monthly income and expenses."""

    if not transactions:
        return pd.DataFrame(
            columns=["month", "Income", "Expense"]
        )

    df = pd.DataFrame(transactions)

    df["transaction_date"] = pd.to_datetime(
        df["transaction_date"], errors="coerce"
    )

    df = df.dropna(subset=["transaction_date"])

    if df.empty:
        return pd.DataFrame(
            columns=["month", "Income", "Expense"]
        )

    df["month"] = df["transaction_date"].dt.strftime("%Y-%m")

    monthly_data = (
        df.pivot_table(
            index="month",
            columns="transaction_type",
            values="amount",
            aggfunc="sum",
            fill_value=0
        )
        .reset_index()
    )

    for column in ["Income", "Expense"]:
        if column not in monthly_data.columns:
            monthly_data[column] = 0

    return monthly_data[["month", "Income", "Expense"]]


def get_month_transactions(transactions, month):
    """Get transactions for a selected month."""

    if not transactions:
        return []

    df = pd.DataFrame(transactions)

    df["transaction_date"] = pd.to_datetime(
        df["transaction_date"], errors="coerce"
    )

    selected_month = df[
        df["transaction_date"].dt.strftime("%Y-%m") == month
    ]

    return selected_month.to_dict("records")
