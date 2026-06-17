from IDFs_inone import IDF_handler
import pickle
import IDF_settings as IDFS
# IDFS.pickle_path
IDF_handler(IDFS.image_path, save_path = IDFS.pickle_path, seasons=True, entries = 10, hasData=True, res = [57, 18])