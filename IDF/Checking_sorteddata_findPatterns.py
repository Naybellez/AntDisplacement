import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from IDFs_inone import sort_imagesby_loc, sort_by_datetime, get_rollDifferences
from Sorting_functions import get_Outliers
import pickle
import cv2

dataPath= "C:/Users/frogl/Downloads/IDSW_Centered/"

LocationSortedImages = sort_imagesby_loc(dataPath)

dateTimeSortedImages = sort_by_datetime(LocationSortedImages)

SortedLoc1 = dateTimeSortedImages[0]
SortedLoc2 = dateTimeSortedImages[1]
SortedLoc3 = dateTimeSortedImages[2]
SortedLoc4 = dateTimeSortedImages[3]
SortedLoc5 = dateTimeSortedImages[4]
SortedLoc6 = dateTimeSortedImages[5]
SortedLoc7 = dateTimeSortedImages[6]
SortedLoc8 = dateTimeSortedImages[7]
SortedLoc9 = dateTimeSortedImages[8]
SortedLoc10 = dateTimeSortedImages[9]
SortedLoc11 = dateTimeSortedImages[10]

#print(SortedLoc1)
loc1_refImage = SortedLoc1[1][0]
loc2_refImage = SortedLoc2[1][0]
loc3_refImage = SortedLoc3[1][0]
loc4_refImage = SortedLoc4[1][0]
loc5_refImage = SortedLoc5[1][0]
#loc6_refImage = SortedLoc6[1][0]
loc7_refImage = SortedLoc7[1][0]
loc8_refImage = SortedLoc8[1][0]
loc9_refImage = SortedLoc9[1][0]
loc10_refImage = SortedLoc10[1][0]
loc11_refImage = SortedLoc11[1][0]

pickles = ["IDSW_L1_RollDiffs.pkl", "IDSW_L2_RollDiffs.pkl", "IDSW_L3_RollDiffs.pkl", "IDSW_L4_RollDiffs.pkl",
           "IDSW_L5_RollDiffs.pkl", "IDSW_L7_RollDiffs.pkl", "IDSW_L8_RollDiffs.pkl",
           "IDSW_L9_RollDiffs.pkl","IDSW_L10_RollDiffs.pkl","IDSW_L11_RollDiffs.pkl"]



"""Loc1_outlierIndexes = [96]
# Location 2
Loc2_outlierIndexes = [14, 155, 158, 161, 194, 195, 196, 197, 198, 199, 200, 201,
            202, 203, 208, 217, 220, 252, 254, 257, 258, 260]

Loc3_outlierIndexes = [44, 64, 196, 197, 202]
Loc4_outlierIndexes = [224]
Loc5_outlierIndexes = [60, 65, 140, 244, 276, 277, 279, 282, 287, 295, 296, 299, 307, 310]
Loc7_outlierIndexes = [107, 109, 136, 177, 178, 187, 188, 218, 234, 235, 236, 238, 239, 240,
                        241, 242, 267, 268, 275, 276, 280, 283, 286, 290]
Loc8_outlierIndexes = [251, 253, 291, 308, 310, 313]
Loc9_outlierIndexes = [284, 290, 292]
Loc10_outlierIndexes = [278, 284, 285]
Loc11_outlierIndexes = [197, 212, 230, 252, 255, 265, 289, 292]"""


#######  1.6e7
Loc1_outlierIndexes = [242]
Loc2_outlierIndexes = []
Loc3_outlierIndexes = [64]
Loc4_outlierIndexes = []
Loc5_outlierIndexes = []
Loc7_outlierIndexes = [234, 241]
Loc8_outlierIndexes = []
Loc9_outlierIndexes = []
Loc10_outlierIndexes = [285]
Loc11_outlierIndexes = [265]

#######  1.5e7
"""Loc1_outlierIndexes = [239, 242]
Loc2_outlierIndexes = [195, 201]
Loc3_outlierIndexes = [64]
Loc4_outlierIndexes = []
Loc5_outlierIndexes = []
Loc7_outlierIndexes = [234, 236, 239, 240, 241]
Loc8_outlierIndexes = []
Loc9_outlierIndexes = []
Loc10_outlierIndexes = [278, 285]
Loc11_outlierIndexes = [197, 255, 265, 289]"""

##### 1.4e7
"""Loc1_outlierIndexes = [162, 165, 167, 169, 185, 188, 239, 242]
Loc2_outlierIndexes = [194, 195, 197, 198, 200, 201, 202, 203, 217, 260]
Loc3_outlierIndexes = [44, 64, 197]
Loc4_outlierIndexes = []
Loc5_outlierIndexes = [60, 276, 277, 282, 295]
Loc7_outlierIndexes = [188, 234, 235, 236, 239, 240, 241, 242, 267]
Loc8_outlierIndexes = []
Loc9_outlierIndexes = []
Loc10_outlierIndexes = [278, 285]
Loc11_outlierIndexes = [197, 255, 265, 289]"""


###### Non_outlierComparisons
def randomly_chosen_Inliers(listLength, outliers):
    import random
    ns = []
    i=0
    while i <= 5:
        n = random.randint(0, listLength)
        #print(f" {n}  /   {listLength}")
        if n not in outliers and n not in ns and n!=0:
            ns.append(n)
            i += 1
        else:
            continue
    return ns


Loc1_InlierIndexes = randomly_chosen_Inliers(len(SortedLoc1[1]), Loc1_outlierIndexes)
Loc2_InlierIndexes = randomly_chosen_Inliers(len(SortedLoc2[1]), Loc2_outlierIndexes)
Loc3_InlierIndexes = randomly_chosen_Inliers(len(SortedLoc3[1]), Loc3_outlierIndexes)
Loc4_InlierIndexes = randomly_chosen_Inliers(len(SortedLoc4[1]), Loc4_outlierIndexes)
Loc5_InlierIndexes = randomly_chosen_Inliers(len(SortedLoc5[1]), Loc5_outlierIndexes)
Loc7_InlierIndexes = randomly_chosen_Inliers(len(SortedLoc7[1]), Loc7_outlierIndexes)
Loc8_InlierIndexes = randomly_chosen_Inliers(len(SortedLoc8[1]), Loc8_outlierIndexes)
Loc9_InlierIndexes = randomly_chosen_Inliers(len(SortedLoc9[1]), Loc9_outlierIndexes)
Loc10_InlierIndexes = randomly_chosen_Inliers(len(SortedLoc10[1]), Loc10_outlierIndexes)
Loc11_InlierIndexes = randomly_chosen_Inliers(len(SortedLoc11[1]), Loc11_outlierIndexes)