import sqlite3
import pandas as pd
from myapp.data.db import connect_database

def insert_ticket(title, priority, status, created_date):
    """
    Insert a new IT ticket into the database.
    
    Args:
        title: Ticket title
        priority: Priority level (e.g., 'High', 'Medium', 'Low')
        status: Current status (e.g., 'Open', 'Closed')
        created_date: Creation date (YYYY-MM-DD)
        
    Returns:
        int: ID of the newly inserted ticket
    """
    conn = connect_database()
    cursor = conn.cursor()
    
    cursor.execute(
        "INSERT INTO it_tickets (title, priority, status, created_date) VALUES (?, ?, ?, ?)",
        (title, priority, status, created_date)
    )
    
    ticket_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return ticket_id

def get_all_tickets():
    """
    Retrieve all tickets from the database.
    
    Returns:
        pandas.DataFrame: All tickets
    """
    conn = connect_database()
    query = "SELECT * FROM it_tickets ORDER BY id DESC"
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

def get_ticket_by_id(ticket_id):
    """
    Retrieve a specific ticket by ID.
    
    Args:
        ticket_id: ID of the ticket to retrieve
        
    Returns:
        tuple: Ticket data or None if not found
    """
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM it_tickets WHERE id = ?", (ticket_id,))
    ticket = cursor.fetchone()
    conn.close()
    return ticket

def get_tickets_by_priority(priority):
    """
    Retrieve tickets filtered by priority.
    
    Args:
        priority: Priority level to filter by
        
    Returns:
        pandas.DataFrame: Filtered tickets
    """
    conn = connect_database()
    query = "SELECT * FROM it_tickets WHERE priority = ? ORDER BY id DESC"
    df = pd.read_sql_query(query, conn, params=(priority,))
    conn.close()
    return df

def get_tickets_by_status(status):
    """
    Retrieve tickets filtered by status.
    
    Args:
        status: Status to filter by
        
    Returns:
        pandas.DataFrame: Filtered tickets
    """
    conn = connect_database()
    query = "SELECT * FROM it_tickets WHERE status = ? ORDER BY id DESC"
    df = pd.read_sql_query(query, conn, params=(status,))
    conn.close()
    return df

def update_ticket_status(ticket_id, new_status):
    """
    Update the status of a ticket.
    
    Args:
        ticket_id: ID of the ticket to update
        new_status: New status value
        
    Returns:
        bool: True if update was successful
    """
    conn = connect_database()
    cursor = conn.cursor()
    
    cursor.execute(
        "UPDATE it_tickets SET status = ? WHERE id = ?",
        (new_status, ticket_id)
    )
    
    conn.commit()
    rows_affected = cursor.rowcount
    conn.close()
    return rows_affected > 0

def update_ticket_priority(ticket_id, new_priority):
    """
    Update the priority of a ticket.
    
    Args:
        ticket_id: ID of the ticket to update
        new_priority: New priority value
        
    Returns:
        bool: True if update was successful
    """
    conn = connect_database()
    cursor = conn.cursor()
    
    cursor.execute(
        "UPDATE it_tickets SET priority = ? WHERE id = ?",
        (new_priority, ticket_id)
    )
    
    conn.commit()
    rows_affected = cursor.rowcount
    conn.close()
    return rows_affected > 0

def delete_ticket(ticket_id):
    """
    Delete a ticket from the database.
    
    Args:
        ticket_id: ID of the ticket to delete
        
    Returns:
        bool: True if deletion was successful
    """
    conn = connect_database()
    cursor = conn.cursor()
    
    cursor.execute(
        "DELETE FROM it_tickets WHERE id = ?",
        (ticket_id,)
    )
    
    conn.commit()
    rows_affected = cursor.rowcount
    conn.close()
    return rows_affected > 0

def count_tickets():
    """
    Count total number of tickets.
    
    Returns:
        int: Number of tickets
    """
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM it_tickets")
    count = cursor.fetchone()[0]
    conn.close()
    return count

def get_tickets_by_priority_count():
    """
    Count tickets by priority.
    
    Returns:
        pandas.DataFrame: Ticket counts by priority
    """
    conn = connect_database()
    query = """
    SELECT priority, COUNT(*) as count
    FROM it_tickets
    GROUP BY priority
    ORDER BY count DESC
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

def get_tickets_by_status_count():
    """
    Count tickets by status.
    
    Returns:
        pandas.DataFrame: Ticket counts by status
    """
    conn = connect_database()
    query = """
    SELECT status, COUNT(*) as count
    FROM it_tickets
    GROUP BY status
    ORDER BY count DESC
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df