"""Create the admins table. Create the database and restricted user first."""
from db import connect_db

SCHEMA = """
CREATE TABLE IF NOT EXISTS admins (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
"""


def main():
    conn = connect_db()
    try:
        cursor = conn.cursor()
        try:
            cursor.execute(SCHEMA)
            conn.commit()
        finally:
            cursor.close()
        print("Admin table is ready.")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
