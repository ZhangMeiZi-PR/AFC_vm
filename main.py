import os
import sys
import logging
from watchdog.observers import Observer
from watchdog.events import LoggingEventHandler
import bundle.package 

logging.basicConfig(
    level=logging.INFO,
    filename=r'Test.log',
    filemode='a',
    format='%(asctime)s - %(levelname)s - %(message)s',
)
logger = logging.getLogger(__name__)
handler = logging.FileHandler(r'main.log','a')
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger.addHandler(handler)
handler.setFormatter(formatter)



if __name__ == "__main__":  
    
    logger.info('BIBIBIBI~~ Welcome to AFC_vm!!')
    logger.info('Now Activate Cleanner!')

    try:
        if len(sys.argv) > 1:
            path = sys.argv[1]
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
    
    bundle.package.default_template()
    bundle.package.group_file_by_Ext(files)

    
    logger.info('OVER')
    print("Successfully Cleaned!!")
    
   