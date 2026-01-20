from tkinter import *
from tkinter import ttk

class MainWindow:
    def __init__(self, master = None):
        self.int_frame = ttk.Frame(master)
        self.int_frame.pack()
        self.vis = None
        self.entries = []
        self.entries.append(IntVar(self.int_frame, value=1))
        self.entries.append(IntVar(self.int_frame, value=1))
        self.entries.append(IntVar(self.int_frame, value=1))
        for i in range(0, 3):
            ttk.Label(self.int_frame, justify="left", text=f"Frame rate: circle #{i+1}").pack()
            ttk.Spinbox(self.int_frame, from_=1, to=200, textvariable=self.entries[i], state='readonly').pack(pady=10)
        
        quit = ttk.Button(self.int_frame, text="Quit", command=master.destroy)
        quit.pack(pady=10)

        run_btn = ttk.Button(self.int_frame, text="Run", command=lambda: self.run_vis(self.int_frame))
        run_btn.pack(pady=10)

    def run_vis(self, master):
        if self.vis == None or not self.vis.winfo_exists():
            d_circles = 200
            circle_size = 100
            self.vis = Toplevel(master)
            self.vis.geometry("1000x700")
            self.vis.update_idletasks()
            self.vis.transient(master)
            ttk.Label(self.vis, text="New window opened.").pack()
            canva = Canvas(self.vis, height=self.vis.winfo_height(), width=self.vis.winfo_width())
            canva.create_oval(0, 0, circle_size, circle_size, fill='black', tags="c1")
            canva.create_oval(0, d_circles, circle_size, d_circles+circle_size, fill='black', tags="c2")
            canva.create_oval(0, d_circles*2, circle_size, d_circles*2 + circle_size, fill='black', tags="c3")
            canva.pack(pady=50, fill="both", expand=True)
            canva.after(1000, lambda: self.move(canva))

    def move(self, canvas):
        dt = 1000 // int(self.entries[0].get())
        dx = dt // 5
        canvas.move("all", dx, 0)
        if canvas.coords("all")[0] > self.vis.winfo_width():
            for i in range(1, 4):
                canvas.coords(f"c{i}", -100, canvas.coords(f"c{i}")[1], 0, canvas.coords(f"c{i}")[3])
        canvas.after(dt, lambda: self.move(canvas))
