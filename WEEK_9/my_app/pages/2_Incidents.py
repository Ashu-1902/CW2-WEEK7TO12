import streamlit as st
from myapp.data.incidents import (
    get_all_incidents, insert_incident, update_incident_status,
    update_incident_severity, delete_incident
)


if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.stop()

st.title("🚨 Cyber Incidents")


inc = get_all_incidents()
st.dataframe(inc, use_container_width=True)

#CRUD OPERATIONS
st.subheader("Add New Incident")

with st.form("add_incident"):
    title = st.text_input("Title")
    severity = st.selectbox("Severity", ["Low", "Medium", "High", "Critical"])
    status = st.selectbox("Status", ["Open", "In Progress", "Resolved"])
    date = st.date_input("Date")
    submitted = st.form_submit_button("Add")

if submitted:
    insert_incident(title, severity, status, str(date))
    st.success("Incident Added!")
    st.rerun()


st.subheader("Update Incident Status")
ids = inc["id"].tolist()
sel_id = st.selectbox("Incident ID", ids)

new_status = st.selectbox("New Status", ["Open", "In Progress", "Resolved"])
if st.button("Update Status"):
    update_incident_status(sel_id, new_status)
    st.success("Updated!")
    st.rerun()


st.subheader("Delete Incident")
del_id = st.selectbox("Delete ID", ids)

if st.button("Delete"):
    delete_incident(del_id)
    st.warning("Incident deleted")
    st.rerun()
