import customtkinter
import pandas as pd
import os
from tkinter import messagebox

class RightFrame(customtkinter.CTkFrame):
    gender_ = None
    part_ = None

    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs, fg_color="#004060", height=600)
        self.grid_rowconfigure(0, weight=1)  # configure grid system
        self.grid_columnconfigure(0, weight=1)

        # add widgets onto the frame, for example:
        self.label_header = customtkinter.CTkLabel(self, text="Safir Hospital", font=("Helvetica", 24), width=400)
        self.label_header.grid(row=0, column=0, columnspan=2, sticky="news", pady=40)

        self.name = customtkinter.CTkLabel(self, text="name", font=("Helvetica", 20))
        self.name.grid(row=1, column=0)
        self.name_entry = customtkinter.CTkEntry(self)
        self.name_entry.grid(row=1, column=1)

        self.age = customtkinter.CTkLabel(self, text="age", font=("Helvetica", 20))
        self.age.grid(row=2, column=0, pady=10)
        self.entry_age = customtkinter.CTkEntry(self)
        self.entry_age.grid(row=2, column=1, padx=50)

        def select_gender(gender):
            global gender_
            gender_ = gender

        self.gender = customtkinter.CTkLabel(self, text="Gender", font=("Helvetica", 20))
        self.gender.grid(row=3, column=0, pady=10)
        self.entry_gender = customtkinter.CTkOptionMenu(self, values=["-- gender --", "Male", "Female"],
                                                        command=select_gender)
        self.entry_gender.grid(row=3, column=1, padx=50)

        def select_part( part):
            global part_
            part_ = part

        self.part = customtkinter.CTkLabel(self, text="Part", font=("Helvetica", 20))
        self.part.grid(row=4, column=0, pady=10)
        self.entry_part = customtkinter.CTkOptionMenu(self,
                                                      values=["-- parts --", "eye", "teeth", "thought and ear"],                                                   command=select_part)
        self.entry_part.grid(row=4, column=1, padx=50)

        self.fee = customtkinter.CTkLabel(self, text="Fee", font=("Helvetica", 20))
        self.fee.grid(row=5, column=0, pady=10)
        self.entry_fee = customtkinter.CTkEntry(self)
        self.entry_fee.grid(row=5, column=1, padx=50)

        self.discount = customtkinter.CTkLabel(self, text="discount", font=("Helvetica", 20))
        self.discount.grid(row=6, column=0, pady=10)
        self.entry_discount = customtkinter.CTkEntry(self)
        self.entry_discount.grid(row=6, column=1, padx=50)

        def get_data(event):
            global data
            try:
                gender = gender_
                part = part_
            except NameError:
                messagebox.showerror("incomplete data", "Please fill the data correctly")
            name = self.name_entry.get()
            age = self.entry_age.get()
            fee = self.entry_fee.get()
            discount = self.entry_discount.get()
            if name and age and gender and gender != "-- gender --" and part and fee and discount and part != "-- parts --":
                data = {
                    "name": name,
                    "age": age,
                    "gender":gender,
                    "part": part,
                    "fee": fee,
                    "discount": discount
                }
                new_df = pd.DataFrame(data, index=[0])
                if os.path.isfile("data.csv"):
                    df = pd.read_csv("data.csv")
                    new = pd.concat([new_df, df], axis=0)
                    new.to_csv("data.csv", index=False)
                else:
                    new_df.to_csv("data.csv", index=False)
                messagebox.showinfo("Added", f"{name} is added")

                for i in self.entry_fee, self.entry_discount, self.entry_age, self.name_entry:
                    i.delete(0, "end")

                self.name_entry.focus()
                self.entry_gender.set("--gender--")
                self.entry_part.set("-- parts --")

            else:
                messagebox.showerror("incomplete data", "Please fill the data correctly")

        self.btn = customtkinter.CTkButton(self, text="Save", font=("Helvetica", 20),
                                           command=lambda : get_data(None))
        self.btn.grid(row=7, column=0, pady=10, columnspan=2)


        self.a = customtkinter.CTkLabel(self, text="", font=("Helvetica", 20))
        self.a.grid(row=8, column=0, columnspan=2, pady=70)

        self.entry_discount.bind("<Return>", get_data)




class LeftFrame(customtkinter.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
