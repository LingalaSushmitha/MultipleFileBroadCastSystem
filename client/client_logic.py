import socket
import os
from threading import Thread
from common.encryption import encrypt, decrypt
from client.config import HOST, PORT

SAVE_DIR = "downloads"
os.makedirs(SAVE_DIR, exist_ok=True)

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

def receive_messages(callback=None):
    file_count = 1
    while True:
        try:
            data = client_socket.recv(4096)
            try:
                message = decrypt(data.decode())
                if callback:
                    callback(message)
            except:
                # Treat as file
                filename = os.path.join(SAVE_DIR, f"received_file_{file_count}")
                with open(filename, "wb") as f:
                    f.write(data)
                if callback:
                    callback(f"[File received: {filename}]")
                file_count += 1
        except:
            client_socket.close()
            break

def send_message(msg):
    client_socket.send(encrypt(msg).encode())

def send_file(file_path):
    with open(file_path, 'rb') as f:
        client_socket.send(f.read())

def change_group(new_group):
    send_message(f"/change_group {new_group}")
