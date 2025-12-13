import streamlit as st
from myapp.data.users import (
    read_users,
    write_users,
    hash_password,
)
import bcrypt
from myapp.utils.ui import set_app_theme

set_app_theme()

st.set_page_config(page_title="Settings", page_icon="⚙️")

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.error("You must log in first")
    st.stop()

username = st.session_state.username
role = st.session_state.role

st.title("⚙️ Settings")



st.header("🔐 Change Password")

current_pw = st.text_input("Current Password", type="password")
new_pw = st.text_input("New Password", type="password")
confirm_pw = st.text_input("Confirm New Password", type="password")

if st.button("Update Password"):
    users = read_users()

    # Find logged-in user
    user = next((u for u in users if u["username"] == username), None)

    if user is None:
        st.error("User not found!")
        st.stop()

    # Validate old password
    if not bcrypt.checkpw(current_pw.encode(), user["password_hash"]):
        st.error("❌ Incorrect current password.")
    elif new_pw != confirm_pw:
        st.error("❌ New passwords do not match.")
    else:
        # Update password
        user["password_hash"] = hash_password(new_pw)
        write_users(users)
        st.success("✅ Password updated successfully!")


if role == "admin":
    st.divider()
    st.header("👥 User Management (Admin Only)")

    users = read_users()
    usernames = [u["username"] for u in users]

    selected_user = st.selectbox("Select User", usernames)

    user_data = next((u for u in users if u["username"] == selected_user), None)

    if user_data:
        st.write(f"**Role:** {user_data['role']}")
        st.write(f"**ID:** {user_data['id']}")

        st.subheader("Change User Role")
        new_role = st.selectbox("New Role", ["user", "admin"], index=["user", "admin"].index(user_data["role"]))

        if st.button("Update Role"):
            user_data["role"] = new_role
            write_users(users)
            st.success(f"Role updated for **{selected_user}** → {new_role}")

        st.subheader("Reset User Password")

        reset_pw = st.text_input("New Password for User", type="password", key="admin_pw")
        reset_pw_confirm = st.text_input("Confirm Password", type="password", key="admin_pw2")

        if st.button("Reset Password"):
            if reset_pw != reset_pw_confirm:
                st.error("Passwords do not match.")
            else:
                user_data["password_hash"] = hash_password(reset_pw)
                write_users(users)
                st.success(f"Password reset for user **{selected_user}**")
else:
    st.info("ℹ️ Only administrators can manage other users.")

