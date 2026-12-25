import socket
import threading


class ChatClient:

    def __init__(self, host="127.0.0.1", port=5000):
        self.host = host
        self.port = port
        self.client_socket = None
        self.running = False
        self.on_message = None

    def connect(self, on_message):
        self.on_message = on_message
        self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.client_socket.connect((self.host, self.port))
        self.running = True
        threading.Thread(target=self.receive_messages, daemon=True).start()
        print("Connected to server ok")

    def send_message(self, message):
        if self.client_socket and self.running:
            self.client_socket.sendall(f"{message}\n".encode("utf-8"))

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
        print("Server has disconnected.")

    def disconnect(self):
        self.running = False
        if self.client_socket:
            try:
                self.client_socket.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass

            self.client_socket.close()
            
            
 
