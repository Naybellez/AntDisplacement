from IDFs_inone import IDF_Blankhandler
import IDF_settings

import time
from PIL import Image, ImageChops

"""
Creates The template used for IDF plot creation
"""



image1 = Image.open(IDF_settings.image_path + "IDSW008_310524_0925_W_0220_O.jpg")
image2 = Image.open(IDF_settings.image_path + "IDSW008_310524_0925_N_0214_O.jpg")

t1 = time.perf_counter()
result = ImageChops.difference(image1, image2)
t2 = time.perf_counter()

print("executon toem ", t2-t1)

IDF_Blankhandler(IDF_settings.image_path)