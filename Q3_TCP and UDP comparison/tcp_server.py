import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(("127.0.0.1", 6000))
s.listen(1)

print("TCP Server running...")

conn, addr = s.accept()
print("Connected:", addr)

data = conn.recv(1024).decode()
print("Received:", data)

conn.sendall("TCP ACK: reliable connection".encode())
conn.close()