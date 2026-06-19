from urllib.parse import urljoin

base = input("Enter base URL: ")
relative = input("Enter relative URL: ")

print("Absolute URL:", urljoin(base, relative))