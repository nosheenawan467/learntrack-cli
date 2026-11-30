
import psycopg
from src.config import DB_CONFIG


def get_connection():
    """Create and return a PostgreSQL connection."""

    try:
        connection = psycopg.connect(**DB_CONFIG)
        return connection

    except psycopg.Error as error:
        print(f"Database connection failed: {error}")
        return None
