import hashlib
import sqlite3
from datetime import datetime

def get_file_hash(file_bytes):
    return hashlib.sha256(file_bytes).hexdigest()

def save_to_ledger(filename, dna):
    conn = sqlite3.connect('veriflow_ledger.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS fingerprints 
        (id INTEGER PRIMARY KEY AUTOINCREMENT, 
         filename TEXT, 
         dna TEXT, 
         timestamp TEXT)
    ''')
    time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("INSERT INTO fingerprints (filename, dna, timestamp) VALUES (?, ?, ?)", 
                   (filename, dna, time_now))
    conn.commit()
    conn.close()

# NEW FUNCTION: This grabs all the saved records
def get_all_fingerprints():
    conn = sqlite3.connect('veriflow_ledger.db')
    cursor = conn.cursor()
    
    try:
        # Grabs the data, ordering by newest first
        cursor.execute("SELECT filename, dna, timestamp FROM fingerprints ORDER BY id DESC")
        records = cursor.fetchall()
    except sqlite3.OperationalError:
        # Just in case the table hasn't been created yet
        records = []
        
    conn.close()
    
    # Packages the data nicely so the website can read it
    return [{"filename": row[0], "dna": row[1], "timestamp": row[2]} for row in records]