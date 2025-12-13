import streamlit as st

from myapp.data.users import (
    get_user_by_username,
    insert_user,
    hash_password,
    authenticate_user
)
from myapp.utils.ui import set_app_theme

set_app_theme()



st.set_page_config(page_title="Login", page_icon="🔐")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""
if "role" not in st.session_state:
    st.session_state.role = ""

st.title(" Multi-Domain Intelligence Platform")

if st.session_state.logged_in:

    st.success(f"Welcome, **{st.session_state.username}**!")

    st.subheader("📄 Navigate to Pages")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("📊 Domain"):
            st.switch_page("pages/1_Domain.py")

        if st.button("📈 Analytics"):
            st.switch_page("pages/2_Analytics.py")

        

    with col2:
        
        if st.button("⚙️ Settings"):
            st.switch_page("pages/3_Settings.py")
            
        if st.button("💬 AI Chatbot"):
            st.switch_page("pages/5_AI_chat.py")

    st.divider()

    if st.button("Log out"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.session_state.role = ""
        st.switch_page("Home.py")

    st.stop()

tab_login, tab_register = st.tabs(["🔓 Login", "🆕 Register"])

with tab_login:
    st.subheader("Login")

    username = st.text_input("Username", key="login_user")
    password = st.text_input("Password", type="password", key="login_pass")

    if st.button("Log in"):
        if authenticate_user(username, password):
            user = get_user_by_username(username)

            st.session_state.logged_in = True
            st.session_state.username = username
            st.session_state.role = user[3] if len(user) > 3 else "user"

            st.success("Login successful!")
            st.rerun()
        else:
            st.error("Invalid username or password.")


with tab_register:
    st.subheader("Register New User")

    new_user = st.text_input("Choose Username", key="reg_user")
    new_pass = st.text_input("Choose Password", type="password", key="reg_pass")
    confirm_pass = st.text_input("Confirm Password", type="password", key="reg_confirm")
    role = st.selectbox("Select Role", ["user", "admin"])

    if st.button("Create Account"):
        if not new_user or not new_pass:
            st.warning("Please fill all fields.")
        elif new_pass != confirm_pass:
            st.error("Passwords do not match.")
        else:
            hashed_pw = hash_password(new_pass)

            success = insert_user(new_user, hashed_pw, role)

            if success:
                st.success("Account created successfully! You can log in now.")
            else:
                st.error("Username already exists. Try another.")
