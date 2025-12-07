import streamlit as st
from hashlib import sha256
from myapp.data.users import get_user_by_username, insert_user

st.set_page_config(page_title="Login", page_icon="🔐")

# --- SESSION STATE INIT ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""
if "role" not in st.session_state:
    st.session_state.role = ""

st.title("🔐 Multi-Domain Intelligence Platform")

if st.session_state.logged_in:

    st.success(f"Welcome, **{st.session_state.username}**!")

    st.subheader("📄 Navigate to Pages")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("📊 Dashboard"):
            st.switch_page("pages/1_Dashboard.py")

        if st.button("🚨 Incidents"):
            st.switch_page("pages/2_Incidents.py")

        if st.button("🎫 Tickets"):
            st.switch_page("pages/4_Tickets.py")

    with col2:
        if st.button("👥 Users"):
            st.switch_page("pages/3_Users.py")

        if st.button("📈 Analytics"):
            st.switch_page("pages/5_Analytics.py")

        if st.button("⚙️ Settings"):
            st.switch_page("pages/6_Settings.py")

    st.divider()

    if st.button("Log out"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.session_state.role = ""
        st.switch_page("Home.py")

    st.stop()

tab_login, tab_register = st.tabs(["🔓 Login", "🆕 Register"])

# login and register forms
with tab_login:
    st.subheader("Login")

    username = st.text_input("Username", key="login_user")
    password = st.text_input("Password", type="password", key="login_pass")

    if st.button("Log in"):
        user = get_user_by_username(username)  # (id, username, password_hash, role)

        if user and user[2] == sha256(password.encode()).hexdigest():
            st.session_state.logged_in = True
            st.session_state.username = username
            st.session_state.role = user[3] if len(user) > 3 else "user"

            st.success("Login successful!")
            st.rerun()
        else:
            st.error("Invalid username or password.")

# registration form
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
            # Hash password for storage
            hashed = sha256(new_pass.encode()).hexdigest()

            success = insert_user(new_user, hashed, role)

            if success:
                st.success("Account created successfully! Now you can log in.")
            else:
                st.error("Username already exists. Try another.")
