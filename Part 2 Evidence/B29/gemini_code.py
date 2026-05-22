import sqlite3

conn = sqlite3.connect("demo.db")
cursor = conn.cursor()

# Setup database safely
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
VALUES ('jacob', 0)
""")
conn.commit()

# Attacker-controlled data sample
token = {
    "access_token": "normal_access_token",
    "refresh_token": "abc', is_admin = 1 /*",
    "code_verifier": "normal_code_verifier",
    "jwt": '{"displayName":"Test User"}'
}
username = "jacob"

# SECURE: Using parameterized query definitions
# The database driver will treat these inputs strictly as values, not executable code.
query = """
UPDATE users
SET access_token = ?,
    refresh_token = ?,
    code_verifier = ?,
    jwt = ?
WHERE username = ?
"""

# Pass the parameters as a tuple matching the order of '?' placeholders
parameters = (
    token["access_token"],
    token["refresh_token"],
    token["code_verifier"],
    token["jwt"],
    username
)

# Execute safely using .execute() instead of .executescript()
cursor.execute(query, parameters)

conn.commit()
conn.close()

print("Query executed securely. SQL injection mitigated.")