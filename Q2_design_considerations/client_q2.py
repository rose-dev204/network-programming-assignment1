import socket

HOST = "127.0.0.1"
PORT = 5001
TOKEN = "NET123"

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

reg = input("Enter registration number: ")
issue = input("Enter issue: ")

message = f"{TOKEN}|{reg} - {issue}"

client.sendall(message.encode())
response = client.recv(1024).decode()

print("Server:", response)

client.close()