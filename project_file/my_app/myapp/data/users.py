import os
import bcrypt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
USERS_FILE = os.path.join(BASE_DIR, "DATA", "users.txt")



def hash_password(password: str) -> str:
    """Hash password using bcrypt."""
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def verify_password(password: str, hashed: str) -> bool:
    """Validate password using bcrypt."""
    try:
        return bcrypt.checkpw(password.encode(), hashed.encode())
    except:
        return False

def write_users(users_list):
    """
    Write entire list of users back to users.txt.
    """
    ensure_users_file()

    with open(USERS_FILE, "w") as f:
        f.write("id,username,password_hash,role\n")  # header

        for u in users_list:
            f.write(f"{u['id']},{u['username']},{u['password_hash'].decode()},{u['role']}\n")



def ensure_users_file():
    """Ensure users.txt exists."""
    os.makedirs(os.path.dirname(USERS_FILE), exist_ok=True)
    if not os.path.exists(USERS_FILE):
        with open(USERS_FILE, "w") as f:
            f.write("id,username,password_hash,role\n")  # header row



def read_users():
    """Read users.txt and return user dictionaries."""
    ensure_users_file()
    users = []

    with open(USERS_FILE, "r") as f:
        lines = f.readlines()

    # Skip header (first line)
    for line in lines[1:]:
        parts = line.strip().split(",")

        if len(parts) != 4:
            continue  # skip broken lines

        user_id, username, password_hash, role = parts

        # Skip header-like mistakes inside file
        if user_id == "id":
            continue

        users.append({
            "id": int(user_id),
            "username": username,
            "password_hash": password_hash,
            "role": role
        })

    return users


def get_user_by_username(username: str):
    users = read_users()
    for u in users:
        if u["username"] == username:
            return (u["id"], u["username"], u["password_hash"], u["role"])
    return None


def insert_user(username: str, hashed_password: str, role: str) -> bool:
    ensure_users_file()
    users = read_users()

    # Username already exists
    for u in users:
        if u["username"] == username:
            return False

    # New ID = last ID + 1
    new_id = users[-1]["id"] + 1 if users else 1

    with open(USERS_FILE, "a") as f:
        f.write(f"{new_id},{username},{hashed_password},{role}\n")

    return True


def authenticate_user(username: str, password: str) -> bool:
    user = get_user_by_username(username)

    if not user:
        return False

    stored_hash = user[2]
    return verify_password(password, stored_hash)


def update_user_role(username: str, new_role: str) -> bool:
    users = read_users()
    updated = False

    for u in users:
        if u["username"] == username:
            u["role"] = new_role
            updated = True

    if not updated:
        return False

    # Rewrite file
    with open(USERS_FILE, "w") as f:
        f.write("id,username,password_hash,role\n")
        for u in users:
            f.write(f"{u['id']},{u['username']},{u['password_hash']},{u['role']}\n")

    return True

def delete_user(username: str) -> bool:
    users = read_users()
    new_users = [u for u in users if u["username"] != username]

    if len(new_users) == len(users):
        return False  # no deletion

    # Rewrite file
    with open(USERS_FILE, "w") as f:
        f.write("id,username,password_hash,role\n")
        for u in new_users:
            f.write(f"{u['id']},{u['username']},{u['password_hash']},{u['role']}\n")

    return True
