import streamlit as st
from myapp.data.incidents import get_incidents_by_status_count
from myapp.data.tickets import get_tickets_by_priority_count

st.title("📈 Analytics")

st.subheader("Incidents by Status")
inc = get_incidents_by_status_count()
st.bar_chart(inc, x="status", y="count")

st.subheader("Tickets by Priority")
tik = get_tickets_by_priority_count()
st.bar_chart(tik, x="priority", y="count")
