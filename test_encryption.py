
from encryption import encrypt_file, decrypt_file

# Create a sample file
with open("sample.txt", "w", encoding="utf-8") as file:
    file.write("This is my secret file for encryption testing.")

# Set a test password
password = "MySecurePassword123"

# Encrypt the sample file
encrypt_file("sample.txt", "sample.enc", password)
print("Encryption successful!")

# Decrypt the encrypted file
decrypt_file("sample.enc", "recovered.txt", password)
print("Decryption successful!")

# Check whether original and recovered files match
with open("sample.txt", "rb") as original:
    original_data = original.read()

with open("recovered.txt", "rb") as recovered:
    recovered_data = recovered.read()

if original_data == recovered_data:
    print("TEST PASSED: Original and recovered files match!")
else:
    print("TEST FAILED!")
