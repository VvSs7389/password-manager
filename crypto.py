import json
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from config import AES_NONCE_SIZE, TAG_SIZE

def encrypt(data: dict, key: bytes) -> bytes:
    json_data = json.dumps(data).encode('utf-8')
    nonce = get_random_bytes(AES_NONCE_SIZE)
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    ciphertext, tag = cipher.encrypt_and_digest(json_data)
    return nonce + tag + ciphertext

def decrypt(blob: bytes, key: bytes) -> dict:
    nonce = blob[:AES_NONCE_SIZE]
    tag = blob[AES_NONCE_SIZE:AES_NONCE_SIZE + TAG_SIZE]
    ciphertext = blob[AES_NONCE_SIZE + TAG_SIZE:]
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    json_data = cipher.decrypt_and_verify(ciphertext, tag)
    return json.loads(json_data.decode('utf-8'))
