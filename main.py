import tkinter as tk
from tkinter import ttk

# Configuring the root screen
root = tk.Tk()
root.title('Simple Tkinter project')
root.geometry('500x500')

# Defining useful variables
font = "'Arial', 18"

# All widgets stuff
label = tk.Label(root, text='Text label', font=(font)).pack(padx=50, pady=50)

textbox = tk.Text(root, height=3, font=(font))
textbox.pack(padx=20)

# Function to get user input from the textbox
def get_user_text():
    user_text = textbox.get("1.0", "end-1c")  # Get the text from the textbox
    print(user_text)  # Print or use the variable as needed

button = tk.Button(root, text='Button', font=(font), command=get_user_text).pack(padx=20, pady=20)

# tkinter mainloop
root.mainloop()
