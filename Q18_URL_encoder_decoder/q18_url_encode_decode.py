from urllib.parse import quote, unquote

text = input("Enter text: ")

encoded = quote(text)
decoded = unquote(encoded)

print("Encoded:", encoded)
print("Decoded:", decoded)