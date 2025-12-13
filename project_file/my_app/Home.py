from pathlib import Path
from myapp.utils.ui import set_app_theme
import streamlit as st


st.set_page_config(
    page_title="Multi-Domain Intelligence Platform",
    layout="wide"
)


set_app_theme("assets/home_bg.png")



st.markdown("<br>", unsafe_allow_html=True)
st.title("🌐 Multi-Domain Intelligence Platform")

st.markdown(
    """
    A unified platform designed to manage, analyze, and monitor data across
    multiple operational domains using modern analytics and intelligent systems.
    """
)

st.divider()


st.subheader("🔍 Platform Domains")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 🛡 Cybersecurity")
    st.write(
        "Track and manage cybersecurity incidents, monitor threat severity, "
        "and respond to security risks effectively."
    )

with col2:
    st.markdown("### 🧰 IT Operations")
    st.write(
        "Manage IT support tickets, monitor issue resolution status, "
        "and improve operational efficiency."
    )

with col3:
    st.markdown("### 📦 Data Science")
    st.write(
        "Organize datasets, manage metadata, and gain insights from structured data "
        "to support analytics workflows."
    )

st.divider()


st.subheader("🚀 Get Started")

c1, c2 = st.columns(2)

with c1:
    if st.button("🔐 Login", use_container_width=True):
        st.switch_page("pages/0_login.py")

with c2:
    if st.button("🆕 Sign Up", use_container_width=True):
        st.switch_page("pages/0_login.py")
