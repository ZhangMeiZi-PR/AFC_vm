import os
import sys
import logging
from watchdog.observers import Observer
from watchdog.events import LoggingEventHandler
import bundle 

logging.basicConfig(
    level=logging.INFO,
    filename='.\File_Cleanner\AFC_vm\Test.log',
    filemode='a',
    format='%(asctime)s - %(levelname)s - %(message)s',
)
logger = logging.getLogger(__name__)
handler = logging.FileHandler('.\File_Cleanner\AFC_vm\main.log','a')
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger.addHandler(handler)
handler.setFormatter(formatter)



if __name__ == "__main__":  
    
    logger.info('BIBIBIBI~~ Welcome to AFC_vm!!')
    logger.info('Now Activate Cleanner!')


    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = '.'

    # Folder_target = input("What would you like to clean? Please enter the target Folder Path!('C:...')")
    os.chdir(path)
    
  
    files = os.listdir()
    
    bundle.package.default_template(files)
    bundle.package.group_files_by_Ext(files)

    


    logger.info('OVER')
    print("Successfully Cleaned!!")
    
   