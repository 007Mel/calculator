import tkinter as tk
from tkinter import StringVar

def equal_to():
    global equation
    final = eval(equation)
    result_var.set(str(final))

def clear_all():
    global equation
    equation = ''
    operation_var.set(equation)
    result_var.set('')

def clear():
    global equation
    equation = equation[:-1]
    operation_var.set(equation)

def making_frame(parent, height, bg='lightgrey', width=315, ipady=None, pady=0):
    w = tk.Frame(parent, height=height, bg=bg, width=width)
    if ipady is None:
        w.pack()
    else:
        w.pack(ipady=ipady)
    w.pack_propagate(False)
    return w

def label_content(parent, text, font_size, fg='#333', bg='lightgrey', pady=0):
    w = tk.Label(parent, textvariable=text, font=('monospace', font_size), fg=fg, bg=bg)
    w.pack(padx=10, side='right', pady=pady)
    return w

def calculator_button(text, row, col, active_bg='#777', active_fg='white', 
                      bg=None, command=None):
    w = tk.Button(main, text=text, width=5, font=('monospace', 18), activebackground= active_bg,
                  activeforeground=active_fg, bg=bg, fg=active_bg, command=command 
                  )
    w.grid(row=row, column=col)
    return w

def button_cliqued(n):
    global equation
    equation += n
    operation_var.set(equation)

def display_all_buttons(btn):
    for text, row, col, command in btn:
        return calculator_button(text=text, row=row, col=col, command=command)
    


# Root Config
root = tk.Tk()
root.title('Calculator')
root.geometry('315x355')
root.resizable(False, False)

# Screen
screen = making_frame(root, height=120)

result = making_frame(screen, height=70)
result_var = StringVar()
result_label = label_content(result, text=result_var, font_size=30)

operation = making_frame(screen, height=50)
equation = ''
operation_var = StringVar()
operation_label = label_content(operation, text=operation_var, font_size=20, fg='grey')


# Main
main = tk.Frame(root, width=315, height=300)
main.grid_propagate(False)
main.pack()

b1 = calculator_button('1', 0, 0, command=lambda: button_cliqued('1'))

buttons = [
    ('AC', 0, 0, clear_all, 'red'),
    ('C', 0, 1, clear, 'tomato'),
    ('.', 0, 2, lambda: button_cliqued('.'), 'skyblue'),
    ('+', 0, 3, lambda: button_cliqued('+'), 'skyblue'),
    ('7', 1, 0, lambda: button_cliqued('7'), '#777'),
    ('8', 1, 1, lambda: button_cliqued('8'), '#777'),
    ('9', 1, 2, lambda: button_cliqued('9'), '#777'),
    ('-', 1, 3, lambda: button_cliqued('-'), 'skyblue'),
    ('4', 2, 0, lambda: button_cliqued('4'), '#777'),
    ('5', 2, 1, lambda: button_cliqued('5'), '#777'),
    ('6', 2, 2, lambda: button_cliqued('6'), '#777'),
    ('x', 2, 3, lambda: button_cliqued('*'), 'skyblue'),
    ('1', 3, 0, lambda: button_cliqued('1'), '#777'),
    ('2', 3, 1, lambda: button_cliqued('2'), '#777'),
    ('3', 3, 2, lambda: button_cliqued('3'), '#777'),
    ('/', 3, 3, lambda: button_cliqued('/'), 'skyblue'),
    ('..', 4, 0, None, 'skyblue'),
    ('0', 4, 1, lambda: button_cliqued('0'), '#777'),
    ('%', 4, 2, None, 'skyblue'),
    ('=', 4, 3, equal_to, 'skyblue'),
]

for text, row, col, command, color in buttons:
        calculator_button(text=text, row=row, col=col, command=command, active_bg=color)

root.mainloop()