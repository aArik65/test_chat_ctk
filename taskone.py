import customtkinter as ctk

window = ctk.CTk()
window.title("Task2")
window.geometry("400x400")

text_field = ctk.CTkTextbox(window, height=280, width=380)
text_field = ctk.CTkTextbox(window, height=280, width=380)
text_field.pack(pady=10)

text_entry = ctk.CTkEntry(window, width=280)
text_entry.pack(pady=10)

btn = ctk.CTkButton(window, width=280, text="Клік")
btn.pack()

window.mainloop()