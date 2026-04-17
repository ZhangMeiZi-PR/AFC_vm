__package__ = 'GUI' 
from customtkinter import *
class app_gui:
    def __init__(self, app):
        self.app = app
        base_dir = os.path.dirname(__file__)
        self.path = os.path.join(base_dir, 'icon.ico')
    def get_enter(self):
        browser_path = self.etr1.get()
        target_path = self.etr2.get()
        return browser_path, target_path
  
    def input_layout(self):
        self.app = CTk()
        self.app.title('AFC_vm')
        self.app.geometry('600x300')
        self.app.grid_columnconfigure(0, weight=1)
        self.app.iconbitmap(self.path)

        self.btn = CTkButton(master=self.app, text='Enter', corner_radius=32)
        self.btn.place(x=300, y=220, anchor='center')

        self.etr1 = CTkEntry(master=self.app, width=300, height=30, placeholder_text=" Enter your 'Browser download path' ")
        self.etr1.place(x=300, y=120, anchor='center')
        
        self.etr2 = CTkEntry(master=self.app, width=300, height=30, placeholder_text=" Enter your 'Target path' ")
        self.etr2.place(x=300, y=170, anchor='center')

        self.lbl1 = CTkLabel(master=self.app, text='Welcome to AFM_vm', font=('Arial Black',17) )
        self.lbl1.place(x=300, y=70, anchor='center')

        self.lbl2 = CTkLabel(master=self.app, text='From:', font=('Arial',17) )
        self.lbl2.place(x=120, y=120, anchor='center')

        self.lbl3 =  CTkLabel(master=self.app, text='To:', font=('Arial',17) )
        self.lbl3.place(x=130, y=170, anchor='center')

        self.app.mainloop()

        
        



app_run = app_gui(app='app')
strart_app = app_run.input_layout()

