import customtkinter as ctk

window = ctk.CTk()
window.title("Clicker")
window.geometry("300x300")

count = 0

title = ctk.CTkLabel(window, text="Мій клікер", font=("Arial", 20))
title.pack()

Label = ctk.CTkLabel(window, text="0", font=("Arial", 40))
Label.pack()

def click():
    global count
    count += 1
    Label.configure(text=str(count))

button = ctk.CTkButton(window, text ="Клік", command=click)
button.pack()

window.mainloop()
