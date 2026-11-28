import tkinter as tk


def main():
    root = tk.Tk()
    label = tk.Label(root, text="Hello World!")
    label.pack(side="top", fill="both", expand=True)
    root.mainloop()


if __name__ == "__main__":
    main()
