import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

s.sendto("Hello through UDP".encode(), ("127.0.0.1", 6001))

data, _ = s.recvfrom(1024)
print("Server:", data.decode())