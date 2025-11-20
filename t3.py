import tkinter as tk

def button_click(number):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(number))

def button_clear():
    entry.delete(0, tk.END)

def button_equal():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Ошибка")

root = tk.Tk()
root.title("Простой калькулятор")
root.geometry("400x400")

entry = tk.Entry(root, width=35, borderwidth=5, font=('Arial', 14))
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', 'C', '=', '+'
]

row = 1
col = 0

for button in buttons:
    if button == '=':
        cmd = button_equal
    elif button == 'C':
        cmd = button_clear
    else:
        cmd = lambda x=button: button_click(x)
    
    tk.Button(root, text=button, padx=20, pady=20, font=('Arial', 12),
              command=cmd).grid(row=row, column=col, padx=5, pady=5)
    
    col += 1
    if col > 3:
        col = 0
        row += 1

root.mainloop()