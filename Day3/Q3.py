
import streamlit as st
import pandas as pd
import os
from datetime import datetime

USERS_FILE = "users.csv"
FILES_FILE = "userfiles.csv"

if not os.path.exists(USERS_FILE):
    pd.DataFrame(columns=["userid", "password"]).to_csv(USERS_FILE, index=False)

if not os.path.exists(FILES_FILE):
    pd.DataFrame(columns=["userid", "filename", "datetime"]).to_csv(FILES_FILE, index=False)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "userid" not in st.session_state:
    st.session_state.userid = ""

if not st.session_state.logged_in:

    menu = st.sidebar.radio("Menu", ["Home", "Login", "Register"])

    if menu == "Home":
        st.title("Home")
        st.write("Welcome to CSV Explorer")
        st.write("Please Login or Register to continue.")

    elif menu == "Register":
        st.title("Register")

        username = st.text_input("Create Username")
        password = st.text_input("Create Password", type="password")

        if st.button("Register"):
            users = pd.read_csv(USERS_FILE)

            if username.strip() == "" or password == "":
                st.error("Please enter username and password.")

            elif username in users["userid"].astype(str).values:
                st.error("Username already exists.")

            else:
                new_user = pd.DataFrame({
                    "userid": [username],
                    "password": [password]
                })

                users = pd.concat([users, new_user], ignore_index=True)
                users.to_csv(USERS_FILE, index=False)

                st.success("Registration successful. Please Login.")

    elif menu == "Login":
        st.title("Login")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            users = pd.read_csv(USERS_FILE)

            user = users[
                (users["userid"] == username) &
                (users["password"] == password)
            ]

            if not user.empty:
                st.session_state.logged_in = True
                st.session_state.userid = username
                st.success("Login successful!")
                st.rerun()
            else:
                st.error("Invalid username or password.")

else:

    menu = st.sidebar.radio(
        "Menu",
        ["Explore CSV", "See History", "Logout"]
    )

    if menu == "Explore CSV":
        st.title("Explore CSV")

        uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

        if uploaded_file is not None:
            df = pd.read_csv(uploaded_file)

            st.subheader("CSV Data")
            st.dataframe(df)

            st.subheader("CSV Information")
            st.write("Rows:", df.shape[0])
            st.write("Columns:", df.shape[1])

            if st.button("Save Upload History"):
                history = pd.read_csv(FILES_FILE)

                new_record = pd.DataFrame({
                    "userid": [st.session_state.userid],
                    "filename": [uploaded_file.name],
                    "datetime": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")]
                })

                history = pd.concat([history, new_record], ignore_index=True)
                history.to_csv(FILES_FILE, index=False)

                st.success("Upload history saved successfully!")

    elif menu == "See History":
        st.title("Upload History")

        history = pd.read_csv(FILES_FILE)

        user_history = history[
            history["userid"] == st.session_state.userid
        ]

        if user_history.empty:
            st.info("No upload history found.")
        else:
            st.dataframe(user_history)

    elif menu == "Logout":
        st.session_state.logged_in = False
        st.session_state.userid = ""
        st.rerun()
