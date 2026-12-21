# File Encryption and Decryption Tool

## Project Description
This project is a Python Flask web application that allows users to securely encrypt and decrypt files using password protection.

## Technologies Used
- Python
- Flask
- AES-256-GCM Encryption
- PBKDF2-HMAC-SHA256
- SQLite
- HTML and CSS

## Main Features
- Encrypt files using a password.
- Decrypt files using the correct password.
- Protect files from unauthorized access.
- Detect modified or damaged encrypted files.
- Maintain a history of successful operations.
- Simple and user-friendly web interface.

## Project Structure
```text
File-Encryption-and-Decryption-Tool/
├── app.py
├── encryption.py
├── database.py
├── test_encryption.py
├── tamper_test.py
├── requirements.txt
└── templates/
    ├── index.html
    └── history.html
```

## Installation and Setup

1. Install Python 3.
2. Clone or download this repository.
3. Open the project folder in the terminal.
4. Install the required packages:

```bash
py -m pip install -r requirements.txt
```

5. Run the application:

```bash
py app.py
```

6. Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Security
The application uses AES-256-GCM for encryption and PBKDF2-HMAC-SHA256 for password-based key derivation.

## Testing
The project was tested for:
- Successful file encryption.
- Successful file decryption.
- Incorrect password.
- Tampered encrypted file.
- Activity history.

## Developed By
Student Project – File Encryption and Decryption Tool
