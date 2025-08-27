import os
from crypto import encrypt, decrypt
from config import STORAGE_FILE

def save_storage(data: dict, key: bytes):
    encrypted_data = encrypt(data, key)
    with open(STORAGE_FILE, 'wb') as f:
        f.write(encrypted_data)

def load_storage(key: bytes) -> dict:
    if not os.path.exists(STORAGE_FILE):
        return {"entries": []}
    with open(STORAGE_FILE, 'rb') as f:
        encrypted_data = f.read()
    return decrypt(encrypted_data, key)
