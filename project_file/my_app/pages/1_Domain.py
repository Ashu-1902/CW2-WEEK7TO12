import os, sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from myapp.data.incidents import (
    get_all_incidents, insert_incident,
    update_incident_status, delete_incident
)
from myapp.data.tickets import (
    get_all_tickets, insert_ticket,
    update_ticket_status, delete_ticket
)
from myapp.data.datasets import (
    get_all_datasets, insert_dataset,
    update_dataset_size, update_dataset_category,
    delete_dataset
)
from myapp.utils.ui import set_app_theme

set_app_theme()


if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.error("You must log in first")
    st.stop()

st.set_page_config(page_title="Dashboard", layout="wide")
st.title("📊 Dashboard")

tab1, tab2, tab3 = st.tabs(["🛡 Cybersecurity", "🧰 IT", "📦 Data Science"])

with tab1:
    st.header("Cybersecurity Incidents")

    st.subheader("📋 All Incidents")
    st.dataframe(get_all_incidents(), use_container_width=True)

    st.divider()

    st.subheader("➕ Add New Incident")
    col1, col2 = st.columns(2)

    with col1:
        title = st.text_input("Title", key="inc_title")
        severity = st.selectbox("Severity", ["Low", "Medium", "High", "Critical"])

    with col2:
        status = st.selectbox("Status", ["open", "closed", "resolved"])
        date = st.date_input("Date")

    if st.button("Add Incident"):
        insert_incident(title, severity, status, str(date))
        st.success("Incident added!")
        st.rerun()

    st.divider()

    st.subheader("✏ Update Incident Status")
    upd_id = st.number_input("Incident ID", min_value=1, step=1)
    new_status = st.selectbox("New Status", ["open", "closed", "resolved"])

    if st.button("Update Incident"):
        update_incident_status(upd_id, new_status)
        st.success("Incident updated!")
        st.rerun()

    st.divider()

    st.subheader("❌ Delete Incident")
    del_id = st.number_input("Incident ID to delete", min_value=1, step=1)

    if st.button("Delete Incident"):
        delete_incident(del_id)
        st.success("Incident deleted!")
        st.rerun()


with tab2:
    st.header("IT Tickets System")

    st.subheader("📋 All Tickets")
    st.dataframe(get_all_tickets(), use_container_width=True)

    st.divider()

    st.subheader("➕ Add New Ticket")
    col1, col2 = st.columns(2)

    with col1:
        issue = st.text_input("Issue Title")
        priority = st.selectbox("Priority", ["Low", "Medium", "High"])

    with col2:
        status = st.selectbox("Status", ["open", "closed", "in-progress"])
        date = st.date_input("Date Reported")

    if st.button("Add Ticket"):
        insert_ticket(issue, priority, status, str(date))
        st.success("Ticket added!")
        st.rerun()

    st.divider()

    st.subheader("✏ Update Ticket Status")
    ticket_id = st.number_input("Ticket ID", min_value=1, step=1)
    new_status = st.selectbox("New Ticket Status", ["open", "closed", "in-progress"])

    if st.button("Update Ticket"):
        update_ticket_status(ticket_id, new_status)
        st.success("Ticket updated!")
        st.rerun()

    st.divider()

    st.subheader("❌ Delete Ticket")
    del_ticket = st.number_input("Ticket ID to delete", min_value=1, step=1)

    if st.button("Delete Ticket"):
        delete_ticket(del_ticket)
        st.success("Ticket deleted!")
        st.rerun()


with tab3:
    st.header("Dataset Metadata Manager")

    st.subheader("📋 All Datasets")
    st.dataframe(get_all_datasets(), use_container_width=True)

    st.divider()

    st.subheader("➕ Add New Dataset")
    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Dataset Name")
        source = st.text_input("Source")

    with col2:
        category = st.text_input("Category")
        size = st.number_input("Size (MB)", min_value=0)

    if st.button("Add Dataset"):
        insert_dataset(name, source, category, size)
        st.success("Dataset added!")
        st.rerun()

    st.divider()

    st.subheader("✏ Update Dataset")
    ds_id = st.number_input("Dataset ID", min_value=1, step=1)
    new_category = st.text_input("New Category")
    new_size = st.number_input("New Size (MB)", min_value=0)

    if st.button("Update Dataset"):
        updated = False
        if new_category:
            update_dataset_category(ds_id, new_category)
            updated = True
        if new_size:
            update_dataset_size(ds_id, new_size)
            updated = True

        if updated:
            st.success("Dataset updated!")
        else:
            st.warning("Provide at least one value.")
        st.rerun()

    st.divider()

    st.subheader("❌ Delete Dataset")
    del_ds = st.number_input("Dataset ID to delete", min_value=1, step=1)

    if st.button("Delete Dataset"):
        delete_dataset(del_ds)
        st.success("Dataset deleted!")
        st.rerun()
