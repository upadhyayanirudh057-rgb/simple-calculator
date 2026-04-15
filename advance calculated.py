import tkinter as tk
import math

# Functions
def click(event):
    text = event.widget.cget("text")

    if text == "=":
        try:
            result = str(eval(screen.get()))
            screen.set(result)
        except:
            screen.set("Error")

    elif text == "C":
        screen.set("")

    elif text == "√":
        try:
            result = str(math.sqrt(float(screen.get())))
            screen.set(result)
        except:
            screen.set("Error")

    elif text == "x²":
        try:
            result = str(float(screen.get())**2)
            screen.set(result)
        except:
            screen.set("Error")

    else:
        screen.set(screen.get() + text)

# Keyboard support
def key_input(event):
    key = event.char
    if key in "0123456789+-*/.":
        screen.set(screen.get() + key)
    elif event.keysym == "Return":
        try:
            result = str(eval(screen.get()))
            screen.set(result)
        except:
            screen.set("Error")
    elif event.keysym == "BackSpace":
        screen.set(screen.get()[:-1])

# Main window
root = tk.Tk()
root.title("Advanced Calculator")
root.geometry("320x450")
root.configure(bg="#1e1e1e")

# Screen
screen = tk.StringVar()
entry = tk.Entry(root, textvar=screen, font="Arial 22", bg="#2d2d2d", fg="white", bd=5)
entry.pack(fill="both", ipadx=8, pady=10)

# Buttons layout
buttons = [
    ['7','8','9','/'],
    ['4','5','6','*'],
    ['1','2','3','-'],
    ['0','.','=','+'],
    ['C','√','x²']
]

# Create buttons
for row in buttons:
    frame = tk.Frame(root, bg="#1e1e1e")
    frame.pack()
    for btn in row:
        b = tk.Button(frame, text=btn, font="Arial 14",
                      width=5, height=2,
                      bg="#3c3f41", fg="white",
                      activebackground="#5a5d60")
        b.pack(side="left", padx=5, pady=5)
        b.bind("<Button-1>", click)

# Bind keyboard
root.bind("<Key>", key_input)

root.mainloop()