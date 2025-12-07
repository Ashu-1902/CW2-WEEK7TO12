import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.abspath(os.path.join(BASE_DIR, "..", "..", "DATA", "intelligence_platform.db"))

def connect_database():
    print(">>> CONNECTING TO:", DB_PATH)   # debug
    return sqlite3.connect(DB_PATH)
