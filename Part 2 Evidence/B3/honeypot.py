import socket
import datetime

HOST = "0.0.0.0"
PORT = 2222

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(5)

print(f"[+] Fake SSH Honeypot Listening on Port {PORT}")

while True:
    client, addr = server.accept()

    print(f"\n[!] Connection from {addr[0]}")

    try:
        client.send(b"SSH-2.0-OpenSSH_8.2p1 Ubuntu-4ubuntu0.5\n")
        client.send(b"\nlogin: ")

        username = client.recv(1024).decode(errors="ignore").strip()

        client.send(b"\npassword: ")

        password = client.recv(1024).decode(errors="ignore").strip()

        timestamp = datetime.datetime.now()

        log_entry = (
            f"{timestamp} | IP: {addr[0]} | "
            f"Username: {username} | Password: {password}\n"
        )

        print(log_entry)

        with open("honeypot_log.txt", "a") as logfile:
            logfile.write(log_entry)

        client.send(b"\nAccess denied.\n")

    except (ConnectionResetError, ConnectionAbortedError):
        timestamp = datetime.datetime.now()

        log_entry = (
            f"{timestamp} | IP: {addr[0]} | "
            f"Connection terminated during reconnaissance/probing\n"
        )

        print(log_entry)

        with open("honeypot_log.txt", "a") as logfile:
            logfile.write(log_entry)

    finally:
        client.close()