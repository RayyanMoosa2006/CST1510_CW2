
import streamlit as st


# Remember the logged-in user
def set_user(username):
    st.session_state["username"] = username


# Get the current user
def get_user():
    return st.session_state.get("username")


# Check if the user is logged in
def require_login():

    if not get_user():
        st.warning("Please log in from the main page.")
        st.stop()


# Log out the current user
def logout():
    st.session_state.pop("username", None)


# Display user information in the sidebar
def show_sidebar():

    st.sidebar.write("Logged in as:", get_user())

    if st.sidebar.button("Log out"):
        logout()
        st.switch_page("main.py")
