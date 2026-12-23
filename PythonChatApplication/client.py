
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
client_socket.sendall(message.encode())

print("Message sent successfully!")

# Receive response from server
response = client_socket.recv(1024).decode()

print(f"Server: {response}")

# Close connection
client_socket.close()
