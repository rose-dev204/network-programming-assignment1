url = input("Enter URL: ")

if "local" in url:
    print("Direct connection")
elif "blocked" in url:
    print("Access denied")
else:
    print("Use proxy server")