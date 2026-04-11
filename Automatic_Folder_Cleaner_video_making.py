import os
import sys
import logging
from watchdog.observers import Observer
from watchdog.events import LoggingEventHandler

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



def CreateFileifNotExist(folder):
    if not os.path.exists(folder):
        os.makedirs(folder)

def MoveFileIntoFolder(FolderName, files):
    for file in files:
        print(f"DRY Run: Moving'{file}' --> '{FolderName}'")
        os.replace(file,f'{FolderName}\{file}')




if __name__ == "__main__":  
    
    logger.info('BIBIBIBI~~ Welcome to AFC_vm!!')
    logger.info('Now Activate Cleanner!')


    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        path = '.'

    Folder_target = input("What would you like to clean? Please enter the target Folder Path!('C:...')")
    os.chdir(Folder_target)
    

    files = os.listdir()
    
    ImageExt = [".png", ".jpg", ".jpeg"]
    DocExt = [".docx", ".doc", ".pdf"]
    MediaExt = [".mp3", ".mp4", ".flv"]

    CreateFileifNotExist("Image")
    CreateFileifNotExist("Docs")
    CreateFileifNotExist("Media")


    Image = []
    for file in files:
        if os.path.splitext(file)[1].lower() in ImageExt:
            Image.append(file)

    Docs = []
    for file in files:
        if os.path.splitext(file)[1].lower() in DocExt:
            Docs.append(file)

    Media = []
    for file in files:
        if os.path.splitext(file)[1].lower() in MediaExt:
            Media.append(file)
    
    MoveFileIntoFolder("Image",Image)
    MoveFileIntoFolder("Docs",Docs)
    MoveFileIntoFolder("Media",Media)
    
    logger.info('OVER')
    print("Successfully Cleaned!!")
    
