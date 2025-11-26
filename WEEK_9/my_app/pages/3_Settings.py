import streamlit as st

# Page guard
if 'logged_in' not in st.session_state or not st.session_state.logged_in:
    st.error("You must be logged in to view this page")
    if st.button("Go to Login"):
        st.switch_page("Home.py")
    st.stop()

def main():
    st.title("⚙️ Settings & Configuration")
    
    # User profile
    st.header("User Profile")
    
    with st.form("profile_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            st.text_input("Username", value=st.session_state.username, disabled=True)
            st.text_input("Role", value=st.session_state.role, disabled=True)
        
        with col2:
            st.text_input("Email", placeholder="user@example.com")
            st.selectbox("Theme", ["Light", "Dark", "System"])
        
        if st.form_submit_button("Update Profile"):
            st.success("Profile updated successfully!")
    
    st.markdown("---")
    
    # System settings
    st.header("System Configuration")
    
    with st.expander("Notification Settings"):
        col1, col2 = st.columns(2)
        
        with col1:
            st.checkbox("Email notifications", value=True)
            st.checkbox("Security alerts", value=True)
        
        with col2:
            st.checkbox("Performance reports", value=False)
            st.checkbox("Weekly digest", value=True)
    
    with st.expander("Data Preferences"):
        st.slider("Data retention (days)", 30, 365, 90)
        st.selectbox("Default domain", ["Cybersecurity", "Data Science", "IT Operations"])
    
    # Danger zone
    st.markdown("---")
    st.header("🚨 Danger Zone")
    
    with st.expander("Account Management"):
        st.warning("These actions are irreversible")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("Clear Cache", type="secondary"):
                st.rerun()
        
        with col2:
            if st.button("Delete Account", type="primary"):
                st.error("This will permanently delete your account and all data!")

if __name__ == "__main__":
    main()