from tkinter import *
from tkinter import ttk
import time

class MainWindow:
    def __init__(self, master = None):
        self.int_frame = ttk.Frame(master)
        self.int_frame.pack()
        self.vis = None
        self.circle_size = 75
        self.entries = []
        
        title = ttk.Label(self.int_frame, text="Framerate visualizer")
        title.configure(font=("Helvetica", 24))
        title.grid(columnspan=3, pady=25)

        for i in range(3):
            self.entries.append(IntVar(self.int_frame, value=30))
            ttk.Label(self.int_frame, text=f"Framerate circle #{i+1}:").grid(row=i+2, column=0, pady=5)
            Spinbox(self.int_frame, from_=1, to=200, width=15, textvariable=self.entries[i], state='readonly', repeatinterval=75).grid(row=i+2, column=1)
            ttk.Label(self.int_frame, text="Hz").grid(row=i+2, column=2)

        i += 1
        ttk.Label(self.int_frame, text=f"Speed:").grid(row=i+2, column=0)
        self.speed = Scale(self.int_frame, from_=50, to=1000, length=120, orient=HORIZONTAL)
        self.speed.set(180)
        self.speed.grid(row=i+2, column=1)
        ttk.Label(self.int_frame, text=f"px/s").grid(row=i+2, column=2)
        i += 1
        ttk.Button(self.int_frame, text="Start visualizer", width=20, command=lambda: self.run_vis(self.int_frame)).grid(row=i+2, column=0, columnspan=3, pady=10)
        i += 1
        ttk.Button(self.int_frame, text="Quit", width=20, command=master.destroy).grid(row=i+2, column=0, columnspan=3, pady=10)

    def run_vis(self, master):
        if self.vis == None or not self.vis.winfo_exists():
            self.circle_size = 75
            self.vis = Toplevel(master)
            self.vis.geometry("700x600")
            self.vis.resizable(width=True, height=False)
            self.vis.transient(master)
            
            c1 = Canvas(self.vis, height=self.circle_size)
            c1.create_oval(0, 0, self.circle_size, self.circle_size, fill='black')

            c2 = Canvas(self.vis, height=self.circle_size)
            c2.create_oval(0, 0, self.circle_size, self.circle_size, fill='black')

            c3 = Canvas(self.vis, height=self.circle_size)
            c3.create_oval(0, 0, self.circle_size, self.circle_size, fill='black')

            style = ttk.Style()
            style.configure(
                "BW.TLabel",
                font="Helvetica",
                fontsize=20
            )

            ttk.Label(self.vis, text="Circle #1", style="BW.TLabel").pack(pady=10)
            c1.pack(pady=20, fill="both", expand=True)

            ttk.Label(self.vis, text="Circle #2", style="BW.TLabel").pack(pady=10)
            c2.pack(pady=20, fill="both", expand=True)

            ttk.Label(self.vis, text="Circle #3", style="BW.TLabel").pack(pady=10)
            c3.pack(pady=20, fill="both", expand=True)

            start_time = time.perf_counter()

            c1.after(0, lambda: self.move(c1, 0, self.speed.get(), start_time))
            c2.after(0, lambda: self.move(c2, 1, self.speed.get(), start_time))
            c3.after(0, lambda: self.move(c3, 2, self.speed.get(), start_time))


    def move(self, canvas, entry_index, speed_pps, start_time):
        now = time.perf_counter()
        total_time = now - start_time

        track_length = self.vis.winfo_width() + self.circle_size

        distance_on_track = (self.circle_size + (total_time * speed_pps)) % track_length

        x_pos = distance_on_track - self.circle_size

        for item in canvas.find_all():
            canvas.coords(item, x_pos, 0, x_pos + self.circle_size, self.circle_size)

        f = int(self.entries[entry_index].get())
        delay_ms = 1000 // f

        canvas.after(delay_ms, lambda: self.move(canvas, entry_index, self.speed.get(), start_time))

