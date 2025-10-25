import tkinter as tk
from tkinter import filedialog, messagebox
from threading import Thread
from server.main_server import start_server
from server.server_logic import broadcast_to_clients, clients

# --- Main Window ---
root = tk.Tk()
root.title("Server UI")
root.geometry("950x600")

# --- Logs ---
log_frame = tk.Frame(root)
scrollbar = tk.Scrollbar(log_frame)
log_list = tk.Listbox(log_frame, height=20, width=120, yscrollcommand=scrollbar.set)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
log_list.pack(side=tk.LEFT, fill=tk.BOTH)
log_frame.pack(pady=10)

def log_message(msg):
    log_list.insert(tk.END, msg)
    log_list.yview(tk.END)

# --- Client List ---
client_frame = tk.Frame(root)
tk.Label(client_frame, text="Connected Clients (select to send message/file):").pack()
client_listbox = tk.Listbox(client_frame, selectmode=tk.MULTIPLE, width=120)
client_listbox.pack()
client_frame.pack(pady=5)

def refresh_client_list():
    client_listbox.delete(0, tk.END)
    for c, info in clients.items():
        client_listbox.insert(tk.END, f"{info['addr']} ({info['group']})")
    root.after(1000, refresh_client_list)

# --- Message Frame ---
msg_frame = tk.Frame(root)
msg_entry = tk.Entry(msg_frame, width=60)
msg_entry.pack(side=tk.LEFT, padx=5)

group_var = tk.StringVar(value="All")
group_menu = tk.OptionMenu(msg_frame, group_var, "All", "CSE", "ECE", "ME", "CE")
group_menu.pack(side=tk.LEFT, padx=5)

def send_message():
    msg = msg_entry.get()
    if not msg:
        return

    selected_indices = client_listbox.curselection()
    selected_group = group_var.get()

    if selected_group == "All":
        target_clients = list(clients.keys())
    elif selected_indices:
        target_clients = [list(clients.keys())[i] for i in selected_indices]
    else:
        target_clients = [c for c, info in clients.items() if info["group"] == selected_group]

    if target_clients:
        broadcast_to_clients(msg.encode(), target_clients)
        log_message(f"Server to {len(target_clients)} client(s): {msg}")
        msg_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("No target", "No clients or group selected!")

send_button = tk.Button(msg_frame, text="Send Message", command=send_message)
send_button.pack(side=tk.LEFT, padx=5)

def send_file():
    file_path = filedialog.askopenfilename()
    if not file_path:
        return

    with open(file_path, 'rb') as f:
        data = f.read()

    selected_indices = client_listbox.curselection()
    selected_group = group_var.get()

    if selected_group == "All":
        target_clients = list(clients.keys())
    elif selected_indices:
        target_clients = [list(clients.keys())[i] for i in selected_indices]
    else:
        target_clients = [c for c, info in clients.items() if info["group"] == selected_group]

    if not target_clients:
        messagebox.showwarning("No target", "No clients or group selected!")
        return

    broadcast_to_clients(data, target_clients)
    log_message(f"Server sent file '{file_path}' to {len(target_clients)} client(s)")

file_button = tk.Button(msg_frame, text="Send File", command=send_file)
file_button.pack(side=tk.LEFT, padx=5)

msg_frame.pack(pady=10)

# --- Start Server ---
def run_server():
    start_server(log_callback=log_message)

Thread(target=run_server, daemon=True).start()
refresh_client_list()
root.mainloop()
