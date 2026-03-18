import tkinter as tk
from tkinter import simpledialog,messagebox

# creat the main window
root = tk.Tk()
root.withdraw()  # hide the empty window

# ask the user to enter their name
name = simpledialog.askstring("Name","Enter your name:")

# greet the user
if name:
    messagebox.showinfo("Welcome","Hello" + name +" !Welcome!")
else:
    messagebox.showinfo("Welcome", "Hello! Welcome!")
    
# close the program
root.mainloop() 