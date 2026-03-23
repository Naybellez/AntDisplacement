from IDFs_inone import IDF_handler
import pickle
import IDF_settings as IDFS
# IDFS.pickle_path
IDF_handler(IDFS.image_path, save_path = "C:/Users/frogl/Downloads/",seasons=False, entries = 10, hasData=True)