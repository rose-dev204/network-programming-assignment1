import socket
import threading
import datetime

HOST = "127.0.0.1"
PORT = 5001
TOKEN = "NET123"

ticket = 1
lock = threading.Lock()

def handle_client(conn, addr):
    global ticket
    print(f"Connected: {addr}")

    try:
        data = conn.recv(1024).decode().strip()
        print("RAW DATA:", data)

        # TOKEN validation
        if not data.startswith(TOKEN + "|"):
            conn.sendall("Rejected: invalid token".encode())
            return

        parts = data.split("|", 1)
        request = parts[1].split("-", 1)[1].strip()

        print("REQUEST:", request)
        print("LENGTH:", len(request))

        # length validation
        if len(request.strip()) < 5:
            conn.sendall("Rejected: message too short".encode())
            return

        # ticket generation (thread-safe)
        with lock:
            t = f"HD{ticket:03d}"
            ticket += 1

        # logging
        with open("helpdesk_log.txt", "a") as log:
            log.write(f"{datetime.datetime.now()} {t} {request}\n")

        conn.sendall(f"Accepted. Ticket: {t}".encode())

    finally:
        conn.close()


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print("Secure helpdesk server running...")

while True:
    conn, addr = server.accept()
    threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()