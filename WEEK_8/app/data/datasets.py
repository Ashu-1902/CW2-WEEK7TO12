import sqlite3
import pandas as pd
from app.data.db import connect_database

def insert_dataset(name, source, category, size):
    """
    Insert a new dataset into the database.
    
    Args:
        name: Dataset name
        source: Data source
        category: Dataset category
        size: Dataset size in MB
        
    Returns:
        int: ID of the newly inserted dataset
    """
    conn = connect_database()
    cursor = conn.cursor()
    
    cursor.execute(
        "INSERT INTO datasets_metadata (name, source, category, size) VALUES (?, ?, ?, ?)",
        (name, source, category, size)
    )
    
    dataset_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return dataset_id

def get_all_datasets():
    """
    Retrieve all datasets from the database.
    
    Returns:
        pandas.DataFrame: All datasets
    """
    conn = connect_database()
    query = "SELECT * FROM datasets_metadata ORDER BY id DESC"
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

def get_dataset_by_id(dataset_id):
    """
    Retrieve a specific dataset by ID.
    
    Args:
        dataset_id: ID of the dataset to retrieve
        
    Returns:
        tuple: Dataset data or None if not found
    """
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM datasets_metadata WHERE id = ?", (dataset_id,))
    dataset = cursor.fetchone()
    conn.close()
    return dataset

def get_datasets_by_category(category):
    """
    Retrieve datasets filtered by category.
    
    Args:
        category: Category to filter by
        
    Returns:
        pandas.DataFrame: Filtered datasets
    """
    conn = connect_database()
    query = "SELECT * FROM datasets_metadata WHERE category = ? ORDER BY id DESC"
    df = pd.read_sql_query(query, conn, params=(category,))
    conn.close()
    return df

def get_datasets_by_source(source):
    """
    Retrieve datasets filtered by source.
    
    Args:
        source: Source to filter by
        
    Returns:
        pandas.DataFrame: Filtered datasets
    """
    conn = connect_database()
    query = "SELECT * FROM datasets_metadata WHERE source = ? ORDER BY id DESC"
    df = pd.read_sql_query(query, conn, params=(source,))
    conn.close()
    return df

def update_dataset_size(dataset_id, new_size):
    """
    Update the size of a dataset.
    
    Args:
        dataset_id: ID of the dataset to update
        new_size: New size value
        
    Returns:
        bool: True if update was successful
    """
    conn = connect_database()
    cursor = conn.cursor()
    
    cursor.execute(
        "UPDATE datasets_metadata SET size = ? WHERE id = ?",
        (new_size, dataset_id)
    )
    
    conn.commit()
    rows_affected = cursor.rowcount
    conn.close()
    return rows_affected > 0

def update_dataset_category(dataset_id, new_category):
    """
    Update the category of a dataset.
    
    Args:
        dataset_id: ID of the dataset to update
        new_category: New category value
        
    Returns:
        bool: True if update was successful
    """
    conn = connect_database()
    cursor = conn.cursor()
    
    cursor.execute(
        "UPDATE datasets_metadata SET category = ? WHERE id = ?",
        (new_category, dataset_id)
    )
    
    conn.commit()
    rows_affected = cursor.rowcount
    conn.close()
    return rows_affected > 0

def delete_dataset(dataset_id):
    """
    Delete a dataset from the database.
    
    Args:
        dataset_id: ID of the dataset to delete
        
    Returns:
        bool: True if deletion was successful
    """
    conn = connect_database()
    cursor = conn.cursor()
    
    cursor.execute(
        "DELETE FROM datasets_metadata WHERE id = ?",
        (dataset_id,)
    )
    
    conn.commit()
    rows_affected = cursor.rowcount
    conn.close()
    return rows_affected > 0

def count_datasets():
    """
    Count total number of datasets.
    
    Returns:
        int: Number of datasets
    """
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM datasets_metadata")
    count = cursor.fetchone()[0]
    conn.close()
    return count

def get_datasets_by_category_count():
    """
    Count datasets by category.
    
    Returns:
        pandas.DataFrame: Dataset counts by category
    """
    conn = connect_database()
    query = """
    SELECT category, COUNT(*) as count
    FROM datasets_metadata
    GROUP BY category
    ORDER BY count DESC
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

def get_total_dataset_size():
    """
    Calculate total size of all datasets.
    
    Returns:
        int: Total size in MB
    """
    conn = connect_database()
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(size) FROM datasets_metadata")
    total_size = cursor.fetchone()[0] or 0
    conn.close()
    return total_size

def get_datasets_by_category_count():
    """
    Count datasets by category.
    
    Returns:
        pandas.DataFrame: Dataset counts by category
    """
    conn = connect_database()
    query = """
    SELECT category, COUNT(*) as count
    FROM datasets_metadata
    GROUP BY category
    ORDER BY count DESC
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df