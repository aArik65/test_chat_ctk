from customtkinter import *
from PIL import Image, ImageFilter, ImageEnhance 

win = CTk()
win.geometry("600x500")
set_default_color_theme("green")

image = Image.open("Barcelona.png")
image_ctk = CTkImage(light_image=image, size=(350, 200))

label_img = CTkLabel(win, text="", image=image_ctk)
label_img.pack(pady=100)


set_frame = CTkFrame(win)
set_frame.pack(side="bottom", pady=20)

angle = 0
def rotate_image():
   global angle, image
   if angle <= 360:
      angle += 90
      image_ctk.configure(light_image=image.rotate(angle))
   else:
      angle = 0
      image_ctk.configure(light_image=image)


btn_rotate = CTkButton(set_frame, text="Повернути на 90", command=rotate_image)
btn_rotate.grid(row=0, column=0, padx=10)

def black_white():
   global image
   image = image.convert("L")
   image_ctk.configure(light_image=image)
   label_img.configure(image=image_ctk)
   
btn_black = CTkButton(set_frame, text="ЧБ", command=black_white)
btn_black.grid(row=0, column=1, padx=10)

def contrast(value):
   global image
   en = ImageEnhance.Contrast(image)
   
   image = en.enhance(value/50)
   image_ctk.configure(light_image=image)
   label_img.configure(image=image_ctk)
   
label = CTkLabel(set_frame, text="Контраст")
label.grid(row=1, column=0, padx=10)

slider = CTkSlider(set_frame, command=contrast, from_=0, to=100)
slider.grid(row=1, column=1, padx=10)



win.mainloop()