
import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()

USERNAME = "admin"
PASSWORD = "admin123"

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "show_logout_popup" not in st.session_state:
    st.session_state.show_logout_popup = False


@st.dialog("Logout Confirmation")
def logout_popup():
    st.write("Are you sure you want to logout?")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Yes, Logout"):
            st.session_state.logged_in = False
            st.session_state.show_logout_popup = False
            st.rerun()

    with col2:
        if st.button("Cancel"):
            st.session_state.show_logout_popup = False
            st.rerun()


if not st.session_state.logged_in:

    st.title("LOGIN")

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.form_submit_button("Login"):
            if username == USERNAME and password == PASSWORD:
                st.session_state.logged_in = True
                st.success("Login successful")
                st.rerun()
            else:
                st.error("Invalid credentials")

if st.session_state.logged_in:

    st.title("Welcome to the App")
    st.write("You are logged in")

    st.title("MY Weather App")

    city = st.text_input("ENTER THE CITY")

    if st.button("Get Weather"):

        if city.strip():

            Weather_url = "https://api.openweathermap.org/data/2.5/weather"

            weather_params = {
                "q": city,
                "appid": os.getenv("API_KEY"),
                "units": "metric"
            }

            try:
                resp = requests.get(
                    Weather_url,
                    params=weather_params,
                    timeout=10
                )
                resp.raise_for_status()
                result = resp.json()
                st.json(result)

            except Exception as err:
                st.error("ERROR: " + str(err))

        else:
            st.warning("Please enter a city name")

    if st.button("Logout"):
        st.session_state.show_logout_popup = True

    if st.session_state.show_logout_popup:
        logout_popup()


  
