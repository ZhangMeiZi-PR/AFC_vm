import os
import time

class FileEvent:
    def __init__(self, event_type, path):
        self.event_type = event_type                     
        self.path = path

class Basehandler:
    def on_created(self, event):
        """Triggered when a new file is detected."""
        print(f"DEBUG: Handler recived 'created' event for: {event.path}")
    def on_deleted(self, event):
        """Triggered when a new file is removed."""
        print(f"DEBUG: Handler recived 'created' event for: {event.path}")

class MyObserver:
    def __init__(self, path_to_watch, handler):
        self.path_to_watch = path_to_watch 
        self.handler = handler
        self.snapshot = set(os.listdir(self.path_to_watch))
    def run(self):    
        try:  
            print(f"Monitering file {self.path_to_watch}......")
            pinrt("\nEnter 'ctrl + c' to stop")
            while True:
                current_status = set(os.listdir(self.path_to_watch))
                add = current_status - self.snapshot
                for file_name in add:
                    event_created = FileEvent('created', file_name)
                    self.handler.on_created(event_created)
                self.snapshot = set(os.listdir(self.path_to_watch))

                time.sleep(1)
        except KeyboardInterrupt:
            print('\nMyObserver stopped mannually.')


                    


            
            

