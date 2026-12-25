
import streamlit as st

from load_data import load_weather
from app_model.db import get_connection
from app_model.schema import create_tables
from app_model.users import register, login
from app_model.session import set_user, get_user, show_sidebar


st.set_page_config(
    page_title="Dubai Weather Dashboard",
    page_icon="🌤️",
    layout="wide"
)


# Initialise the database and weather dataset
conn = get_connection()

try:
    create_tables(conn)
    load_weather(conn)
finally:
    conn.close()


st.title("Dubai Weather Dashboard")

st.write(
    "Explore weather forecasts, temperature, "
    "humidity and wind speed in Dubai."
)

st.divider()


# Check if the user is already logged in
if get_user():

    show_sidebar()

    st.success("Welcome, " + get_user() + "!")

    st.write("Choose a page to explore your weather data.")

    st.page_link("pages/1_Data.py", label="View weather data")
    st.page_link("pages/2_Dashboard.py", label="View dashboard")
    st.page_link("pages/3_Manage.py", label="Manage records")
    st.page_link("pages/4_Ask_AI.py", label="Ask AI Assistant")


else:

    login_tab, register_tab = st.tabs(
        ["Log in", "Register"]
    )


    # Login form
    with login_tab:

        st.subheader("Log in to your account")

        with st.form("login_form"):

            username = st.text_input("Username")

            password = st.text_input(
                "Password",
                type="password"
            )

            submitted = st.form_submit_button("Log in")

            if submitted:

                conn = get_connection()

                try:
                    valid = login(conn, username, password)
                finally:
                    conn.close()

                if valid:

                    set_user(username.strip())

                    st.switch_page("pages/2_Dashboard.py")

                else:

                    st.error("Incorrect username or password.")


    # Registration form
    with register_tab:

        st.subheader("Create an account")

        with st.form("register_form"):

            new_username = st.text_input("Choose a username")

            new_password = st.text_input(
                "Choose a password",
                type="password"
            )

            confirm_password = st.text_input(
                "Confirm password",
                type="password"
            )

            submitted = st.form_submit_button("Register")

            if submitted:

                if new_password != confirm_password:

                    st.error("Passwords do not match.")

                else:

                    conn = get_connection()

                    try:
                        success, message = register(
                            conn,
                            new_username,
                            new_password
                        )
                    finally:
                        conn.close()

                    if success:
                        st.success(message)
                        st.info("You can now log in.")

                    else:
                        st.error(message)
