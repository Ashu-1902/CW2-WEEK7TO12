import streamlit as st

st.title("⚙️ Settings")

st.write("User:", st.session_state.username)
st.write("Role:", st.session_state.role)

if st.button("Log Out"):
    st.session_state.logged_in = False
    st.switch_page("Home.py")
