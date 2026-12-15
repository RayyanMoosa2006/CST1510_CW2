
import streamlit as st
import sqlite3

from datetime import date, datetime

from app_model.db import get_connection

from app_model.records import (
    get_records,
    add_record,
    update_record,
    delete_record
)

from app_model.session import require_login, show_sidebar


st.set_page_config(
    page_title="Manage Weather Records",
    page_icon="⚙️",
    layout="wide"
)


# Protect the page
require_login()
show_sidebar()


st.title("Manage Weather Records")

st.write("Add, update or delete weather records.")


# Display success messages after a rerun
if "manage_message" in st.session_state:

    st.success(st.session_state.pop("manage_message"))


# Retrieve weather records
conn = get_connection()

try:
    df = get_records(conn)
finally:
    conn.close()


st.dataframe(
    df,
    hide_index=True,
    use_container_width=True
)


action = st.selectbox(
    "Choose an action",
    ["Add Record", "Update Record", "Delete Record"]
)


# ADD RECORD
if action == "Add Record":

    st.subheader("Add a Weather Record")

    with st.form("add_record_form"):

        city = st.text_input("City", value="Dubai")

        record_date = st.date_input("Date", value=date.today())

        record_time = st.time_input("Time")

        temperature = st.number_input(
            "Temperature (°C)",
            value=25.0
        )

        humidity = st.number_input(
            "Humidity (%)",
            min_value=0.0,
            max_value=100.0,
            value=60.0
        )

        wind_speed = st.number_input(
            "Wind Speed (km/h)",
            min_value=0.0,
            value=10.0
        )

        submitted = st.form_submit_button("Add Record")

        if submitted:

            if not city.strip():

                st.error("Please enter a city.")

            else:

                full_time = datetime.combine(
                    record_date,
                    record_time
                ).strftime("%Y-%m-%d %H:%M:%S")

                conn = get_connection()

                try:

                    add_record(
                        conn,
                        full_time,
                        temperature,
                        humidity,
                        wind_speed,
                        city.strip().title()
                    )

                except sqlite3.IntegrityError:

                    st.error("A record for this city and time already exists.")

                else:

                    st.session_state["manage_message"] = (
                        "Record added successfully!"
                    )

                    st.rerun()

                finally:

                    conn.close()


# UPDATE RECORD
elif action == "Update Record":

    st.subheader("Update a Weather Record")

    if df.empty:

        st.warning("No records available.")

    else:

        record_id = st.selectbox(
            "Select Record ID",
            df["id"].tolist()
        )

        record = df[df["id"] == record_id].iloc[0]

        st.write("City:", record["city"])
        st.write("Time:", record["time"])

        with st.form("update_record_form"):

            temperature = st.number_input(
                "Temperature (°C)",
                value=float(record["temperature"]),
                key=f"temperature_{record_id}"
            )

            humidity = st.number_input(
                "Humidity (%)",
                min_value=0.0,
                max_value=100.0,
                value=float(record["humidity"]),
                key=f"humidity_{record_id}"
            )

            wind_speed = st.number_input(
                "Wind Speed (km/h)",
                min_value=0.0,
                value=float(record["wind_speed"]),
                key=f"wind_{record_id}"
            )

            submitted = st.form_submit_button("Update Record")

            if submitted:

                conn = get_connection()

                try:

                    update_record(
                        conn,
                        int(record_id),
                        temperature,
                        humidity,
                        wind_speed
                    )

                finally:

                    conn.close()

                st.session_state["manage_message"] = (
                    "Record updated successfully!"
                )

                st.rerun()


# DELETE RECORD
elif action == "Delete Record":

    st.subheader("Delete a Weather Record")

    if df.empty:

        st.warning("No records available.")

    else:

        record_id = st.selectbox(
            "Select Record ID",
            df["id"].tolist()
        )

        record = df[df["id"] == record_id]

        st.dataframe(record, hide_index=True)

        st.warning("Deleting a record cannot be undone.")

        confirm = st.checkbox(
            "I confirm that I want to delete this record.",
            key=f"confirm_{record_id}"
        )

        if st.button("Delete Record", disabled=not confirm):

            conn = get_connection()

            try:

                delete_record(conn, int(record_id))

            finally:

                conn.close()

            st.session_state["manage_message"] = (
                "Record deleted successfully!"
            )

            st.rerun()
