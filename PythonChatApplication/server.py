
import socket

HOST = "127.0.0.1"
PORT = 5000

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)

print("Server is waiting for a client...")

client_socket, client_address = server_socket.accept()
print(f"Connected to client: {client_address}")

# Receive message from client
message = client_socket.recv(1024).decode()
print(f"Client: {message}")

# Send response to client
response = "Hello Client, message received!"
client_socket.sendall(response.encode())

print("Response sent successfully!")

client_socket.close()
server_socket.close()
