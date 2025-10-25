from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import base64

# Shared AES key
key = b'Sixteen byte key'

def encrypt(msg: str) -> str:
    cipher = AES.new(key, AES.MODE_EAX)
    ciphertext, tag = cipher.encrypt_and_digest(msg.encode())
    return base64.b64encode(cipher.nonce + tag + ciphertext).decode()

def decrypt(enc_msg: str) -> str:
    raw = base64.b64decode(enc_msg)
    nonce, tag, ciphertext = raw[:16], raw[16:32], raw[32:]
    cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)
    return cipher.decrypt_and_verify(ciphertext, tag).decode()
