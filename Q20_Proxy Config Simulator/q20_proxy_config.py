host = input("Proxy host: ")
port = input("Proxy port: ")
url = input("Target URL: ")

if not host:
    print("Invalid proxy host")
elif not port.isdigit():
    print("Invalid port")
else:
    print("Proxy:", host, port)
    print("Connecting to:", url)