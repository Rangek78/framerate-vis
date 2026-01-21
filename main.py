from tkinter import *
from application import MainWindow

def main():
    root = Tk()
    root.geometry("300x300")
    MainWindow(root)
    root.resizable(width=False, height=False)
    root.mainloop()


if __name__ == "__main__":
    main()
