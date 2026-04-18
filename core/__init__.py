__package__ = 'core'
from utils import package
from config import get_config_log
from GUI.app_UI import app_gui 
import os
def main():
    logger = get_config_log()
    logger.info('BIBIBIBI~~ Welcome to AFC_vm!!')
    logger.info('Now Activate Cleanner!')
    app_activate = app_gui(app='app') 
    app_activate.input_layout()
    app_activate.start_engine()    
    # Folder_target = input("What would you like to clean? Please enter the target Folder Path!('C:...')")

    logger.info('OVER')
    print("Successfully Cleaned!!")