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



def Create_Folder_If_Not_Exist(folder):
     if not os.path.exists(folder):
        os.makedirs(folder)

 

def Move_file_into_Folder(FolderName, files):
    for file in files:
        print(f"DRY RUN: Moving '{file}' ---> '{FolderName}'")
        os.replace(file,f"{FolderName}/{file}")
        



if __name__ == "__main__":  
    
    logger.info('BIBIBIBI~~ Welcome to AFC_vm!!')
    logger.info('Now Activate Cleanner!')

    Folder_target = input("What would you like to clean? Please enter the target Folder Path!('C:...')")
    os.chdir(Folder_target)
    

    files = os.listdir()
    
    ImageExt = [".png", ".jpg", ".jpeg"]
    DocExt = [".docx", ".doc", ".pdf"]
    MediaExt = [".mp3", ".mp4", ".flv"]

    Create_Folder_If_Not_Exist("Image")
    Create_Folder_If_Not_Exist("Docs")
    Create_Folder_If_Not_Exist("Media")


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
    
    Move_file_into_Folder("Image",Image)
    Move_file_into_Folder("Docs",Docs)
    Move_file_into_Folder("Media",Media)

    print("Successfully Cleaned!!")

