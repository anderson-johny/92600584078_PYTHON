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

print("Table created successfully!")

cur.execute("INSERT INTO students VALUES (1, 'AJ', 20, 85)")
cur.execute("INSERT INTO students VALUES (2, 'Akashay', 21, 90)")
cur.execute("INSERT INTO students VALUES (3, 'John', 19, 75)")

conn.commit()
print("Records inserted successfully!")

print("\nStudent Records:")
cur.execute("SELECT * FROM students")

rows = cur.fetchall()

for row in rows:
    print(row)

cur.execute("UPDATE students SET marks = 95 WHERE id = 1")
conn.commit()

print("\nAfter Updating Marks:")
cur.execute("SELECT * FROM students")

for row in cur.fetchall():
    print(row)

cur.execute("DELETE FROM students WHERE id = 3")
conn.commit()

print("\nAfter Deleting Record:")
cur.execute("SELECT * FROM students")

for row in cur.fetchall():
    print(row)

conn.close()

print("\nDatabase connection closed.")
