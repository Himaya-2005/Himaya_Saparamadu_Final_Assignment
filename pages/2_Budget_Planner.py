# Add the modules that would be used
import streamlit as st
import pandas as pd

# Create a title for the page
st.title("📝 Budget Planner")

# Create a subheading
st.subheader(" 📅 Monthly Budget")

# TRY STATEMENT => Try to read the data from the JSON file if it exists
# and store it in streamlit session state
try:
    st.session_state.budget = pd.read_json("budget.json",
                                                 convert_dates=False)
# EXCEPT STATEMENT => If the file does not exist, create a DataFrame with these columns
except:
    if 'budget' not in st.session_state:
        st.session_state.budget = pd.DataFrame(
        columns=['Date of Entry','Category','Allocated Amount','Description'])

# Allow the user to enter date,description and allocate a certain amount
# as well as allow the user to select a category
budget_date = st.date_input("Date of Entry")
select_category = st.selectbox("Budget Allocated For",
                               ["Housing","Utilities","Shopping","Insurance",
                                     "Health Care","Entertainment","Transportation",
                                     "Education","All Expenses","Other"])
budget_description = st.text_input("Description",
                                   placeholder="Example:- Exam Fees")
allocated_amount = st.number_input("Amount Allocated (€)")

# IF STATEMENT => When the user clicks on the button
if st.button("Add"):
    # IF STATEMENT => When the amount is less than or equals to 0
    if allocated_amount <= 0:
        st.error("⚠ Error, Please enter a valid amount!!")
    # ELIF statement => When the description field is empty
    elif not budget_description:
        st.error("⚠ Error, Please enter the description!!")
    # ELSE STATEMENT => When all the required information is provided
    else:
        # Create a new DataFrame using these columns to store the data
        new_entry = pd.DataFrame({'Date of Entry':[budget_date.strftime("%Y-%m-%d")],
                                  'Category':[select_category],
                                  'Allocated Amount': [allocated_amount],
                                  'Description':[budget_description]})

        # Add the new entry into the DataFrame using CONCAT and get new index values
        st.session_state.budget = pd.concat(
            [st.session_state.budget,new_entry],ignore_index=True)
        # Save the data into a JSON file using the RECORDS format
        st.session_state.budget.to_json("budget.json",
                                        orient="records")
        st.success("Added Successfully!!!")

st.divider()

st.subheader(" ⌨️ Recent Monthly Budget Entries")

# Use of FOR-LOOP to run every row and get the index values and entry details
for index, row in st.session_state.budget.iterrows():


    col1, col2 = st.columns([4,1])

    # First column => Display the entries within containers using streamlit write
    with col1:
            with st.container(border=True):
                st.write(f"**{row['Date of Entry']}** - {row['Category']} "
                         f"- €{row['Allocated Amount']} - {row['Description']}")

    # SECOND COLUMN => Allows the user to delete an entry
    # and rerun to generate the new result
    with col2:
            if st.button("🗑️", key=f"delete_{index}"):
                st.session_state.budget = st.session_state.budget.drop(index)
                st.session_state.budget.to_json("budget.json",orient="records")
                st.rerun()