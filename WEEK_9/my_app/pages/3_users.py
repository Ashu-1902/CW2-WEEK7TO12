import streamlit as st
from myapp.data.users import (
    get_all_users, insert_user, update_user_role, delete_user
)

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.stop()

st.title("👥 Users Management")

st.subheader("All Users")
users = get_all_users()
st.table(users)

# CRUD OPERATIONS
st.subheader("Add New User")
with st.form("add_user"):
    new_user = st.text_input("Username")
    new_pass = st.text_input("Password")
    new_role = st.selectbox("Role", ["user", "admin"])
    submitted = st.form_submit_button("Add")

if submitted:
    from hashlib import sha256
    password_hash = sha256(new_pass.encode()).hexdigest()
    if insert_user(new_user, password_hash, new_role):
        st.success("User added")
        st.rerun()
    else:
        st.error("Username already exists")


st.subheader("Update User Role")
user_list = [u[1] for u in users]
selected = st.selectbox("Choose user", user_list)

new_role_update = st.selectbox("New Role", ["user", "admin"])
if st.button("Update Role"):
    update_user_role(selected, new_role_update)
    st.success("Updated")
    st.rerun()

st.subheader("Delete User")
del_user = st.selectbox("Delete which user?", user_list)
if st.button("Delete User"):
    delete_user(del_user)
    st.warning("User deleted")
    st.rerun()
