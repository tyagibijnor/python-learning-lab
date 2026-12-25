import socket
import threading

class ChatServer:

    def __init__(self, host="127.0.0.1", port=5000):
        self.host = host
        self.port = port
        self.server_socket = None
        self.client_socket = None
        self.running = False
        self.on_message = None

    def start(self, on_message):
        self.on_message = on_message
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server_socket.bind((self.host, self.port))
        self.server_socket.listen(1)
        self.running = True

        threading.Thread(target=self.accept_client, daemon=True).start()
        print("Server started. Waiting for client...")

    def accept_client(self):
        try:
            self.client_socket, address = self.server_socket.accept()
            print(f"Client is connected: {address}")
            self.receive_messages()

        except OSError:
            pass

    def receive_messages(self):
        buffer = b""

        while self.running:
            try:
                data = self.client_socket.recv(1024)
                if not data:
                    break

                buffer += data

                while b"\n" in buffer:
                    raw_message, buffer = buffer.split(b"\n", 1)
                    message = raw_message.decode("utf-8")

                    if self.on_message:
                        self.on_message(message)

            except OSError:
                break

        self.running = False
        print("Client is disconnected.")

    def send_message(self, message):
        if self.client_socket and self.running:
            self.client_socket.sendall(f"{message}\n".encode("utf-8"))

    def stop(self):
        self.running = False
        if self.client_socket:
            self.client_socket.close()
        if self.server_socket:
            self.server_socket.close()
            
            
 
