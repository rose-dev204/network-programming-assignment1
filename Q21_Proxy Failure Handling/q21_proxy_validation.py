host = input("Proxy host: ")
port = input("Proxy port: ")
url = input("URL: ")

blocked = ["facebook.com", "tiktok.com"]

if not host:
    print("Rejected: empty proxy host")

elif not port.isdigit() or not (0 < int(port) < 65536):
    print("Rejected: invalid port")

elif "http" not in url:
    print("Rejected: invalid URL")

elif any(site in url for site in blocked):
    print("Rejected: blocked website")

else:
    print("Proxy connection successful")
