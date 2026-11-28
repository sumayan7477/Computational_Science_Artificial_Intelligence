import tkinter as tk

class Calculator(tk.Frame):
    def __init__(self, parent):
        tk.Frame.__init__(self, parent)
        self.parent = parent
        self.create_widgets()

    def create_widgets(self):
        self.display = tk.Entry(self, font=('Helvetica', 24), justify='right', bd=4, relief='sunken')
        self.display.grid(row=0, column=0, columnspan=5, sticky='ew')

        buttons = (
            ('7', '8', '9', '/'),
            ('4', '5', '6', '*'),
            ('1', '2', '3', '-'),
            ('0', '.', '=', '+'),
        )

        for row, button_row in enumerate(buttons, 1):
            for column, button in enumerate(button_row):
                if button == '0':
                    tk.Button(self, text=button, font=('Helvetica', 24), width=2, relief='raised', bd=4, command=lambda: self.button_press(button)).grid(row=row, column=column, columnspan=2, sticky='ew')
                else:
                    tk.Button(self, text=button, font=('Helvetica', 24), width=2, relief='raised', bd=4, command=lambda button=button: self.button_press(button)).grid(row=row, column=column, sticky='ew')

        clear_button = tk.Button(self, text='AC', font=('Helvetica', 24), width=2, relief='raised', bd=4, command=self.clear)
        clear_button.grid(row=1, column=4, sticky='ew')

    def clear(self):
        self.display.delete(0, tk.END)

    def button_press(self, button):
        if button == '=':
            try:
                result = eval(self.display.get())
                self.display.delete(0, tk.END)
                self.display.insert(0, result)
            except ZeroDivisionError:
                self.display.delete(0, tk.END)
                self.display.insert(0, 'Error')
        elif button == 'AC':
            self.clear()
        else:
            self.display.insert(tk.END, button)

if __name__ == '__main__':
    root = tk.Tk()
    root.title('Calculator')
    app = Calculator(root)
    app.grid()
    root.mainloop()