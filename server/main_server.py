import socket
import threading
from server.config import HOST, PORT
from server.server_logic import handle_client

def start_server(log_callback=None):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(10)

    if log_callback:
        log_callback(f"Server running on {HOST}:{PORT}")
    else:
        print(f"Server running on {HOST}:{PORT}")

    while True:
        client_socket, addr = server.accept()
        if log_callback:
            log_callback(f"New connection: {addr}")
        else:
            print(f"New connection: {addr}")
        threading.Thread(target=handle_client, args=(client_socket, addr), daemon=True).start()
