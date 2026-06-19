import socket
import uuid

hostname = socket.gethostname()
ip_address = socket.gethostbyname(hostname)

print("Local Host Name:", hostname)
print("IPv4 Address:", ip_address)

mac = ':'.join(f'{(uuid.getnode() >> ele) & 0xff:02x}'
               for ele in range(40, -1, -8))

print("MAC Address:", mac)

try:
    addresses = socket.getaddrinfo(hostname, None)

    print("\nAll Addresses:")
    seen = set()

    for addr in addresses:
        ip = addr[4][0]

        if ip not in seen:
            seen.add(ip)

            if ":" in ip:
                print(ip, "(IPv6)")
            else:
                print(ip, "(IPv4)")

except Exception as e:
    print("Error:", e)