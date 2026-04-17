from PIL import Image
import os
base_dir = os.path.dirname(__file__)
icon_path = os.path.join(base_dir, 'dog.jpeg')
img = Image.open(icon_path)
img.save('icon.ico', format = 'ICO', sizes = [(32,32)])