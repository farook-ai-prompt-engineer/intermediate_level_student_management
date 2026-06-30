from database.db_connection import get_connection

connection = get_connection()

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL
)
""")

connection.commit()

connection.close()

print("Database and table created successfully.")
