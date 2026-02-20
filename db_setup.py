import sqlite3

conn = sqlite3.connect("company.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE employees (
    id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    salary INTEGER
)
""")

cursor.execute("""
INSERT INTO employees (name, department, salary) VALUES
('Amit', 'IT', 60000),
('Riya', 'HR', 45000),
('John', 'IT', 75000),
('Sara', 'Finance', 80000)
""")

conn.commit()
conn.close()

print("Database created successfully")
