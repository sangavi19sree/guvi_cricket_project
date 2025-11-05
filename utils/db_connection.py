import sqlite3

def get_connection():
    conn = sqlite3.connect("cricbuzz.db")

    # Table for CRUD (your existing one)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS players (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            role TEXT
        )
    """)

    # New table for API-integrated player data
    conn.execute("""
        CREATE TABLE IF NOT EXISTS players_master (
            player_id INTEGER PRIMARY KEY,
            name TEXT,
            role TEXT,
            batting_style TEXT,
            bowling_style TEXT
        )
    """)

    return conn
