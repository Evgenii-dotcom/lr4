import tkinter as tk
import random

def change_color():
    colors = ['red', 'green', 'blue', 'yellow', 'purple', 'orange', 'pink']
    new_color = random.choice(colors)
    color_panel.config(bg=new_color)
    color_label.config(text=f"Цвет: {new_color}")

root = tk.Tk()
root.title("Цветная панель")
root.geometry("300x200")

color_panel = tk.Label(root, bg='red', height=10)
color_panel.pack(fill='x', padx=20, pady=10)

change_btn = tk.Button(root, text="Сменить цвет", command=change_color)
change_btn.pack(pady=5)

color_label = tk.Label(root, text="Цвет: red")
color_label.pack()

root.mainloop()