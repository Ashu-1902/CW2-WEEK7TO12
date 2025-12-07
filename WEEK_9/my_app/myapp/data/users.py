import sqlite3
from myapp.data.db import connect_database

def get_user_by_username(username):
    """
    Retrieve user by username.
    
    Args:
        username: Username to search for
        
    Returns:
        tuple: User data or None if not found
    """
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM users WHERE username = ?",
        (username,)
    )
    user = cursor.fetchone()
    conn.close()
    return user

def insert_user(username, password_hash, role='user'):
    """
    Insert new user.
    
    Args:
        username: User's login name
        password_hash: Hashed password
        role: User role (default: 'user')
        
    Returns:
        bool: True if successful
    """
    conn = connect_database()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
            (username, password_hash, role)
        )
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        conn.close()
        return False

def get_all_users():
    """
    Retrieve all users from the database.
    
    Returns:
        list: All users
    """
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, role FROM users ORDER BY username")
    users = cursor.fetchall()
    conn.close()
    return users

def update_user_role(username, new_role):
    """
    Update user role.
    
    Args:
        username: Username to update
        new_role: New role value
        
    Returns:
        bool: True if update was successful
    """
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE users SET role = ? WHERE username = ?",
        (new_role, username)
    )
    conn.commit()
    rows_affected = cursor.rowcount
    conn.close()
    return rows_affected > 0

def delete_user(username):
    """
    Delete user from database.
    
    Args:
        username: Username to delete
        
    Returns:
        bool: True if deletion was successful
    """
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM users WHERE username = ?",
        (username,)
    )
    conn.commit()
    rows_affected = cursor.rowcount
    conn.close()
    return rows_affected > 0

def count_users():
    """
    Count total number of users.
    
    Returns:
        int: Number of users
    """
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM users")
    count = cursor.fetchone()[0]
    conn.close()
    return count

def get_users_by_role(role):
    """
    Get users by role.
    
    Args:
        role: Role to filter by
        
    Returns:
        list: Users with specified role
    """
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, username, role FROM users WHERE role = ? ORDER BY username",
        (role,)
    )
    users = cursor.fetchall()
    conn.close()
    return users