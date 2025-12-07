import streamlit as st
from myapp.data.tickets import (
    get_all_tickets, insert_ticket,
    update_ticket_status, update_ticket_priority,
    delete_ticket
)

# GUARD
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.stop()

st.title("🎫 IT Tickets")

# READ
tickets = get_all_tickets()
st.dataframe(tickets, use_container_width=True)

# CREATE
st.subheader("Create Ticket")
with st.form("add_ticket"):
    title = st.text_input("Title")
    priority = st.selectbox("Priority", ["Low", "Medium", "High"])
    status = st.selectbox("Status", ["Open", "Closed"])
    created = st.date_input("Created Date")
    create = st.form_submit_button("Add Ticket")

if create:
    insert_ticket(title, priority, status, str(created))
    st.success("Ticket added")
    st.rerun()

# UPDATE
st.subheader("Update Ticket")
ids = tickets["id"].tolist()
ticket_id = st.selectbox("Select Ticket ID", ids)

new_stat = st.selectbox("New Status", ["Open", "Closed"])
new_pri = st.selectbox("New Priority", ["Low", "Medium", "High"])

if st.button("Update Ticket"):
    update_ticket_status(ticket_id, new_stat)
    update_ticket_priority(ticket_id, new_pri)
    st.success("Ticket updated")
    st.rerun()

# DELETE
st.subheader("Delete Ticket")
delete_id = st.selectbox("Delete which ticket?", ids)

if st.button("Delete Ticket"):
    delete_ticket(delete_id)
    st.warning("Deleted")
    st.rerun()
