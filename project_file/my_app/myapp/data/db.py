import os
import sqlite3
import pandas as pd


BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

# Database file
DB_PATH = os.path.join(BASE_DIR, "DATA", "intelligence_platform.db")

# CSV files
INCIDENTS_CSV = os.path.join(BASE_DIR, "DATA", "cyber_incidents.csv")
TICKETS_CSV = os.path.join(BASE_DIR, "DATA", "it_tickets.csv")
DATASETS_CSV = os.path.join(BASE_DIR, "DATA", "datasets_metadata.csv")


def connect_database():
    """Return a SQLite database connection."""
    return sqlite3.connect(DB_PATH)


def import_csv_to_db():
    """
    Loads CSV files into the SQLite database.
    Replaces existing tables with fresh data.
    """
    print("=== IMPORTING CSV → DATABASE ===")
    print("Using DB:", DB_PATH)

    conn = sqlite3.connect(DB_PATH)

    if os.path.exists(INCIDENTS_CSV):
        df_inc = pd.read_csv(INCIDENTS_CSV)
        df_inc.to_sql("cyber_incidents", conn, if_exists="replace", index=False)
        print("Imported:", INCIDENTS_CSV)
    else:
        print("NOT FOUND:", INCIDENTS_CSV)

  
    if os.path.exists(TICKETS_CSV):
        df_tickets = pd.read_csv(TICKETS_CSV)
        df_tickets.to_sql("it_tickets", conn, if_exists="replace", index=False)
        print("Imported:", TICKETS_CSV)
    else:
        print("NOT FOUND:", TICKETS_CSV)

    
    if os.path.exists(DATASETS_CSV):
        df_ds = pd.read_csv(DATASETS_CSV)
        df_ds.to_sql("datasets_metadata", conn, if_exists="replace", index=False)
        print("Imported:", DATASETS_CSV)
    else:
        print("NOT FOUND:", DATASETS_CSV)

    conn.close()
    print("=== CSV → DATABASE IMPORT COMPLETED ===")


if __name__ == "__main__":
    import_csv_to_db()
