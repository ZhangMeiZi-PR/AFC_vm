__package__ = 'GUI' 
from customtkinter import *
import threading
from core import MyObserver
import os
from utils import package
import time
class app_gui:
    def __init__(self, app):
        self.app = app
        base_dir = os.path.dirname(__file__)
        self.path = os.path.join(base_dir, 'icon.ico')
    def exit_sys(self):
        self.app.destroy()
        os._exit(0)
    def get_enter(self):
        browser_path = self.etr1.get()
        target_path = self.etr2.get()
        return browser_path, target_path
    def start_engine(self):
        
        browser_path, target_path = self.get_enter()
        if len(browser_path) <= 1 or len(target_path) <= 1:
            self.lbl4.configure(text=f"Can't be Null! chun huo.", text_color='red')
            
        elif not os.path.exists(browser_path) or not os.path.exists(target_path):
            self.lbl4.configure(text=f"Invalid Path! Enter again, 2B.", text_color='red')
        else:
            self.lbl4.configure(text=f"Activating observer.... ", text_color='green')
            threading.Thread(target=self.run_MyObserver, args=(browser_path, target_path), daemon=True).start()
    def update_label4(self, message):
        self.lbl4.configure(text=message, text_color='blue')
        
    def run_MyObserver(self, browser, target):
        src_path = target
        os.chdir(src_path)
        files = os.listdir()
        package.default_template()
        my_Basehandler = MyObserver.Basehandler(path_to_watch=browser, update_label=self.update_label4)
        my_observer = MyObserver.MyObserver(browser, my_Basehandler)
        time.sleep(1)
        self.lbl4.configure(text='Waiting for files ....', text_color="#FF9A03")
        my_observer.run()        
    def save_label_text(self):
        self.app.destroy()
        os._exit(0)
        
    def input_layout(self):
        self.app = CTk()
        self.app.title('AFC_vm')
        self.app.geometry('600x300')
        self.app.grid_columnconfigure(0, weight=1)
        self.app.iconbitmap(self.path)
        

        self.btn = CTkButton(master=self.app, text='Enter', corner_radius=32, command=self.start_engine)
        self.btn.place(x=200, y=250, anchor='center')

        self.etr1 = CTkEntry(master=self.app, width=300, height=30, placeholder_text=" Enter your 'Browser download path' ")
        self.etr1.place(x=50, y=120, anchor='w')
        
        self.etr2 = CTkEntry(master=self.app, width=300, height=30, placeholder_text=" Enter your 'Target path' ")
        self.etr2.place(x=50, y=200, anchor='w')

        self.lbl1 = CTkLabel(master=self.app, text='Welcome to AFM_vm', font=('Arial',17) )
        self.lbl1.place(x=300, y=60, anchor='center')

        self.lbl2 = CTkLabel(master=self.app, text='From:', font=('Arial',17) )
        self.lbl2.place(x=50, y=85, anchor='w')

        self.lbl3 =  CTkLabel(master=self.app, text='To:', font=('Arial',17) )
        self.lbl3.place(x=50, y=165, anchor='w')

        self.lbl4 = CTkLabel(master=self.app, width=50, height=20, text='', justify='left')
        self.lbl4.place(x=370, y=150, anchor='w')
        
        self.app.protocol('WM_DELETE_WINDOW', self.save_label_text)
        self.app.mainloop()

        
        




