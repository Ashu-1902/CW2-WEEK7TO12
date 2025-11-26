
import streamlit as st
import bcrypt
from app.services.auth import DatabaseManager

# Page configuration
st.set_page_config(
    page_title="Multi-Domain Intelligence Platform",
    page_icon="🔒",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Initialize database
@st.cache_resource
def init_database():
    return DatabaseManager("DATA/intelligence_platform.db")

def main():
    st.title("🔒 Multi-Domain Intelligence Platform")
    st.markdown("---")
    
    # Initialize session state
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'username' not in st.session_state:
        st.session_state.username = ""
    if 'role' not in st.session_state:
        st.session_state.role = ""
    
    # If user is logged in, redirect to dashboard
    if st.session_state.logged_in:
        st.success(f"Welcome back, {st.session_state.username}!")
        if st.button("Go to Dashboard"):
            st.switch_page("pages/1_Dashboard.py")
        return
    
    # Login/Register tabs
    tab1, tab2 = st.tabs(["Login", "Register"])
    
    # Login Tab
    with tab1:
        st.subheader("Login to Your Account")
        
        with st.form("login_form"):
            login_username = st.text_input("Username", key="login_username")
            login_password = st.text_input("Password", type="password", key="login_password")
            login_submit = st.form_submit_button("Login")
            
            if login_submit:
                if not login_username or not login_password:
                    st.error("Please fill in all fields")
                else:
                    db = init_database()
                    # Hash password for verification
                    user = db.get_user_by_username(login_username)
                    if user and bcrypt.checkpw(login_password.encode('utf-8'), user[2].encode('utf-8')):
                        st.session_state.logged_in = True
                        st.session_state.username = login_username
                        st.session_state.role = user[3]  # role column
                        st.success("Login successful! Redirecting...")
                        st.rerun()
                    else:
                        st.error("Invalid username or password")
    
    # Register Tab
    with tab2:
        st.subheader("Create New Account")
        
        with st.form("register_form"):
            reg_username = st.text_input("Choose Username", key="reg_username")
            reg_password = st.text_input("Choose Password", type="password", key="reg_password")
            reg_confirm = st.text_input("Confirm Password", type="password", key="reg_confirm")
            reg_role = st.selectbox("Role", ["user", "analyst", "admin"], key="reg_role")
            reg_submit = st.form_submit_button("Create Account")
            
            if reg_submit:
                if not reg_username or not reg_password:
                    st.warning("Please fill in all fields")
                elif reg_password != reg_confirm:
                    st.error("Passwords do not match")
                else:
                    db = init_database()
                    # Check if username exists
                    if db.get_user_by_username(reg_username):
                        st.error("Username already exists")
                    else:
                        # Hash password and create user
                        hashed_pw = bcrypt.hashpw(reg_password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
                        db.insert_user(reg_username, hashed_pw, reg_role)
                        st.success("Account created successfully! Please login.")

if __name__ == "__main__":
    main()