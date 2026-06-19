users = {
    "admin": "1234",
    "alice": "pass1",
    "bob": "pass2"
}

username = input("Username: ")
password = input("Password: ")

if username in users and users[username] == password:
    print("Login successful")
else:
    print("Login failed")