users = {"admin": "1234"}

u = input("Username: ")
p = input("Password: ")

if users.get(u) == p:
    print("Access granted")
    print("=== PROTECTED CONTENT ===")
    print("Welcome to secure system")
else:
    print("Access denied")