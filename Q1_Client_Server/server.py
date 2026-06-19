import socket

HOST = "127.0.0.1"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print("Server running... waiting for clients")

ticket_id = 1000

while True:
    conn, addr = server.accept()
    print(f"Connected to {addr}")

    data = conn.recv(1024).decode()
    print("Received:", data)

    ticket_id += 1
    response = f"TICKET-{ticket_id}: Your issue has been logged"

    conn.send(response.encode())
    conn.close()