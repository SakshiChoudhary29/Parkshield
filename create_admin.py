"""Interactively create an admin account; never store plaintext passwords."""
from getpass import getpass
from auth import hash_password
from db import connect_db


def main():
    username = input("New admin username (3-50 characters): ").strip()
    if not 3 <= len(username) <= 50:
        raise SystemExit("Username must be 3 to 50 characters long.")
    password = getpass("New admin password (at least 8 characters): ")
    confirm = getpass("Confirm password: ")
    if password != confirm:
        raise SystemExit("Passwords do not match.")
    try:
        digest = hash_password(password)
    except ValueError as err:
        raise SystemExit(str(err)) from err
    finally:
        del password, confirm

    conn = connect_db()
    try:
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO admins (username, password_hash) VALUES (%s, %s)",
                (username, digest),
            )
            conn.commit()
        finally:
            cursor.close()
        print("Admin account created.")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
