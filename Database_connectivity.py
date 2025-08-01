import sqlite3

# Create and connect to database
conn = sqlite3.connect("example.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    marks INTEGER
)
""")

# Insert data
id_ = int(input("Enter student ID: "))
name = input("Enter student name: ")
marks = int(input("Enter marks: "))

cursor.execute("INSERT INTO students (id, name, marks) VALUES (?, ?, ?)", (id_, name, marks))
conn.commit()

# Display data
cursor.execute("SELECT * FROM students")
print("\nStudent Records:")
for row in cursor.fetchall():
    print(f"ID: {row[0]}, Name: {row[1]}, Marks: {row[2]}")

conn.close()
