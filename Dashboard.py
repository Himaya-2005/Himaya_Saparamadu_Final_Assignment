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

# Use of two columns
col3, col4 = st.columns(2)

# Use of a container with borders to display the income distribution chart
with col3:
    with st.container (border=True):
        # Give a subheading
        st.subheader("Income Distribution")

        # Search for the income transactions
        income_data = transactions[transactions["Transaction Type"] == "Income"]
        # Group the income transactions based on their categories
        income_categories = income_data.groupby("Category")["Amount"].sum()
        # Get the category names
        income_labels = income_categories.index
        # Get the amounts of the categories
        income_amounts = income_categories.values

        # Use of PASTEL colors for the charts using the seaborn-module
        income_colors = sns.color_palette('pastel')

        # Create a pie chart using matplotlib-module for income distribution
        fig,ax = plt.subplots()
        # Specify the amounts,labels,colors,autopct(percentages)
        # and font size to design the pie chart
        plt.pie (income_amounts,
                 labels=income_labels,
                 colors=income_colors,
                 autopct="%1.1f%%",
                 textprops={'fontsize':6})
        # Display the chart in GUI-based application
        st.pyplot(fig)

# Use of a container with borders to display the expense distribution chart
with col4:
    with st.container(border=True):
        # Give the subheading
        st.subheader("Expense Distribution")

        # Search for the expense transactions
        expense_data = transactions[transactions["Transaction Type"] == "Expense"]
        # Group the expense transactions based on their categories
        expense_categories = expense_data.groupby("Category")["Amount"].sum()
        # Get the category names
        expense_labels = expense_categories.index
        # Get the amounts of the categories
        expense_amounts = expense_categories.values
        # Use of PASTEL colors for the charts using the seaborn-module
        expense_colors = sns.color_palette('pastel')

        # Create a pie chart using matplotlib-module for expense distribution
        fig,ax = plt.subplots()
        # Specify the amounts,labels,colors,autopct(percentages)
        # and font size to design the pie chart
        plt.pie (expense_amounts,
                 labels=expense_labels,
                 colors=expense_colors,
                 autopct="%1.1f%%",
                 textprops={'fontsize':6})
        # Display the pie chart in the application
        st.pyplot(fig)

# Use of a divider
st.divider()

# Provide a subheading
st.subheader("🔍 Budget Tracker")

# Use of try and except statements
# TRY STATEMENT => Open and read the JSON file
# and load the data from the file
try:
    with open("data/budget_tracker.json", "r") as file:
        budget_tracker = json.load(file)
# EXCEPT STATEMENT => If the file does not exist, set the monthly budget as 100
except:
    budget_tracker = 100

with st.container(border=True):
    # Create a number input box for the user to set the monthly budget
    # The minimum value is 100
    budget_tracker = st.number_input("Set Monthly Budget (€)",
                                     min_value=100,
                                     value=budget_tracker)
    # IF STATEMENT => When the user clicks on "SAVE BUDGET" button,
    # open the file would be in WRITE mode.
    # Then the entered budget would be saved in the file
    if st.button("Save Budget"):
        with open("data/budget_tracker.json", "w")as file:
            json.dump(budget_tracker,file)

    # Now, calculate the percentage of monthly budget that has been spent
    budget_tracker_percentage = expense_total/ budget_tracker * 100
    # IF STATEMENT => When the percentage is 95 or more,
    # a warning sign with the total expenses would be displayed using streamlit error
    if budget_tracker_percentage >= 95:
        st.error(f"**🛑 WARNING : €{expense_total} spent out of €{budget_tracker}"
                 f"({round(budget_tracker_percentage)}%)**")

    # ELSE STATEMENT => Just a message would be displayed
    # using streamlit success to showcase
    # the total expenses and percentage of monthly budget
    else:
        st.success(f"**✅ €{expense_total} spent out of €{budget_tracker}"
                   f"({round(budget_tracker_percentage)}%)**")