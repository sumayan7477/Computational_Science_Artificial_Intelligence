
import tkinter as tk

window = tk.Tk()
window.title('Calculator')          # Name of the application
window.geometry("400x300+500+200")  # Size and location

def add(): 
    t3.delete(0, tk.END)    # remove the existing content
    num1 = float(t1.get())  # first number from entry t1
    num2 = float(t2.get())  # second number from entry t2
    result = num1 + num2    # their sum
    t3.insert(0, str(result))   # output this to entry t3

# Note that there are no parameters; t1,t2,t3 are global
    
def sub():
    t3.delete(0, tk.END)
    num1 = float(t1.get())
    num2 = float(t2.get())
    result = num1 - num2
    t3.insert(0, str(result))


# Adding labels
lbl1 = tk.Label(window, text='First number')
lbl2 = tk.Label(window, text='Second number')
lbl3 = tk.Label(window, text='Result')

lbl1.place(x=100, y=50)
lbl2.place(x=100, y=100)
lbl3.place(x=100, y=200)

# Adding entries / input - output
t1 = tk.Entry(bd=2)
t2 = tk.Entry(bd=2)
t3 = tk.Entry(bd=3)

t1.place(x=200, y=50)
t2.place(x=200, y=100)
t3.place(x=200, y=200)

# Adding buttons
b1 = tk.Button(window, text='Add', command=add)
b2 = tk.Button(window, text='Subtract', command=sub)

b1.place(x=100, y=150)
b2.place(x=200, y=150)

window.mainloop() # keeps the application going
