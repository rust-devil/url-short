import sqlite3
from datetime import datetime

DATABASE = "urls.db"


def get_connection():
    """
    Creates a new SQLite connection.
    Each function opens and closes its own connection.
    """
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """
    Creates the table if it doesn't already exist.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS urls (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            original_url TEXT NOT NULL,

            short_code TEXT UNIQUE NOT NULL,

            clicks INTEGER DEFAULT 0,

            created_at TEXT NOT NULL

        )
    """)

    conn.commit()
    conn.close()


def save_url(original_url, short_code):
    """
    Saves a new shortened URL.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO urls
        (
            original_url,
            short_code,
            created_at
        )
        VALUES (?, ?, ?)
        """,
        (
            original_url,
            short_code,
            datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        )
    )

    conn.commit()
    conn.close()


def get_url_by_code(short_code):
    """
    Returns one row matching the short code.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM urls
        WHERE short_code = ?
        """,
        (short_code,)
    )

    row = cursor.fetchone()

    conn.close()

    return row


def short_code_exists(short_code):
    """
    Checks whether a short code already exists.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id
        FROM urls
        WHERE short_code = ?
        """,
        (short_code,)
    )

    result = cursor.fetchone()

    conn.close()

    return result is not None


def increment_clicks(short_code):
    """
    Adds one click whenever someone opens the short URL.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE urls
        SET clicks = clicks + 1
        WHERE short_code = ?
        """,
        (short_code,)
    )

    conn.commit()
    conn.close()


def get_all_urls():
    """
    Returns every shortened URL.
    Useful for an admin dashboard.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM urls
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


def delete_url(short_code):
    """
    Deletes a shortened URL.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM urls
        WHERE short_code = ?
        """,
        (short_code,)
    )

    conn.commit()
    conn.close()