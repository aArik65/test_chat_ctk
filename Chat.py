import base64
import io
import threading
from socket import socket, AF_INET, SOCK_STREAM

from customtkinter import *
from tkinter import filedialog
from PIL import Image
set_default_color_theme("theme.json")

class MainWindow(CTk):
    def __init__(self):
        super().__init__()
        self.geometry("400x300")
        self.title("Chat")
        
        self.username = "Arikss"
        self.label = None
        
        
        self.chat_field = CTkScrollableFrame(self, width=370,
                            height=260)
        self.chat_field.place(x=0, y=0)

        self.send_button = CTkButton(
            self,
            text=">",
            width=50,
            height=40,
            command=self.send_message
        )
        self.send_button.place(x=350, y=260)
        
        self.open_img_button = CTkButton(
            self,
            text="📂",
            width=50,
            height=40,
            command=self.open_image
        )
        self.open_img_button.place(x=300, y=260)
        
        self.message_entry = CTkEntry(
            self,
            placeholder_text="Введіть повідомлення",
            height=40,
            width=300
        )
        self.message_entry.place(x=0, y=260)
        
        self.add_message("test message")
        
        try:
            self.sock = socket(AF_INET, SOCK_STREAM)
            self.sock.connect(('7.tcp.eu.ngrok.io', 17558))
            hello = f"TEXT@{self.username}@приєднався до чату\n"
            self.sock.send(hello.encode('utf-8'))
            threading.Thread(target=self.recv_message, daemon=True).start()
        except Exception as e:
            self.add_message(f"Не вдалося підключитися до сервера: {e}")
    

    def save_name(self):
        new_name = self.entry.get().strip()
        if new_name:
            self.username = new_name
            
    
    def add_message(self, message, img=None):
        frame = CTkFrame(self.chat_field, fg_color="grey")
        frame.pack(pady=5, anchor="w")
        # wrap = self.winfo_width() - self.menu_frame.winfo_width() - 40
        wrap = self.winfo_width() - 40
        
        if not img:
            CTkLabel(frame, 
                     text=message,
                     wraplength=wrap,
                     text_color="white",
                     justify="left"
                     ).pack(padx=10, pady=5)
        else:
            CTkLabel(frame, 
                     text=message,
                     wraplength=wrap,
                     text_color="white",
                     justify="left",
                     image=img,
                     compound="top"
                     ).pack(padx=10, pady=5)
    
    def send_message(self):
        message = self.message_entry.get()
        if message:
            self.add_message(f"{self.username}: {message}")
            data = f"TEXT@{self.username}@{message}\n"
    
            try:
                self.sock.sendall(data.encode())
            except:
                pass
        self.message_entry.delete(0, END)
    
    
    def open_image(self):
        file_name = filedialog.askopenfilename()
        if not file_name:
            return
        
        try:
            with open(file_name, "rb") as f:
                raw = f.read()
                
            b64_data = base64.b64encode(raw).decode()
            short_name = os.path.basename(file_name)
            data = f"IMAGE@{self.username}@{short_name}@{b64_data}\n"
            self.sock.sendall(data.encode())
            
            self.add_message("", CTkImage(light_image=Image.open(file_name), size=(300, 300)))
                
        except:
            self.add_message("Не вдалося надіслати зображення")
        
        
    def recv_message(self):
        buffer = ""
        while True:
            try:
                chunk = self.sock.recv(4096)
                if not chunk:
                    break
                buffer += chunk.decode('utf-8', errors='ignore')

                while "\n" in buffer:
                    line, buffer = buffer.split("\n", 1)
                    self.handle_line(line.strip())

            except:
                break
        self.sock.close()
    
    
    def handle_line(self, line):
        if not line:
            return
        
        parts = line.split("@", 3)
        msg_type = parts[0]
        
        if msg_type == "TEXT":
            if len(parts) >= 3:
                author = parts[1]
                message = parts[2]
                self.add_message(f"{author}: {message}")
        elif msg_type == "IMAGE":
            if len(parts) >= 4:
                author = parts[1]
                filename = parts[2]
                b64_img = parts[3]
                try:
                    img_data = base64.b64decode(b64_img)
                    pil_img = Image.open(io.BytesIO(img_data))
                    ctk_img = CTkImage(pil_img, size=(300, 300))
                    self.add_message(f"{author} надіслав(ла) зображення: {filename}", img=ctk_img)
                except Exception as e:
                    self.add_message(f"Помилка відображення зображення: {e}")
        else:
            self.add_message(line)
    
        
win = MainWindow()
win.mainloop()




