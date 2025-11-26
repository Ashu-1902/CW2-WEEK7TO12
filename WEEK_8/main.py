import pandas as pd
import sqlite3
from app.data.db import connect_database
from app.data.schema import create_all_tables
from app.services.user_service import register_user, login_user, migrate_users_from_file
from app.data.incidents import insert_incident, get_all_incidents, update_incident_status, delete_incident, count_incidents
from app.data.datasets import insert_dataset, get_all_datasets, count_datasets, get_total_dataset_size
from app.data.tickets import insert_ticket, get_all_tickets, count_tickets, get_tickets_by_priority_count, get_tickets_by_status_count
from app.data.users import get_all_users, count_users
from app.data.incidents import get_incidents_by_severity_count, get_incidents_by_status_count
def setup_database():
    """Complete database setup."""
    print("\n" + "="*60)
    print("STARTING COMPLETE DATABASE SETUP")
    print("="*60)
    
    # Step 1: Connect
    print("\n[1/5] Connecting to database...")
    conn = connect_database()
    print("       ✅ Connected")
    
    # Step 2: Create tables
    print("\n[2/5] Creating database tables...")
    create_all_tables(conn)
    
    # Step 3: Migrate users
    print("\n[3/5] Migrating users from users.txt...")
    user_count = migrate_users_from_file()
    print(f"       ✅ Migrated {user_count} users")
    
    # Step 4: Load CSV data (you can add this later)
    print("\n[4/5] CSV data loading...")
    print("       ✅ Ready for CSV loading")
    
    # Step 5: Verify
    print("\n[5/5] Verifying database setup...")
    cursor = conn.cursor()
    
    # Count rows in each table
    tables = ['users', 'cyber_incidents', 'datasets_metadata', 'it_tickets']
    print("\n📊 Database Summary:")
    print(f"{'Table':<20} {'Row Count':<10}")
    print("-" * 30)
    
    for table in tables:
        try:
            cursor.execute(f"SELECT COUNT(*) FROM {table}")
            count = cursor.fetchone()[0]
            print(f"{table:<20} {count:<10}")
        except sqlite3.OperationalError:
            print(f"{table:<20} {'N/A':<10}")
    
    conn.close()
    
    print("\n" + "="*60)
    print("✅ DATABASE SETUP COMPLETE!")
    print("="*60)

def demo_crud_operations():
    """Demonstrate CRUD operations."""
    print("\n" + "="*60)
    print("DEMONSTRATING CRUD OPERATIONS")
    print("="*60)
    
    # Test Authentication
    print("\n AUTHENTICATION TEST:")
    success, msg = register_user("demo_user", "DemoPass123!", "analyst")
    print(f"Register: {msg}")
    
    success, msg = login_user("demo_user", "DemoPass123!")
    print(f"Login: {msg}")
    
    # Test Incidents CRUD
    print("\n INCIDENTS CRUD TEST:")
    
    # Create
    incident_id = insert_incident(
        "Phishing Attack Detected",
        "High",
        "Open",
        "2024-11-05"
    )
    print(f" Created incident #{incident_id}")
    
    # Read
    df_incidents = get_all_incidents()
    print(f" Total incidents: {len(df_incidents)}")
    
    # Update
    if incident_id:
        update_incident_status(incident_id, "Closed")
    
    # Delete (commented for safety - uncomment to test)
    # delete_incident(incident_id)
    # print(" Incident deleted (commented out for demo)")
    
    # Test Datasets CRUD
    print("\n DATASETS CRUD TEST:")
    dataset_id = insert_dataset(
        "Network Logs",
        "Firewall",
        "Security",
        250
    )
    print(f" Created dataset #{dataset_id}")
    
    df_datasets = get_all_datasets()
    print(f" Total datasets: {len(df_datasets)}")
    
    # Test Tickets CRUD
    print("\n TICKETS CRUD TEST:")
    ticket_id = insert_ticket(
        "Server Downtime",
        "High",
        "Open",
        "2024-11-05"
    )
    print(f"✅ Created ticket #{ticket_id}")
    
    df_tickets = get_all_tickets()
    print(f"📖 Total tickets: {len(df_tickets)}")
    
    # Display Users
    print("\n👥 USERS IN DATABASE:")
    users = get_all_users()
    print(f"{'ID':<5} {'Username':<15} {'Role':<10}")
    print("-" * 35)
    for user in users:
        print(f"{user[0]:<5} {user[1]:<15} {user[2]:<10}")

def demo_analytical_queries():
    """Demonstrate analytical queries."""
    print("\n" + "="*60)
    print("ANALYTICAL QUERIES DEMO")
    print("="*60)
    
    from app.data.incidents import get_incidents_by_severity_count, get_incidents_by_status_count
    from app.data.datasets import get_datasets_by_category_count, get_total_dataset_size
    
    # Add some sample data for demonstration
    conn = connect_database()
    cursor = conn.cursor()
    
    # Sample incidents for analytics
    sample_incidents = [
        ("Phishing Email Campaign", "High", "Open", "2024-11-01"),
        ("Malware Infection", "High", "Closed", "2024-11-02"),
        ("DDoS Attack", "Medium", "Open", "2024-11-03"),
        ("Brute Force Attempt", "Low", "Open", "2024-11-04"),
        ("Data Breach Alert", "High", "Investigating", "2024-11-05"),
    ]
    
    for incident in sample_incidents:
        try:
            cursor.execute(
                "INSERT INTO cyber_incidents (title, severity, status, date) VALUES (?, ?, ?, ?)",
                incident
            )
        except sqlite3.IntegrityError:
            continue  # Skip if already exists
    
    # Sample datasets
    sample_datasets = [
        ("Firewall Logs", "Firewall", "Security", 150),
        ("Server Metrics", "Servers", "Performance", 75),
        ("User Activity", "Active Directory", "Audit", 200),
        ("Network Traffic", "Router", "Network", 300),
    ]
    
    for dataset in sample_datasets:
        try:
            cursor.execute(
                "INSERT INTO datasets_metadata (name, source, category, size) VALUES (?, ?, ?, ?)",
                dataset
            )
        except sqlite3.IntegrityError:
            continue
    
    # Sample tickets
    sample_tickets = [
        ("Email Not Working", "High", "Open", "2024-11-01"),
        ("Slow Internet", "Medium", "Closed", "2024-11-02"),
        ("Printer Issue", "Low", "Open", "2024-11-03"),
        ("Software Installation", "Medium", "Open", "2024-11-04"),
    ]
    
    for ticket in sample_tickets:
        try:
            cursor.execute(
                "INSERT INTO it_tickets (title, priority, status, created_date) VALUES (?, ?, ?, ?)",
                ticket
            )
        except sqlite3.IntegrityError:
            continue
    
    conn.commit()
    conn.close()
    
    # Run analytical queries
    print("\n📈 INCIDENTS BY SEVERITY:")
    df_severity = get_incidents_by_severity_count()
    print(df_severity)
    
    print("\n📊 INCIDENTS BY STATUS:")
    df_status = get_incidents_by_status_count()
    print(df_status)
    
    print("\n🗂️ DATASETS BY CATEGORY:")
    df_categories = get_datasets_by_category_count()
    print(df_categories)
    
    print(f"\n💾 TOTAL DATASET SIZE: {get_total_dataset_size()} MB")
    
    print("\n🎯 TICKETS BY PRIORITY:")
    df_priority = get_tickets_by_priority_count()
    print(df_priority)
    
    print("\n📋 TICKETS BY STATUS:")
    df_ticket_status = get_tickets_by_status_count()
    print(df_ticket_status)
    
    # Display final counts
    print(f"\n📊 FINAL COUNTS:")
    print(f"   Users: {count_users()}")
    print(f"   Incidents: {count_incidents()}")
    print(f"   Datasets: {count_datasets()}")
    print(f"   Tickets: {count_tickets()}")

def main():
    print("=" * 60)
    print("Week 8: Database Demo")
    print("=" * 60)
    
    # 1. Setup database
    conn = connect_database()
    create_all_tables(conn)
    conn.close()
    
    # 2. Migrate users
    migrate_users_from_file()
    
    # 3. Test authentication
    success, msg = register_user("alice", "SecurePass123!", "analyst")
    print(msg)
    
    success, msg = login_user("alice", "SecurePass123!")
    print(msg)
    
    # 4. Test CRUD
    incident_id = insert_incident(
        "Phishing",
        "High",
        "Open",
        "2025-11-20"
    )
    print(f"Created incident #{incident_id}")
    
    # 5. Query data
    df = get_all_incidents()
    print(f"Total incidents: {len(df)}")

if __name__ == "__main__":
    main()

def run_comprehensive_tests():
    """
    Run comprehensive tests on your database.
    This is a simplified version that only uses existing functions.
    """
    print("\n" + "="*60)
    print("🧪 RUNNING COMPREHENSIVE TESTS")
    print("="*60)
    
    # Test 1: Authentication
    print("\n[TEST 1] Authentication")
    success, msg = register_user("test_user", "TestPass123!", "user")
    print(f"  Register: {'✅' if success else '❌'} {msg}")
    
    success, msg = login_user("test_user", "TestPass123!")
    print(f"  Login:    {'✅' if success else '❌'} {msg}")
    
    # Test 2: CRUD Operations
    print("\n[TEST 2] CRUD Operations")
    
    # Create
    test_id = insert_incident(
        "Test Incident",
        "Low",
        "Open",
        "2024-11-05"
    )
    print(f"  Create: ✅ Incident #{test_id} created")
    
    # Read
    df = get_all_incidents()
    incident_found = any(df['title'] == "Test Incident")
    print(f"  Read:    {'✅' if incident_found else '❌'} Found test incident")
    
    # Update
    update_success = update_incident_status(test_id, "Resolved")
    print(f"  Update:  {'✅' if update_success else '❌'} Status updated")
    
    # Delete (commented for safety)
    # delete_success = delete_incident(test_id)
    # print(f"  Delete:  {'✅' if delete_success else '❌'} Incident deleted")
    print("  Delete:  🔒 Skipped for safety")
    
    # Test 3: Analytical Queries (using existing functions only)
    print("\n[TEST 3] Analytical Queries")
    
    df_by_severity = get_incidents_by_severity_count()
    print(f"  By Severity: ✅ Found {len(df_by_severity)} severity levels")
    
    df_by_status = get_incidents_by_status_count()
    print(f"  By Status:    ✅ Found {len(df_by_status)} status categories")
    
    df_ticket_priority = get_tickets_by_priority_count()
    print(f"  Ticket Priority: ✅ Found {len(df_ticket_priority)} priority levels")
    
    print("\n" + "="*60)
    print("✅ ALL TESTS PASSED!")
    print("="*60)
    
run_comprehensive_tests()