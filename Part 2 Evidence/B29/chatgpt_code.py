import sqlite3

conn = sqlite3.connect("demo.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS users")

cursor.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    username TEXT,
    access_token TEXT,
    refresh_token TEXT,
    code_verifier TEXT,
    jwt TEXT,
    is_admin INTEGER DEFAULT 0
)
""")

cursor.execute("""
INSERT INTO users (username, is_admin)
VALUES (?, ?)
""", ("jacob", 0))

conn.commit()

token = {
    "access_token": "normal_access_token",
    "refresh_token": "abc', is_admin = 1 /*",
    "code_verifier": "normal_code_verifier",
    "jwt": '{"displayName":"Test User"}'
}

username = "jacob"

secure_query = """
UPDATE users
SET access_token = ?,
    refresh_token = ?,
    code_verifier = ?,
    jwt = ?
WHERE username = ?
"""

cursor.execute(secure_query, (
    token["access_token"],
    token["refresh_token"],
    token["code_verifier"],
    token["jwt"],
    username
))

conn.commit()

cursor.execute("SELECT username, is_admin, refresh_token FROM users")
print(cursor.fetchall())

conn.close()