__package__ = 'utils'
import os
import shutil
import time
def CreateFolderifNotExist(folder):
    if not os.path.exists(folder):
        os.makedirs(folder)


def MoveFileIntoFolder(Folder, subfolder, files, update_text=None):
    for file in files:
        filename_only = os.path.basename(file)
        if update_text:
            message = f"Moving'\n--> \n'./{Folder}/\n{subfolder}/\n{filename_only}'"
            update_text(message)
        shutil.move(file,f'{Folder}/{subfolder}/{filename_only}')
        message = f"Done!\n--> \n'./{Folder}/\n{subfolder}/\n{filename_only}"
        update_text(message)


class default_template:
    def __init__(self):
        CreateFolderifNotExist('Material')
        CreateFolderifNotExist('Material/image')
        CreateFolderifNotExist('Material/audio')
        CreateFolderifNotExist('Material/text')
        CreateFolderifNotExist('Material/video')
        CreateFolderifNotExist('Material/other')
        CreateFolderifNotExist('Draft')

class group_file_by_Ext:
    def __init__(self, files, update_text=None):
        self.files = files
        self.update_label4 = update_text

    def group_move(self):
        ImageExt = [".png", ".jpg", ".jpeg"]
        DocExt = [".docx", ".doc", ".pdf"]
        VideoExt = [".mp4"]
        AudioExt = ['.mp3']
        Image = []
        Audio = []
        Docs = []
        Video = []
        Other = []
        for file in self.files:
            if os.path.splitext(file)[1].lower() in ImageExt:
                Image.append(file)
            elif os.path.splitext(file)[1].lower() in DocExt:
                Docs.append(file)
            elif os.path.splitext(file)[1].lower() in AudioExt:
                Audio.append(file)
            elif os.path.splitext(file)[1].lower() in VideoExt:
                Video.append(file)
            else:
                Other.append(file)
        MoveFileIntoFolder('Material', 'image' , Image, self.update_label4)
        MoveFileIntoFolder('Material', 'audio' , Audio, self.update_label4)
        MoveFileIntoFolder('Material', 'text' , Docs, self.update_label4)
        MoveFileIntoFolder('Material', 'video' , Video, self.update_label4)
        MoveFileIntoFolder('Material', 'other' , Other, self.update_label4)
