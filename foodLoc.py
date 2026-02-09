import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
#import math as maths
#import scipy
import astropy.stats as astro
import cv2
from trajectory_process_functions import find_points
import os

print(" dir dir dir dir ",os.getcwd(), "dir dir dir dir ")
#print(cwd)

# from trajectory_process_functions.py seyi

# import df
antTrackDF = pd.read_csv("AbbottsWoodsCombinedTidy.csv", low_memory=False)

# convert ID datatypes to be readable later
antTrackDF['ID'] = antTrackDF.ID.astype(str)


bkgnd = plt.imread("testA_ant1_image.jpg")
plt.imshow(bkgnd)
plt.show()

foodloc = find_points(bkgnd, "click on food")
"""print(antTrackDF.head())



plt.show()


"""