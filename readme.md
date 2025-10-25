Group File Broadcast System
Project Overview

The Group File Broadcast System is a Python-based client-server application that allows secure, multi-client file and message broadcasting. The system supports:

Multiple clients per group (e.g., departments in a college network)

Strict group isolation to prevent unauthorized access between groups

Content-aware routing: messages/files are delivered only to relevant clients within a group

Interactive GUI for both server and clients

File transfer and messaging

Secure communication using encryption

This project is ideal for environments like educational institutions or organizations where group-based communication is required.

Features

Multi-Client Groups

Clients are grouped (e.g., CSE, ECE, ME, CE)

Broadcast messages or files to all clients in a specific group

Group Isolation

Clients cannot access messages/files from other groups

Changing groups automatically revokes access to previous group content

Content-Based Routing

Server analyzes message content and sends it only to relevant clients within the same group

File Transfer

Send files to individual clients, specific groups, or all clients

Files are automatically saved in a downloads/ folder on the client side

Interactive GUI

Server: monitor connected clients, select target groups, broadcast messages/files

Client: receive messages/files in real-time, change groups via GUI

Secure Communication

Messages and files are encrypted during transmission

Folder Structure
GroupFileBroadcastSystem/
│
├── server/
│   ├── server_ui.py          # Server GUI interface
│   ├── server_logic.py       # Client handling, routing, and broadcasting logic
│   ├── main_server.py        # Optional: server startup script
│   ├── config.py             # HOST, PORT, and other configurations
│   └── __init__.py
│
├── client/
│   ├── client_ui.py          # Client GUI interface
│   ├── client_logic.py       # Client-side communication logic
│   ├── config.py             # HOST, PORT, download folder
│   └── __init__.py
│
├── common/
│   ├── encryption.py         # Encryption/decryption utilities
│   └── utils.py              # Utility functions (e.g., group validation)
│
└── README.md                 # Project documentation

Installation & Setup

Clone the repository

git clone <repository_url>
cd GroupFileBroadcastSystem


Install required Python packages

pip install pycryptodome


Folder preparation

Ensure each client has a folder named downloads/ for saving received files.

Running the System
1. Start the Server
cd server
python server_ui.py


The Server GUI opens.

Shows connected clients and allows broadcasting messages/files.

2. Start Clients

Open multiple terminals and run for each client:

cd client
python client_ui.py


The Client GUI opens.

Clients can receive messages/files from the server.

Clients can change their group via GUI.

Using the Application

Broadcast a message/file

Server selects target group or all clients

Enter the message or select a file to send

Content-aware routing

Messages are delivered only to clients in the sender’s group

Optional: messages are filtered based on client keyword preferences

Group management

Clients can request a group change

Old group content is no longer accessible

Security

All messages and files are encrypted using AES encryption in common/encryption.py.

Group isolation prevents unauthorized access to messages/files.

Changing groups automatically updates client permissions.

Future Improvements

Implement keyword/topic subscription per client for advanced content routing.

Add file preview before sending in the GUI.

Integrate chat history storage for auditing purposes.

Extend encryption to file metadata for full security.

Author

Developed by: Sushmitha Lingala

