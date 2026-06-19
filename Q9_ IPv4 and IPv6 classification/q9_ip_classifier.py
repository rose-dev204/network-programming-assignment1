import ipaddress

while True:
    ip = input("Enter IP address (or q to quit): ")

    if ip.lower() == "q":
        break

    try:
        address = ipaddress.ip_address(ip)

        if isinstance(address, ipaddress.IPv4Address):
            print(ip, "-> Valid IPv4")

        elif isinstance(address, ipaddress.IPv6Address):
            print(ip, "-> Valid IPv6")

    except ValueError:
        print(ip, "-> Invalid IP Address")