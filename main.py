from tkinter import *
from application import MainWindow

def main():
    root = Tk()
    root.geometry("300x300")
    # root.columnconfigure(0, weight=1)
    # root.rowconfigure((0, 1, 2, 3, 4, 5, 6, 7), weight=1)
    MainWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
