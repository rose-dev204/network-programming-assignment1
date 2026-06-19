import socket
import time

host = input("Enter hostname or IP: ")

print("Host:", host)

start = time.time()

try:
    socket.gethostbyname(host)
    end = time.time()

    print("Status: Reachable")
    print("Time taken:", round(end - start, 4), "seconds")

except socket.gaierror:
    print("Status: Host not found / unreachable")