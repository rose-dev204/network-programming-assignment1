import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(("127.0.0.1", 6001))

print("UDP Server running...")

data, addr = s.recvfrom(1024)
print("Received:", data.decode())

s.sendto("UDP ACK: datagram received".encode(), addr)