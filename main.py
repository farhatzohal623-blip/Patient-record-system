import customtkinter
from frames import RightFrame, LeftFrame
customtkinter.set_default_color_theme("midnight.json")


class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()
        self.geometry("800x600")
        self.grid_rowconfigure(0, weight=1)  # configure grid system
        self.grid_columnconfigure(0, weight=1)

        self.r_frame = RightFrame(master=self, width=400)
        self.r_frame.place(x=0, y=0)

        self.l_frame = LeftFrame(master=self, width=400, height=600)
        self.l_frame.place(x=400, y=0)


app = App()
app.mainloop()