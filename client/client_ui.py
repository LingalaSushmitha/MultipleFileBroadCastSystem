import tkinter as tk
from tkinter import filedialog
from threading import Thread
from client.client_logic import send_message, send_file, receive_messages, change_group

root = tk.Tk()
root.title("Client UI")
root.geometry("700x500")

# --- Chat Log ---
log_frame = tk.Frame(root)
scrollbar = tk.Scrollbar(log_frame)
log_list = tk.Listbox(log_frame, height=20, width=80, yscrollcommand=scrollbar.set)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
log_list.pack(side=tk.LEFT, fill=tk.BOTH)
log_frame.pack(pady=10)

def log_message(msg):
    log_list.insert(tk.END, msg)
    log_list.yview(tk.END)

# --- Message Frame ---
msg_frame = tk.Frame(root)
msg_entry = tk.Entry(msg_frame, width=50)
msg_entry.pack(side=tk.LEFT, padx=5)

def send_msg():
    msg = msg_entry.get()
    if msg:
        send_message(msg)
        log_message(f"You: {msg}")
        msg_entry.delete(0, tk.END)

send_button = tk.Button(msg_frame, text="Send", command=send_msg)
send_button.pack(side=tk.LEFT, padx=5)

def send_file_gui():
    file_path = filedialog.askopenfilename()
    if file_path:
        send_file(file_path)
        log_message(f"File sent: {file_path}")

file_button = tk.Button(msg_frame, text="Send File", command=send_file_gui)
file_button.pack(side=tk.LEFT, padx=5)

# --- Group Change ---
group_frame = tk.Frame(root)
tk.Label(group_frame, text="Change Group:").pack(side=tk.LEFT, padx=5)
group_var = tk.StringVar(value="CSE")
group_menu = tk.OptionMenu(group_frame, group_var, "CSE", "ECE", "ME", "CE")
group_menu.pack(side=tk.LEFT, padx=5)

def change_group_gui():
    new_group = group_var.get()
    change_group(new_group)
    log_message(f"Requested group change to {new_group}")

change_group_button = tk.Button(group_frame, text="Change Group", command=change_group_gui)
change_group_button.pack(side=tk.LEFT, padx=5)

group_frame.pack(pady=5)
msg_frame.pack(pady=10)

# --- Start receive thread ---
Thread(target=receive_messages, args=(log_message,), daemon=True).start()
root.mainloop()
