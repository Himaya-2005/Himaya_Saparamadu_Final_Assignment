# Add the modules which would be used
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import json

# Set the page title, icon and layout
st.set_page_config(
    page_title="My Expense Tracker",
    page_icon="💵",
    layout="wide")

# Use of TRY and EXCEPT statements for error handling
# TRY STATEMENT => Try to read the data from the JSON file if it exists
try:
    transactions = pd.read_json("data/transactions.json")
# EXCEPT STATEMENT => If it does not exist,
# create a DataFrame with the given column names
except:
    transactions = pd.DataFrame(columns=["Date","Transaction Type","Category","Amount","Description"])

# Name the dashboard title
st.title("📊 Dashboard")

# Use of container with borders
with st.container(border=True):

    # Use of two columns
    col1, col2 = st.columns(2)
    # Within the first column, calculate the total from all the income transactions
    # Then, display the result using streamlit metric
    with col1:
        income_total = transactions[transactions["Transaction Type"] == "Income"]["Amount"].sum()
        st.metric(f"Total Income (€)",income_total)
    # Within the second column, calculate the total from all the expense transactions
    # Then, display the result using streamlit metric
    with col2:
        expense_total = transactions[transactions["Transaction Type"] == "Expense"]["Amount"].sum()
        st.metric("Total Expenses (€)",expense_total)

    # Calculate the remaining balance and display the result using streamlit metric
    remaining_balance = income_total - expense_total
    st.metric("Remaining Balance (€)",remaining_balance)

