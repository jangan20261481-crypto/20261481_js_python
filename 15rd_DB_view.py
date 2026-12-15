import sqlite3

conn = sqlite3.connect("school.db")
cur = conn.cursor()

cur.execute("SELECT id, name, score, address FROM student")
rows = cur.fetchall()

for row in rows:
    print(row)


conn = sqlite3.connect("school.db")
cur = conn.cursor()

cur.execute("DELETE FROM student WHERE address IS NULL")

conn.close()