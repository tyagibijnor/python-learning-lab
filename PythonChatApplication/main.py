import tkinter as tk

from layout import ChatWindow
from client import ChatClient
from server import ChatServer

root = tk.Tk()
server_root = tk.Toplevel(root)
server_window = ChatWindow(server_root, "Server")


client_window = ChatWindow(root, "Client")
server = ChatServer()
client = ChatClient()
def server_message_received(message):
    server_root.after(0, server_window.display_message, "Client", message)
def client_message_received(message):
    root.after(0, client_window.display_message, "Server", message)
def send_from_client(message):
    client_window.display_message("You", message)
    client.send_message(message)
def send_from_server(message):
    server_window.display_message("You", message)
    server.send_message(message)

client_window.on_send = send_from_client
server_window.on_send = send_from_server

server.start(server_message_received)
client.connect(client_message_received)

def close_application():
    client.disconnect()
    server.stop()
    root.destroy()


root.protocol("WM_DELETE_WINDOW", close_application)
server_root.protocol("WM_DELETE_WINDOW", close_application)


# Start my caht application
root.mainloop()





