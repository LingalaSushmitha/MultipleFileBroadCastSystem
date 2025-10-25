import threading
from common.encryption import encrypt, decrypt
from common.utils import validate_group

# Dictionary of clients: client_socket -> {group, addr}
clients = {}  
# Dictionary of client preferences: client_socket -> list of keywords/topics
client_preferences = {}
lock = threading.Lock()


def update_client_group(client_socket, new_group):
    """Change client's group and enforce isolation"""
    with lock:
        if validate_group(new_group):
            clients[client_socket]["group"] = new_group
            # Reset preferences to only include the new group keyword
            client_preferences[client_socket] = [new_group]


def broadcast_to_clients(data, target_clients):
    """Send data to multiple clients at once"""
    with lock:
        for client in target_clients:
            try:
                client.send(data)
            except:
                client.close()
                clients.pop(client, None)
                client_preferences.pop(client, None)


def route_message_by_content(message, sender_socket):
    """
    Return clients to send the message to, enforcing strict group isolation
    """
    sender_group = clients[sender_socket]["group"]
    target_clients = []

    with lock:
        for client, info in clients.items():
            # Only include clients in the same group as sender
            if info["group"] != sender_group:
                continue
            # Optional: filter by keywords (currently using group keyword only)
            if sender_group in client_preferences[client]:
                target_clients.append(client)

    return target_clients


def handle_client(client_socket, addr):
    """Handle a single client connection"""
    default_group = "CSE"
    with lock:
        clients[client_socket] = {"group": default_group, "addr": addr}
        client_preferences[client_socket] = [default_group]  # default keyword = group name

    # Send welcome message
    client_socket.send(encrypt(f"Welcome! You are in group {default_group}").encode())

    while True:
        try:
            data = client_socket.recv(4096)
            if not data:
                break

            try:
                # Attempt to decrypt as text
                message = decrypt(data.decode())

                # Handle group change
                if message.startswith("/change_group"):
                    _, new_group = message.split()
                    update_client_group(client_socket, new_group)
                    client_socket.send(encrypt(f"Group changed to {new_group}").encode())
                    continue

                # --- Strict group-isolated routing ---
                target_clients = route_message_by_content(message, client_socket)
                if target_clients:
                    broadcast_to_clients(encrypt(message).encode(), target_clients)

            except:
                # Not a text message → treat as file
                # Strict group broadcast for files
                sender_group = clients[client_socket]["group"]
                target_clients = [
                    c for c, info in clients.items()
                    if info["group"] == sender_group
                ]
                broadcast_to_clients(data, target_clients)

        except:
            with lock:
                client_socket.close()
                clients.pop(client_socket, None)
                client_preferences.pop(client_socket, None)
            break
