from urllib.parse import urlparse

url = input("Enter URL: ")

parsed = urlparse(url)

print("Scheme:", parsed.scheme)
print("Host:", parsed.hostname)
print("Port:", parsed.port)
print("Path:", parsed.path)
print("Query:", parsed.query)
print("Fragment:", parsed.fragment)