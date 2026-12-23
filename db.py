"""MySQL connection settings loaded from environment or a local .env file."""
import os

import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def connect_db():
    names = ("DB_HOST", "DB_NAME", "DB_USER", "DB_PASSWORD")
    missing = [name for name in names if not os.getenv(name)]
    if missing:
        raise ValueError("Missing database configuration: " + ", ".join(missing))
    if os.environ["DB_USER"] == "your_app_user" or os.environ["DB_PASSWORD"] == "replace_with_your_password":
        raise ValueError("Replace the example database credentials in your local .env")
    try:
        port = int(os.getenv("DB_PORT", "3306"))
    except ValueError as exc:
        raise ValueError("DB_PORT must be a number") from exc
    if not 1 <= port <= 65535:
        raise ValueError("DB_PORT must be between 1 and 65535")
    return mysql.connector.connect(
        host=os.environ["DB_HOST"],
        port=port,
        database=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
    )
