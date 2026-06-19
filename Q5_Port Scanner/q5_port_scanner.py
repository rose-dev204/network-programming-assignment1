import socket

host = input("Enter host: ")

ports = [21, 22, 25, 53, 80, 443]

print("Scanning:", host)

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    result = s.connect_ex((host, port))

    if result == 0:
        print(port, "OPEN")
    else:
        print(port, "CLOSED")

    s.close()