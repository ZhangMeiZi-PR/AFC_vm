__package__ = 'core'
from .MyObserver import MyObserver, Basehandler
from utils import package
from config import get_config_log
from GUI.app_UI import app_gui 
import os
import sys
def main():
    logger = get_config_log()
    logger.info('BIBIBIBI~~ Welcome to AFC_vm!!')
    logger.info('Now Activate Cleanner!')
    app_activate = app_gui(app='app') 
    app_activate.input_layout()
    browser_path = app_activate.get_enter()[0]
    target_path = app_activate.get_enter()[1]

    path_to_watch = browser_path
    try:
        if len(target_path) > 1 :
            path = target_path
        else:
            sys.exit('You must enter target file path!')
    
    except FileNotFoundError as e:
        print(f'Python looked for {e.filename} but not found!') 
    
    else:
        ensure = input(f'Please ensure your path is {path}, enter Y/Q to continue:')
        if ensure.lower() == 'y' : 
            pass
        elif ensure.lower() == 'q':
            sys.exit('Exiting program....')            
    # Folder_target = input("What would you like to clean? Please enter the target Folder Path!('C:...')")
    os.chdir(path)
    files = os.listdir()
    
    package.default_template()
    My_handler = Basehandler(function_move=package.group_file_by_Ext,path_to_watch=path_to_watch)
    My_observer = MyObserver(
        path_to_watch=path_to_watch,
        handler=My_handler
    )
    My_observer.run()
    logger.info('OVER')
    print("Successfully Cleaned!!")