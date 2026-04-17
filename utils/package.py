import os
import shutil
__package__ = 'utils'
def CreateFolderifNotExist(folder):
    if not os.path.exists(folder):
        os.makedirs(folder)

def CreateFileifNotExist(file):
    with open(file, 'a') as f:
        pass


def MoveFileIntoFolder(Folder, subfolder, files):
    for file in files:
        filename_only = os.path.basename(file)
        print(f"DRY Run: Moving'{file}' --> '{Folder}/{subfolder}/{filename_only}'")
        shutil.move(file,f'{Folder}/{subfolder}/{filename_only}')


class default_template:
    def __init__(self):
        CreateFolderifNotExist('Material')
        CreateFolderifNotExist('Material/image')
        CreateFolderifNotExist('Material/audio')
        CreateFolderifNotExist('Material/text')
        CreateFolderifNotExist('Material/video')
        CreateFolderifNotExist('Draft')

class group_file_by_Ext:
    def __init__(self,files):
        self.files = files
    
    def group_move(self):
         ImageExt = [".png", ".jpg", ".jpeg"]
         DocExt = [".docx", ".doc", ".pdf"]
         VideoExt = [".mp4"]
         AudioExt = ['.mp3']

         Image = []
         for file in self.files:
             if os.path.splitext(file)[1].lower() in ImageExt:
                 Image.append(file)
         Docs = []
         for file in self.files:
             if os.path.splitext(file)[1].lower() in DocExt:
                 Docs.append(file)
         Audio = []
         for file in self.files:
             if os.path.splitext(file)[1].lower() in AudioExt:
                 Audio.append(file)
         Video = []
         for file in self.files:
             if os.path.splitext(file)[1].lower() in VideoExt:
                 Video.append(file)

         MoveFileIntoFolder('Material', 'image' , Image)
         MoveFileIntoFolder('Material', 'audio' , Audio)
         MoveFileIntoFolder('Material', 'text' , Docs)
         MoveFileIntoFolder('Material', 'video' , Video)
