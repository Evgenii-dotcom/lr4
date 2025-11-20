import tkinter as tk
from tkinter import messagebox

def exit_app():
    if messagebox.askokcancel("Выход", "Вы уверены, что хотите выйти?"):
        root.quit()

root = tk.Tk()
root.title("Простое меню - Tkinter")
root.geometry("300x200")

menubar = tk.Menu(root)

file_menu = tk.Menu(menubar, tearoff=0)
file_menu.add_command(label="Exit", command=exit_app)

menubar.add_cascade(label="File", menu=file_menu)

root.config(menu=menubar)

label = tk.Label(root, text="Приложение с меню File → Exit", 
                font=('Arial', 12), pady=50)
label.pack()

root.mainloop()