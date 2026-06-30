import sqlite3

DATABASE_PATH = "database/students.db"


def get_connection():
    """
    Create and return a SQLite database connection.
    """

    return sqlite3.connect(DATABASE_PATH)
