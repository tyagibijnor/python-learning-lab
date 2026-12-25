import tkinter as tk


class ChatWindow:

    def __init__(self, root, title, on_send=None):
        self.root = root
        self.root.title(title)
        self.on_send = on_send
        self.root.geometry("450x400")
        self.chat_area = tk.Text(root, height=18, width=50, state="disabled")
        self.chat_area.pack(padx=10, pady=10)
        self.message_entry = tk.Entry(root, width=40)
        self.message_entry.pack(padx=10, pady=5)
        self.send_button = tk.Button(root, text="Send", command=self.send_message)
        self.send_button.pack(pady=5)
        self.message_entry.bind("<Return>", self.send_message)

    def display_message(self, sender, message):
        self.chat_area.config(state="normal")
        self.chat_area.insert(tk.END, f"{sender}: {message}\n")
        self.chat_area.config(state="disabled")
        self.chat_area.see(tk.END)

    def send_message(self, event=None):
        message = self.message_entry.get().strip()
        if message:
            if self.on_send:
                self.on_send(message)

            self.message_entry.delete(0, tk.END)
            

