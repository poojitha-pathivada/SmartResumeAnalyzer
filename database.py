import sqlite3

conn = sqlite3.connect("resume.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS analysis (

id INTEGER PRIMARY KEY AUTOINCREMENT,

filename TEXT,

resume_score INTEGER,

ats_score INTEGER,

role TEXT

)
""")

conn.commit()

conn.close()

print("Database Created Successfully")
