import sqlite3
conn = sqlite3.connect("student.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    marks INTEGER
)
""")

cur.execute("DELETE FROM students")

data = [
    (1, 'AJ', 20, 85),
    (2, 'Akashay', 21, 90),
    (3, 'John', 19, 75),
    (4, 'Naf', 22, 95),
    (5, 'Karanan', 20, 80)
]

cur.executemany(
    "INSERT INTO students VALUES (?, ?, ?, ?)", data
)

conn.commit()

cur.execute("SELECT * FROM students")

print("Using fetchone():")
print(cur.fetchone())

cur.execute("SELECT * FROM students")

print("\nUsing fetchmany():")
print(cur.fetchmany(3))

cur.execute("SELECT * FROM students")

print("\nUsing fetchall():")
print(cur.fetchall())

conn.close()

print("\nDatabase connection closed.")
