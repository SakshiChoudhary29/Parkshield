"""Password hashing and authentication helpers for the PARKSHIELD admin login."""
import hashlib
import hmac
import os

ITERATIONS = 600_000
SALT_BYTES = 16


def hash_password(password: str) -> str:
    """Create a salted PBKDF2-SHA256 password hash for database storage."""
    if len(password) < 8:
        raise ValueError("Password must be at least 8 characters long")
    salt = os.urandom(SALT_BYTES)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, ITERATIONS)
    return f"pbkdf2_sha256${ITERATIONS}${salt.hex()}${digest.hex()}"


def verify_password(password: str, stored: str) -> bool:
    try:
        scheme, count, salt_hex, digest_hex = stored.split("$")
        if scheme != "pbkdf2_sha256":
            return False
        rounds = int(count)
        if not 100_000 <= rounds <= 2_000_000:
            return False
        salt = bytes.fromhex(salt_hex)
        expected = bytes.fromhex(digest_hex)
        if len(salt) != SALT_BYTES or len(expected) != 32:
            return False
        actual = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, rounds)
        return hmac.compare_digest(actual, expected)
    except (ValueError, TypeError, AttributeError):
        return False


def authenticate(connection, username: str, password: str) -> bool:
    """Verify credentials, using a parameterized query and hashed passwords."""
    if not 3 <= len(username) <= 50 or not password:
        return False
    cursor = connection.cursor()
    try:
        cursor.execute("SELECT password_hash FROM admins WHERE username = %s", (username,))
        row = cursor.fetchone()
        return row is not None and verify_password(password, row[0])
    finally:
        cursor.close()
