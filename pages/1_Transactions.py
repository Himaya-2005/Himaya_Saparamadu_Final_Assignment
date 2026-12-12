# Add the modules which would be used
import streamlit as st
import pandas as pd

# TRY STATEMENT => Try to read the data from the JSON file if it exists
# and store it in streamlit session state
try:
    st.session_state.transactions = pd.read_json("transactions.json",
                                                 convert_dates=False)
# EXCEPT STATEMENT => If the file does not exist, create a DataFrame with these columns
except:
    if 'transactions' not in st.session_state:
        st.session_state.transactions = pd.DataFrame(
        columns=['Date','Transaction Type','Category','Amount','Description'])

# Add the title for the page
st.title("💰 Transactions")

# Use of columns
col1, col2 = st.columns(2)

# FIRST COLUMN => INCOME
with col1:
    with st.container(border=True):
        # Add a subheading
        income_subheading = st.subheader("➕ Add Income")

        col3, col4 = st.columns(2)
        # Within the column 3, ask the user for the date
        with col3:
            income_date = st.date_input("Date",key="income_date")
        # Within the column 4, ask the user for amount
        with col4:
            income_amount = st.number_input("Amount (€)",key="income_amount")
        # Use selectbox from streamlit to allow the user to select a category
        income_category = st.selectbox("Category",
                                   ["Salary and Wages",
                                    "Rental Income","Interest",
                                    "Gift","Investment","Other"])
        # Use text_input to allow the user to enter a description for the transaction
        income_description = st.text_input("Description",
                                           placeholder="Example: Bonus")

        # IF STATEMENT => When the user clicks on the button
        if st.button("Add Income"):
            # IF STATEMENT => When amount is less than or equal to 0
            if income_amount <= 0:
                st.error("⛔ Unfortunately, transaction could not be added,"
                     "please check the entered information!!")
            # ELIF STATEMENT => When a description is not entered
            elif not income_description:
                st.error("⛔ Unfortunately, transaction could not be added,"
                     "please check the entered information!!")
            # ELSE STATEMENT => When all the required fields are filled
            else:
                # Create a new DataFrame using these columns
                new_income = pd.DataFrame({
                    'Date': [income_date.strftime("%Y-%m-%d")],
                    'Transaction Type': ["Income"],
                    'Category': [income_category],
                    'Amount': [income_amount],
                    'Description': [income_description]})
                # Add the income transaction to the DataFrame
                # with the use of CONCAT and ignore the previous index values
                st.session_state.transactions = pd.concat([st.session_state.transactions,
                                                           new_income],
                                                          ignore_index=True)
                # Save the data in the DataFrame into a JSON file using the RECORDS format
                st.session_state.transactions.to_json("transactions.json",
                                                      orient = "records")
                st.success("✔ Transaction Added!!")

# SECOND COLUMN => EXPENSES
with col2:
    with st.container (border=True):
        expense_subheading = st.subheader("➖ Add Expense")
        col5, col6 = st.columns(2)
        # Within the column 5, ask the user for the date
        with col5:
            expense_date = st.date_input("Date",key="expense_date")
        # Within the column 6, ask the user for the amount
        with col6:
            expense_amount = st.number_input("Amount (€)",key="expense_amount")
        # After that, ask the user for the category and description
        expense_category = st.selectbox("Category",
                                    ["Housing","Utilities","Shopping","Insurance",
                                     "Health Care","Entertainment","Transportation",
                                     "Education","Other"])
        expense_description = st.text_input("Description",
                                            placeholder="Example: Groceries from Prisma")

        # IF STATEMENT => When the user clicks on the button
        if st.button("Add Expense"):
            # IF STATEMENT => When amount is less than or equal to 0
            if expense_amount <= 0:
                st.error("⛔ Unfortunately, transaction could not be added,"
                     "please check the entered information!!")
            # ELIF STATEMENT => When the description field is empty
            elif not expense_description:
                st.error("⛔ Unfortunately, transaction could not be added,"
                         "please check the entered information!!")
            # ELSE STATEMENT => When all the required fields are filled
            else:
                # Create a new DataFrame for a new expense using these columns
                new_expense = pd.DataFrame({
                    'Date': [expense_date.strftime("%Y-%m-%d")],
                    'Transaction Type': ["Expense"],
                    'Category': [expense_category],
                    'Amount': [expense_amount],
                    'Description': [expense_description]})
                # Add the income transaction to the DataFrame
                # with the use of CONCAT and ignore the previous index values
                st.session_state.transactions = pd.concat(
                    [st.session_state.transactions, new_expense],
                                                          ignore_index=True)
                # Save the data in the DataFrame into a JSON file using the RECORDS format
                st.session_state.transactions.to_json("transactions.json",
                                                      orient = "records")
                st.success("✔ Transaction Added!!")

st.divider()

st.subheader("🕒 Recent Transaction History")

# Display the data stored using a table format
st.dataframe(st.session_state.transactions,use_container_width=True)

st.divider()

st.subheader("🗑️ Delete Transactions")

# Store the transactions in an empty list
transaction_entries = []

with st.container(border=True):
    # Use of FOR-LOOP to go through every row in the DataFrame
    # and the get the index and transaction data
    for index,row in st.session_state.transactions.iterrows():
        transaction_entry = (f"{row['Date']} - "
                             f"{row['Transaction Type']} - "
                             f"{row['Category']} - "
                             f"€{row['Amount']} - "
                             f"{row['Description']}")
        transaction_entries.append(transaction_entry)

    # Display the transactions using streamlit selectbox
    delete_transaction = st.selectbox("Transactions To Delete",
                                  transaction_entries)

    # IF STATEMENT => When the user clicks the button
    if st.button("Delete Transaction"):
        # Find the index of the transaction the user wants to delete
        delete_index = transaction_entries.index(delete_transaction)
        # Delete the chosen transaction from the DataFrame using the index of transaction
        st.session_state.transactions = (st.session_state.transactions.drop(delete_index))
        # Save the file edited file and rerun it again
        st.session_state.transactions.to_json("transactions.json",orient="records")
        st.rerun()