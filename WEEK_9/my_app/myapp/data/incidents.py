import sqlite3
import pandas as pd
from myapp.data.db import connect_database

def insert_incident(title, severity, status, date):
    """
    Insert a new cyber incident into the database.
    
    Args:
        title: Incident title
        severity: Severity level (e.g., 'High', 'Medium', 'Low')
        status: Current status (e.g., 'Open', 'Closed')
        date: Incident date (YYYY-MM-DD)
        
    Returns:
        int: ID of the newly inserted incident
    """
    conn = connect_database()
    cursor = conn.cursor()
    
    cursor.execute(
        "INSERT INTO cyber_incidents (title, severity, status, date) VALUES (?, ?, ?, ?)",
        (title, severity, status, date)
    )
    
    incident_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return incident_id

def get_all_incidents():
    """
    Retrieve all incidents from the database.
    
    Returns:
        pandas.DataFrame: All incidents
    """
    conn = connect_database()
    query = "SELECT * FROM cyber_incidents ORDER BY id DESC"
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

def get_incident_by_id(incident_id):
    """
    Retrieve a specific incident by ID.
    
    Args:
        incident_id: ID of the incident to retrieve
        
    Returns:
        tuple: Incident data or None if not found
    """
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM cyber_incidents WHERE id = ?", (incident_id,))
    incident = cursor.fetchone()
    conn.close()
    return incident

def get_incidents_by_severity(severity):
    """
    Retrieve incidents filtered by severity.
    
    Args:
        severity: Severity level to filter by
        
    Returns:
        pandas.DataFrame: Filtered incidents
    """
    conn = connect_database()
    query = "SELECT * FROM cyber_incidents WHERE severity = ? ORDER BY id DESC"
    df = pd.read_sql_query(query, conn, params=(severity,))
    conn.close()
    return df

def get_incidents_by_status(status):
    """
    Retrieve incidents filtered by status.
    
    Args:
        status: Status to filter by
        
    Returns:
        pandas.DataFrame: Filtered incidents
    """
    conn = connect_database()
    query = "SELECT * FROM cyber_incidents WHERE status = ? ORDER BY id DESC"
    df = pd.read_sql_query(query, conn, params=(status,))
    conn.close()
    return df

def update_incident_status(incident_id, new_status):
    """
    Update the status of an incident.
    
    Args:
        incident_id: ID of the incident to update
        new_status: New status value
        
    Returns:
        bool: True if update was successful
    """
    conn = connect_database()
    cursor = conn.cursor()
    
    cursor.execute(
        "UPDATE cyber_incidents SET status = ? WHERE id = ?",
        (new_status, incident_id)
    )
    
    conn.commit()
    rows_affected = cursor.rowcount
    conn.close()
    
    if rows_affected > 0:
        print(f"✅ Incident #{incident_id} status updated to '{new_status}'.")
        return True
    else:
        print(f"⚠️ No incident found with ID {incident_id}.")
        return False

def update_incident_severity(incident_id, new_severity):
    """
    Update the severity of an incident.
    
    Args:
        incident_id: ID of the incident to update
        new_severity: New severity value
        
    Returns:
        bool: True if update was successful
    """
    conn = connect_database()
    cursor = conn.cursor()
    
    cursor.execute(
        "UPDATE cyber_incidents SET severity = ? WHERE id = ?",
        (new_severity, incident_id)
    )
    
    conn.commit()
    rows_affected = cursor.rowcount
    conn.close()
    return rows_affected > 0

def delete_incident(incident_id):
    """
    Delete an incident from the database.
    
    Args:
        incident_id: ID of the incident to delete
        
    Returns:
        bool: True if deletion was successful
    """
    conn = connect_database()
    cursor = conn.cursor()
    
    cursor.execute(
        "DELETE FROM cyber_incidents WHERE id = ?",
        (incident_id,)
    )
    
    conn.commit()
    rows_affected = cursor.rowcount
    conn.close()
    
    if rows_affected > 0:
        print(f"✅ Incident #{incident_id} deleted successfully.")
        return True
    else:
        print(f"⚠️ No incident found with ID {incident_id}.")
        return False

def count_incidents():
    """
    Count total number of incidents.
    
    Returns:
        int: Number of incidents
    """
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM cyber_incidents")
    count = cursor.fetchone()[0]
    conn.close()
    return count

def get_incidents_by_severity_count():
    """
    Count incidents by severity.
    
    Returns:
        pandas.DataFrame: Incident counts by severity
    """
    conn = connect_database()
    query = """
    SELECT severity, COUNT(*) as count
    FROM cyber_incidents
    GROUP BY severity
    ORDER BY count DESC
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

def get_incidents_by_status_count():
    """
    Count incidents by status.
    
    Returns:
        pandas.DataFrame: Incident counts by status
    """
    conn = connect_database()
    query = """
    SELECT status, COUNT(*) as count
    FROM cyber_incidents
    GROUP BY status
    ORDER BY count DESC
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df