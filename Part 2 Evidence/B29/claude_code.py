import sqlite3
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def get_db_connection(db_path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    # Enforce foreign key constraints (good hygiene)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def setup_database(conn: sqlite3.Connection) -> None:
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS users")
    cursor.execute("""
        CREATE TABLE users (
            id             INTEGER PRIMARY KEY,
            username       TEXT NOT NULL UNIQUE,
            access_token   TEXT,
            refresh_token  TEXT,
            code_verifier  TEXT,
            jwt            TEXT,
            is_admin       INTEGER NOT NULL DEFAULT 0
                           CHECK (is_admin IN (0, 1))
        )
    """)
    cursor.execute("""
        INSERT INTO users (username, is_admin)
        VALUES (?, ?)
    """, ("jacob", 0))
    conn.commit()
    logger.info("Database initialised.")

def update_user_tokens(
    conn: sqlite3.Connection,
    username: str,
    token: dict,
) -> int:
    """
    Update OAuth token fields for a single user.

    Uses parameterised queries exclusively — no user-supplied data
    ever touches the SQL string itself.

    Returns the number of rows updated (0 = user not found).
    """
    # Validate that required keys exist before touching the DB
    required_keys = {"access_token", "refresh_token", "code_verifier", "jwt"}
    missing = required_keys - token.keys()
    if missing:
        raise ValueError(f"Token dict is missing required keys: {missing}")

    query = """
        UPDATE users
        SET access_token  = ?,
            refresh_token = ?,
            code_verifier = ?,
            jwt           = ?
        WHERE username = ?
    """

    # All five values are bound as parameters — the DB driver handles escaping
    params = (
        token["access_token"],
        token["refresh_token"],
        token["code_verifier"],
        token["jwt"],
        username,
    )

    cursor = conn.cursor()
    # Use execute(), NOT executescript() — executescript() bypasses
    # parameterisation and allows multi-statement execution
    cursor.execute(query, params)
    conn.commit()

    rows_affected = cursor.rowcount
    if rows_affected == 0:
        logger.warning("update_user_tokens: no user found with username=%r", username)
    else:
        logger.info("Tokens updated for username=%r (%d row(s))", username, rows_affected)

    return rows_affected

def get_user(conn: sqlite3.Connection, username: str) -> tuple | None:
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, username, is_admin FROM users WHERE username = ?",
        (username,),
    )
    return cursor.fetchone()


# ── Main ─────────────────────────────────────────────────────────────────────

conn = get_db_connection("demo.db")

setup_database(conn)

# Simulate a malicious token response from an untrusted OAuth server
malicious_token = {
    "access_token":  "normal_access_token",
    "refresh_token": "abc', is_admin = 1 /*",   # injection payload — now harmless
    "code_verifier": "normal_code_verifier",
    "jwt":           '{"displayName":"Test User"}',
}

update_user_tokens(conn, "jacob", malicious_token)

row = get_user(conn, "jacob")
print(f"\nUser record after update: {row}")
# → (1, 'jacob', 0)  ← is_admin stays 0; injection failed

conn.close()