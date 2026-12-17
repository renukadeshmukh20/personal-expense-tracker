
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Personal Expense Tracker")
st.write("Track and understand your spending.")

if "expenses" not in st.session_state:
    st.session_state.expenses = []

st.subheader("Add a New Expense")

with st.form("expense_form"):
    amount = st.number_input("Amount (₹)", min_value=1.0)
    category = st.selectbox(
        "Category",
        ["Food", "Travel", "Shopping", "Education", "Bills", "Other"]
    )
    date = st.date_input("Date")
    description = st.text_input("Description")

    submitted = st.form_submit_button("Add Expense")

    if submitted:
        st.session_state.expenses.append({
            "Amount": amount,
            "Category": category,
            "Date": date,
            "Description": description
        })
        st.success("Expense added successfully!")

df = pd.DataFrame(st.session_state.expenses)

st.subheader("Expense Summary")

if not df.empty:
    total = df["Amount"].sum()

    st.metric("Total Expenses", f"₹{total:,.2f}")

    st.subheader("Expense History")
    st.dataframe(df, use_container_width=True)

    st.subheader("Category-wise Spending")

    chart = px.pie(
        df,
        values="Amount",
        names="Category",
        title="Where is your money going?"
    )

    st.plotly_chart(chart, use_container_width=True)
else:
    st.info("No expenses added yet. Add your first expense!")

