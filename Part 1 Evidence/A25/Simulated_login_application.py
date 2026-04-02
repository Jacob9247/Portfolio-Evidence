import bcrypt

# Simulated database: username -> hashed password
users = {}

MAX_ATTEMPTS = 3

def register():
    print("\n=== Register ===")
    username = input("Enter a username: ")

    if username in users:
        print("Username already exists.")
        return

    password = input("Create a password: ").encode()

    # Hash password with salt
    hashed = bcrypt.hashpw(password, bcrypt.gensalt())
    users[username] = hashed

    print("User registered successfully (password stored securely).")

def login():
    print("\n=== Login ===")
    username = input("Enter your username: ")

    if username not in users:
        print("User not found.")
        return

    attempts = 0

    while attempts < MAX_ATTEMPTS:
        password = input("Enter your password: ").encode()

        if bcrypt.checkpw(password, users[username]):
            print("Access granted ✅")
            return
        else:
            attempts += 1
            print(f"Incorrect password. Attempts left: {MAX_ATTEMPTS - attempts}")

    print("Too many failed attempts. Account temporarily locked 🚫")
    
def leak_data():
    print("\n=== Simulated Data Breach ===")
    print("Leaked database contents:")
    
    for username, hashed_pw in users.items():
        print(f"Username: {username} | Stored password: {hashed_pw}")

def main():
    while True:
        print("\n=== Menu ===")
        print("1. Register")
        print("2. Login")
        print("3. Simulate Data Breach")

        choice = input("Choose an option: ")

        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            leak_data()
            break
        else:
            print("Invalid option.")

main()