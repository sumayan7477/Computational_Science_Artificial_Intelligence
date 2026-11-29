import tkinter as tk


def main():
    root = tk.Tk()
    label = tk.Label(root, text="Hello World!")
    label.pack(side="top", fill="both", expand=True)
    root.mainloop()


if __name__ == "__main__":
    main()

# Line 1
# import tkinter as tk



# - import loads a Python module.
# - tkinter is Python's built-in GUI library.
# - as tk gives it a shorter name.
# Instead of writing tkinter.Label(), we can write tk.Label().
# Line 2
# def main():



# - def is used to define a function.
# - main is the function name.
# - () means this function doesn't require any arguments.
# - : indicates the beginning of the function body.
# Everything indented under this line belongs to the main() function.
# Line 3
# root = tk.Tk()



# This creates the main application window.
# - tk.Tk() creates a Tkinter window.
# - root is the variable storing that window.
# Think of root as the container where you will put all your GUI elements.
# Line 4
# label = tk.Label(root, text="Hello World!")



# This creates a text label inside the window.

# There are two important arguments:
# - root: tells Python which window should contain the label.
# - text="Hello World!": specifies the text displayed.
# label stores the created label object.
# Line 5
# label.pack(side="top", fill="both", expand=True)



# This tells Tkinter where and how to display the label.

# Let's understand each argument:
# Argument	Meaning
# pack()	Places the widget inside its parent
# side="top"	Positions it at the top
# fill="both"	Allows it to fill horizontally and vertically
# expand=True	Allows it to use available extra space

# Important: Creating a label doesn't automatically display it. You need a geometry manager such as pack().
# Line 6
# root.mainloop()



# This is the event loop.

# It:
# - Keeps the window open.
# - Waits for user actions.
# - Handles events such as clicking, resizing and closing the window.
# - Updates the GUI when necessary.
# Without mainloop(), the window would usually close immediately after the program finishes.