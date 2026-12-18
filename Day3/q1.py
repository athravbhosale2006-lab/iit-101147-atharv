import streamlit as st
import pandas as pd
import pandasql as ps

st.title("CSV SQL Query Runner")

uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("CSV Data:")
    st.dataframe(df)

    query = st.text_input("Enter SQL query (use table name 'df')")

    if st.button("Run Query"):
        result = ps.sqldf(query, {"df": df})
        st.write("Result:")
        st.dataframe(result)