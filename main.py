import tkinter as tk
from tkinter import ttk

#Configuring the root screen
root = tk.Tk()
root.title('Simple Tkinter project')
root.geometry('500x500')

#Defining usefull variables
font = "'Arial', 18"

#All widgets stuff
label = tk.Label(root, text='Text label', font=(font)).pack(padx=50, pady=50)
textbox = tk.Text(root, height=3, font=(font)).pack(padx=20)
button = tk.Button(root, text='Button', font=(font)).pack(padx=20, pady=20)

#Widget list stuff
widgets = [
tk.Radiobutton,

]
for widget in widgets :
        widget = widget(root, text=widget.__name__).pack(padx=20, pady=20)

#tkinter mainloop
root.mainloop()
