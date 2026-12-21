
import os
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# Encryption settings
SALT_SIZE = 16
NONCE_SIZE = 12
KEY_SIZE = 32
ITERATIONS = 600_000

# Identifies files encrypted by this application
FILE_HEADER = b"FET001"


def derive_key(password, salt):
    """Convert the user's password into a secure 256-bit key."""
    if not password:
        raise ValueError("Password cannot be empty.")

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=KEY_SIZE,
        salt=salt,
        iterations=ITERATIONS,
    )

    return kdf.derive(password.encode("utf-8"))


def encrypt_file(input_path, output_path, password):
    """Encrypt a file using AES-256-GCM."""

    with open(input_path, "rb") as file:
        file_data = file.read()

    salt = os.urandom(SALT_SIZE)
    nonce = os.urandom(NONCE_SIZE)

    key = derive_key(password, salt)
    aesgcm = AESGCM(key)

    encrypted_data = aesgcm.encrypt(nonce, file_data, None)

    with open(output_path, "wb") as file:
        file.write(FILE_HEADER + salt + nonce + encrypted_data)


def decrypt_file(input_path, output_path, password):
    """Decrypt a file using AES-256-GCM."""

    with open(input_path, "rb") as file:
        encrypted_data = file.read()

    header_size = len(FILE_HEADER)

    if not encrypted_data.startswith(FILE_HEADER):
        raise ValueError("This is not a valid encrypted file.")

    salt_start = header_size
    salt_end = salt_start + SALT_SIZE
    nonce_end = salt_end + NONCE_SIZE

    salt = encrypted_data[salt_start:salt_end]
    nonce = encrypted_data[salt_end:nonce_end]
    ciphertext = encrypted_data[nonce_end:]

    if len(salt) != SALT_SIZE or len(nonce) != NONCE_SIZE:
        raise ValueError("Encrypted file is incomplete or damaged.")

    key = derive_key(password, salt)
    aesgcm = AESGCM(key)

    decrypted_data = aesgcm.decrypt(nonce, ciphertext, None)

    with open(output_path, "wb") as file:
        file.write(decrypted_data)
