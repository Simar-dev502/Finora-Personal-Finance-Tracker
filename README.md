# Finora – Personal Finance Tracker

Finora is a personal finance tracking web application built using Python and Streamlit. It helps users manage their daily income and expenses, monitor their balance, and understand their spending habits through interactive charts and reports.

## Features

- Dashboard with total income, expenses, and balance.
- Add income and expense transactions.
- Categorize transactions.
- View complete transaction history.
- Search and filter transactions.
- Delete transactions.
- Export transaction data as CSV.
- Monthly financial reports.
- Interactive charts for cash flow and spending analysis.
- SQLite database for storing transaction records.

## Technology Stack

- Python
- Streamlit
- SQLite
- Pandas
- Plotly

## Project Structure

    Personal-Finance-Tracker/
    │
    ├── app.py
    ├── requirements.txt
    ├── README.md
    │
    ├── database/
    │   └── db.py
    │
    ├── utils/
    │   └── finance.py
    │
    └── assets/

## Installation and Setup

### 1. Clone the Repository

    git clone <your-github-repository-url>
    cd Personal-Finance-Tracker

### 2. Create a Virtual Environment

    python -m venv venv

### 3. Activate the Virtual Environment

Windows PowerShell:

    .\venv\Scripts\Activate

### 4. Install Dependencies

    pip install -r requirements.txt

### 5. Run the Application

    streamlit run app.py

The application will open in your browser.

## How to Use

1. Open the Dashboard to view your financial summary.
2. Go to Add Transaction to record income or expenses.
3. Visit Transaction History to search, filter, or delete records.
4. Download transaction data using CSV export.
5. Open Monthly Reports to analyze your monthly financial activity.

## Database

Finora uses SQLite to store transaction records locally. The database is automatically initialized when the application runs.

## Future Improvements

- Monthly budget planning.
- User authentication.
- Advanced financial analytics.
- Improved savings recommendations.

## Author

Simarjeet Kaur

## License

This project is developed for educational and learning purposes.