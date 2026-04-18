import customtkinter as ctk

window = ctk.CTk()
window.title("Калькулятор")
window.geometry("400x500")



result_field = ctk.CTkEntry(window, height=40)
result_field.pack(pady=10, padx = 10, fill = "x")


number_frame = ctk.CTkFrame(window)
number_frame.pack(pady=10)

def add_symbol(symbol):
    current = result_field.get()
    result_field.delete(0, "end")
    result_field.insert(0, current + symbol)


def do_math(symbol):
    try:
        current = eval(result_field.get())
        result_field.delete(0, "end")
        result_field.insert(0, str(current))
    except:
        result_field.delete(0, "end")
        result_field.insert(0, "Error")


def click_1():
    add_symbol('1')

def click_2():
    add_symbol('2')

def click_3():
    add_symbol('3')

def click_4():
    add_symbol('4')


def click_5():
    add_symbol('5')


def click_6():
    add_symbol('6')


def click_7():
    add_symbol('7')


def click_8():
    add_symbol('8')


def click_9():
    add_symbol('9')


def click_0():
    add_symbol('0')


def click_plus():
    add_symbol('+')


def click_minus():
    add_symbol('-')


def click_mult():
    add_symbol('*')


def click_div():
    add_symbol('/')


def click_point():
    add_symbol('.')

def click_result():
    add_symbol("=")

font = ("Arial", 26, "bold")

btn1 = ctk.CTkButton(number_frame, text="1", width=80, height=80, command=click_1)
btn1.grid(row=0, column=0, padx=5, pady=5)

btn2 = ctk.CTkButton(number_frame, text="2", width=80, height=80, command=click_2)
btn2.grid(row=0, column=1, padx=5, pady=5)

btn3 = ctk.CTkButton(number_frame, text="3", width=80, height=80, command=click_3)
btn3.grid(row=0, column=2, padx=5, pady=5)

btn_plus = ctk.CTkButton(number_frame, text="+", width=80, height=80, command=click_plus)
btn_plus.grid(row=0, column=3, padx=5, pady=5)

btn4 = ctk.CTkButton(number_frame, text="4", width=80, height=80, command=click_4)
btn4.grid(row=1, column=0, padx=5, pady=5)

btn5 = ctk.CTkButton(number_frame, text="5", width=80, height=80, command=click_5)
btn5.grid(row=1, column=1, padx=5, pady=5)

btn6 = ctk.CTkButton(number_frame, text="6", width=80, height=80, command=click_6)
btn6.grid(row=1, column=2, padx=5, pady=5)

btn_minus = ctk.CTkButton(number_frame, text="-", width=80, height=80, command=click_minus)
btn_minus.grid(row=1, column=3, padx=5, pady=5)

btn7 = ctk.CTkButton(number_frame, text="7", width=80, height=80, command=click_7)
btn7.grid(row=2, column=0, padx=5, pady=5)

btn8 = ctk.CTkButton(number_frame, text="8", width=80, height=80, command=click_8)
btn8.grid(row=2, column=1, padx=5, pady=5)

btn9 = ctk.CTkButton(number_frame, text="9", width=80, height=80, command=click_9)
btn9.grid(row=2, column=2, padx=5, pady=5)

btn_mult = ctk.CTkButton(number_frame, text="*", width=80, height=80, command=click_mult)
btn_mult.grid(row=2, column=3, padx=5, pady=5)

btn_div = ctk.CTkButton(number_frame, text="/", width=80, height=80, command=click_div)
btn_div.grid(row=3, column=3, padx=5, pady=5)

btn_0 = ctk.CTkButton(number_frame, text="0", width=80, height=80, command=click_0)
btn_0.grid(row=3, column=1, padx=5, pady=5)

btn_point = ctk.CTkButton(number_frame, text=".", width=80, height=80, command=click_point)
btn_point.grid(row=3, column=0, padx=5, pady=5)

btn_result = ctk.CTkButton(number_frame, text="=", width=80, height=80, command=click_result)
btn_result.grid(row=3, column=2, padx=5, pady=5)



window.mainloop()