
import psutil
import socket

interfaces = psutil.net_if_addrs()
stats = psutil.net_if_stats()

for name, addresses in interfaces.items():
    print("\n" + "=" * 50)
    print("Interface Name:", name)

    # Active status and multicast support
    if name in stats:
        print("Active:", stats[name].isup)

        # Windows doesn't always expose multicast support directly,
        # so we'll display it when available.
        if hasattr(stats[name], "flags"):
            flags = stats[name].flags
            print("Multicast Support:", "multicast" in str(flags).lower())

    mac_found = False

    for addr in addresses:
        # MAC Address
        if hasattr(psutil, "AF_LINK") and addr.family == psutil.AF_LINK:
            print("MAC Address:", addr.address)
            mac_found = True

        # IPv4 Address
        elif addr.family == socket.AF_INET:
            print("IPv4 Address:", addr.address)

        # IPv6 Address
        elif addr.family == socket.AF_INET6:
            print("IPv6 Address:", addr.address)

    if not mac_found:
        print("MAC Address: Not Available")