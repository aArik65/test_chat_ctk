from customtkinter import *
from PIL import Image

class AuthWindow(CTk):
    def __init__(self):
        super().__init__()
        self.geometry("700x400")
        self.title("Auth")
        self.resizable(True, False)

        self.left_frame = CTkFrame(self)
        self.left_frame.pack(side="left", fill="both")

        img_ctk = CTkImage(light_image=Image.open("bg.png"), size=(450, 400))
        self.img_label = CTkLabel(self.left_frame,
                                  text="Welcome",
                                  image=img_ctk,
                                  font=('Helvetica', 60, 'bold')
                                  )
        self.img_label.pack()


        self.right_frame = CTkFrame(self, fg_color="white")
        self.right_frame.pack_propagate(False)
        self.right_frame.pack(side="right", fill="both", expand="True")
        
        main_font = ('Helvetica', 20, 'bold')
        CTkLabel(self.right_frame,
                        text="LogTalk",
                        text_color='#6753cc',
                        font=main_font
                    ).pack(pady=60)
        self.name_entry = CTkEntry(self.right_frame,
                                placeholder_text="☻ ім`я",
                                height=45,
                                font=main_font,
                                corner_radius=25,
                                fg_color="#eae6ff",
                                border_color="#eae6ff",
                                text_color="#6753cc",
                                placeholder_text_color="#6753cc",
                                )
        self.name_entry.pack(fill="x", padx=10)

        img_ctk = CTkImage(light_image=Image.open("setting.png"), size=(20, 20))
        self.settings_button = CTkButton(self.right_frame,
                                text="Налаштування",
                                height=45,
                                font=main_font,
                                corner_radius=25,
                                fg_color="#eae6ff",
                                border_color="#eae6ff",
                                text_color="#6753cc",
                                
                                image = img_ctk,
                                compound="left"
                                        )
        self.settings_button.pack(fill="x", padx=10, pady=5)

        



window = AuthWindow()
window.mainloop()
