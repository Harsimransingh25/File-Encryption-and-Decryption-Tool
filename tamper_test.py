
with open("sample.enc", "rb") as file:
    data = bytearray(file.read())

# Change one byte in the encrypted data
data[-1] ^= 1

with open("damaged.enc", "wb") as file:
    file.write(data)

print("Damaged test file created successfully!")
