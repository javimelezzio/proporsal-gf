import tkinter as tk
import random
from tkinter import font

root = tk.Tk()
root.title("javimelezzio")
root.geometry("500x400")
root.resizable(False, False)
root.configure(bg="#ffb6c1")

label = tk.Label(
    root,
    text="do you wanna be my friend?",
    font=("Arial", 16),
    bg="#ffb6c1",
    fg="white"
)
label.pack(pady=30)


def accept():
    label.config(text="hi im javimelezzio, im your new friend")
    yes_button.place_forget()
    no_button.place_forget()

    emoji = tk.Label(root, text="😍", font=("Arial", 80), bg="#ffb6c1")
    emoji.place(relx=0.5, rely=0.45, anchor="center")

    texto_final = tk.Label(
        root,
        text="ig: melezzzio",
        bg="#ffb6c1",
        fg="white"
    )
    texto_final.place(relx=0.5, rely=0.8, anchor="center")


def move_no(event):
    new_x = random.randint(50, 400)
    new_y = random.randint(150, 300)
    no_button.place(x=new_x, y=new_y)


yes_button = tk.Button(
    root,
    text="yes, i wanna be your friend",
    bg="green",
    font=("Arial", 12),
    command=accept
)
yes_button.place(x=150, y=250)

no_button = tk.Button(
    root,
    text="No, bald",
    bg="red",
    font=("Arial", 12)
)
no_button.place(x=280, y=250)

no_button.bind("<Enter>", move_no)

root.mainloop()
