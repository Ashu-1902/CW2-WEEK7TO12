import streamlit as st
from myapp.data.users import count_users
from myapp.data.incidents import count_incidents
from myapp.data.tickets import count_tickets

# PAGE GUARD
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.error("Please log in first.")
    st.stop()

st.title("📊 Dashboard")

col1, col2, col3 = st.columns(3)
col1.metric("Total Users", count_users())
col2.metric("Cyber Incidents", count_incidents())
col3.metric("IT Tickets", count_tickets())

st.success(f"Welcome back, {st.session_state.username}!")

st.divider()

if st.button("Log out"):
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.switch_page("Home.py")
