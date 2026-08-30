import math
import tkinter as tk
root = tk.Tk()
root.title("Simple Calculator")


#
def button_click(number):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, str(current) + str(number))
    

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)

    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")
#

def calculate_trig(operation):
    try: 
        degrees = float(entry.get())
        radian_val = math.radians(degrees)

        if operation == "sin":
            result = math.sin(radian_val)
        elif operation == "cos":
            result = math.cos(radian_val)
        elif operation == "tan":
            result = math.tan(radian_val)
        elif operation == "cosec":
            result = math.cosec(radian_val)
        elif operation == "sec":
            result = math.sec(radian_val)
        elif operation == "cot":
            result = math.cot(radian_val)
    
        entry.delete(0, tk.END)
        entry.insert(0, round(result, 4))
    except Exception as e:
        print("The breakdown happens bcoz:", e)
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

root = tk.Tk()
root.title("Simple Calculator")
entry = tk.Entry(root, width=20, font=("Arial", 16), borderwidth=5, )
entry.grid(row=0, column=0, columnspan=5)



button_1 = tk.Button(root, text="1", padx=20, pady=20, command=lambda: button_click(1), bg = "White")
button_2 =tk.Button(root, text="2", padx=20, pady=20, command=lambda: button_click(2), bg = "white")
button_3 = tk.Button(root, text="3", padx=20, pady=20, command=lambda:button_click(3), bg = "white")
button_4 = tk.Button(root, text="4", padx=20, pady=20, command=lambda: button_click(4), bg = "white")
button_5 = tk.Button(root, text="5", padx=20, pady=20, command=lambda: button_click(5), bg = "white")
button_6 = tk.Button(root, text="6", padx=20, pady=20, command=lambda: button_click(6), bg = "white")
button_7 = tk.Button(root, text="7", padx=20, pady= 20, command= lambda: button_click(7), bg = "white")
button_8 = tk.Button(root, text="8", padx=20, pady= 20, command=lambda: button_click(8),bg = "white")
button_9 = tk.Button(root, text="9", padx=20, pady=20, command=lambda: button_click(9),bg = "white")
button_0 = tk.Button(root, text="0", padx=20, pady=20, command=lambda: button_click(0), bg = "white")

button_sin = tk.Button(root, text="sin", padx=20, pady=20, command=lambda: calculate_trig("sin"))
button_cos = tk.Button(root, text ="cos", padx=20, pady=20, command=lambda: calculate_trig("cos"))
button_tan = tk.Button(root, text ="tan", padx=20, pady=20, command=lambda: calculate_trig("tan"))
button_cosec = tk.Button(root, text ="cosec", padx=20, pady=20, command=lambda: calculate_trig("cosec"))
button_sec = tk.Button(root, text ="sec", padx=20, pady=20, command=lambda: calculate_trig("sec"))
button_cot = tk.Button(root, text ="cot", padx=20, pady=20, command=lambda: calculate_trig("cot"))

button_add = tk.Button(root, text="+", padx=25, pady=20, command=lambda: button_click("+"), bg = "#dadedf")
button_sub = tk.Button(root, text="-", padx=25, pady=20, command=lambda: button_click("-"), bg = "#dadedf")
button_mul = tk.Button(root, text="*", padx=25, pady=20, command=lambda: button_click("*"),bg = "#dadedf")
button_div = tk.Button(root, text="/", padx=25, pady=20, command=lambda: button_click("/"), bg = "#dadedf")

#

button_clear = tk.Button(root, text="C", padx=20, pady=20, command=clear,bg = "#c78da2")
button_equal = tk.Button(root, text="=", padx=20, pady=20, command=calculate, bg = "#a2c78d")

button_1.grid(row=2, column=0)
button_2.grid(row=2, column=1)
button_3.grid(row=2, column=2)
button_4.grid(row=3, column=0)
button_5.grid(row=3, column=1)
button_6.grid(row=3, column=2)
button_7.grid(row=4, column=0)
button_8.grid(row=4, column=1)
button_9.grid(row=4, column=2)
button_0.grid(row=5, column=1)

button_add.grid(row=1, column=4)
button_sub.grid(row=2, column=4)
button_mul.grid(row=3, column=4)
button_div.grid(row=4, column=4)


button_sin.grid(row=6, column=0)
button_cos.grid(row=6, column=1)
button_tan.grid(row=6, column=2)
button_cosec.grid(row=7, column=0)
button_sec.grid(row=7, column=1)
button_cot.grid(row=7, column=2)



button_clear.grid(row=1, column=0)
button_equal.grid(row=1, column=1)


root.mainloop()