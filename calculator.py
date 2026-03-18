import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.configure(bg="black")

# display
entry = tk.Entry(root, width=20, font=("Arial", 20),
                 bg="black", fg="white", borderwidth=0, justify="right")
entry.grid(row=0, column=0, columnspan=4, pady=10)

# functions
def press(num):
    entry.insert(tk.END, num)

def equal():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def clear():
    entry.delete(0, tk.END)

# styles
btn_dark = {"bg": "#333333", "fg": "white", "width": 5, "height": 2, "font": ("Arial", 14), "bd": 0}
btn_orange = {"bg": "#ff9500", "fg": "white", "width": 5, "height": 2, "font": ("Arial", 14), "bd": 0}

# buttons
tk.Button(root, text="7", command=lambda: press("7"), **btn_dark).grid(row=1, column=0)
tk.Button(root, text="8", command=lambda: press("8"), **btn_dark).grid(row=1, column=1)
tk.Button(root, text="9", command=lambda: press("9"), **btn_dark).grid(row=1, column=2)
tk.Button(root, text="÷", command=lambda: press("/"), **btn_orange).grid(row=1, column=3)

tk.Button(root, text="4", command=lambda: press("4"), **btn_dark).grid(row=2, column=0)
tk.Button(root, text="5", command=lambda: press("5"), **btn_dark).grid(row=2, column=1)
tk.Button(root, text="6", command=lambda: press("6"), **btn_dark).grid(row=2, column=2)
tk.Button(root, text="×", command=lambda: press("*"), **btn_orange).grid(row=2, column=3)

tk.Button(root, text="1", command=lambda: press("1"), **btn_dark).grid(row=3, column=0)
tk.Button(root, text="2", command=lambda: press("2"), **btn_dark).grid(row=3, column=1)
tk.Button(root, text="3", command=lambda: press("3"), **btn_dark).grid(row=3, column=2)
tk.Button(root, text="-", command=lambda: press("-"), **btn_orange).grid(row=3, column=3)

tk.Button(root, text="C", command=clear, **btn_dark).grid(row=4, column=0)
tk.Button(root, text="0", command=lambda: press("0"), **btn_dark).grid(row=4, column=1)
tk.Button(root, text="=", command=equal, **btn_orange).grid(row=4, column=2)
tk.Button(root, text="+", command=lambda: press("+"), **btn_orange).grid(row=4, column=3)

root.mainloop()