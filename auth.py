import os
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Hash import SHA256
from config import SALT_SIZE, ITERATIONS, HASH_FILE, SALT_FILE

def generate_salt():
    return os.urandom(SALT_SIZE)

def hash_password(password: str, salt: bytes) -> bytes:
    return PBKDF2(password, salt, dkLen=32, count=ITERATIONS, hmac_hash_module=SHA256)

def save_auth_data(hash_bytes: bytes, salt: bytes):
    with open(HASH_FILE, 'wb') as f:
        f.write(hash_bytes)
    with open(SALT_FILE, 'wb') as f:
        f.write(salt)

def load_auth_data():
    try:
        with open(HASH_FILE, 'rb') as f:
            stored_hash = f.read()
        with open(SALT_FILE, 'rb') as f:
            salt = f.read()
        return stored_hash, salt
    except FileNotFoundError:
        return None, None

def initialize_master_password(password: str):
    salt = generate_salt()
    hash_bytes = hash_password(password, salt)
    save_auth_data(hash_bytes, salt)

def verify_master_password(password: str) -> bool:
    stored_hash, salt = load_auth_data()
    if not stored_hash or not salt:
        return False
    input_hash = hash_password(password, salt)
    return input_hash == stored_hash
