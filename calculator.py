import tkinter as tk
from tkinter import messagebox

# Function to handle button click
def click(event):
    text = event.widget.cget("text")
    
    if text == "=":
        try:
            result = str(eval(screen.get()))
            screen.set(result)
        except Exception as e:
            messagebox.showerror("Error", "Invalid Input")
            screen.set("")
    elif text == "C":
        screen.set("")
    else:
        screen.set(screen.get() + text)

# Create main window
root = tk.Tk()
root.title("Best Python Calculator 🔥")
root.geometry("400x600")
root.resizable(False, False)

screen = tk.StringVar()
entry = tk.Entry(root, textvar=screen, font="Arial 24", bd=10, relief=tk.RIDGE, justify="right")
entry.pack(fill="both", ipadx=8, pady=10, padx=10)

# Button layout
buttons = [
    ['7','8','9','/'],
    ['4','5','6','*'],
    ['1','2','3','-'],
    ['0','.','=','+'],
    ['C']
]

for r, row in enumerate(buttons):
    frame = tk.Frame(root)
    frame.pack(expand=True, fill="both")
    for c, char in enumerate(row):
        btn = tk.Button(frame, text=char, font="Arial 20", relief=tk.RAISED, bd=5)
        btn.pack(side="left", expand=True, fill="both")
        btn.bind("<Button-1>", click)

# Run the application
root.mainloop()
