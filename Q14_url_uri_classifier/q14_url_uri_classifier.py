from urllib.parse import urlparse

item = input("Enter URL/URI: ")

if item.startswith("urn:"):
    print("URI only")
else:
    parsed = urlparse(item)

    if parsed.scheme and parsed.netloc:
        print("Valid URL")
    else:
        print("Invalid or unknown format")