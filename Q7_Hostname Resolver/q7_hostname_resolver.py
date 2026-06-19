import socket

domain = input("Enter domain name: ")

print("Hostname:", domain)

try:
    addresses = socket.getaddrinfo(domain, None)

    for addr in addresses:
        ip = addr[4][0]
        family = addr[0]

        if family == socket.AF_INET:
            print(ip, "- IPv4")
        elif family == socket.AF_INET6:
            print(ip, "- IPv6")

except socket.gaierror:
    print("Unknown host")