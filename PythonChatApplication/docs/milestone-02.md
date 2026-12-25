# Milestone 02 – Bidirectional Client-Server Communication

**Project:** Python Chat Application  
**Author:** Navneet Tyagi  
**Status:** Completed  
**Git Commit:** fb4feee

---

## 1. Objective

Implement two-way communication between a Python TCP client and server.

The client sends a message to the server. The server receives the message and sends a response back to the client.

## 2. Communication Flow

1. Server creates a TCP socket.
2. Server binds to HOST and PORT.
3. Server starts listening.
4. Client connects to the server.
5. Client sends a message.
6. Server receives the message.
7. Server sends a response.
8. Client receives and displays the response.
9. Both connections close.

---

## 3. Code Before Implementation

### Original client.py

```python
import socket

HOST = "127.0.0.1"
PORT = 5000

# Create client socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client_socket.connect((HOST, PORT))

print("Connected to server successfully!")

# Send message to server
message = "Hello Server, I am Client!"
client_socket.send(message.encode())

print("Message sent successfully!")

# Close connection
client_socket.close()