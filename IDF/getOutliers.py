from Sorting_functions import print_outliers
import Checking_sorteddata_findPatterns as Sorted
from Sorting_functions import get_Outliers
import pickle


"""pickles = ["IDSW_L1_RollDiffs.pkl", "IDSW_L2_RollDiffs.pkl", "IDSW_L3_RollDiffs.pkl", "IDSW_L4_RollDiffs.pkl",
           "IDSW_L5_RollDiffs.pkl", "IDSW_L7_RollDiffs.pkl", "IDSW_L8_RollDiffs.pkl",
           "IDSW_L9_RollDiffs.pkl","IDSW_L10_RollDiffs.pkl","IDSW_L11_RollDiffs.pkl"]"""

bigPicklepath = "C:/Users/frogl/pythoncode/lecunBackUp/SAves/rIDF_Seasons.pkl"

with open(bigPicklepath, "rb") as f:
    loc_roll_diffs, loc_names = pickle.load(f)
#print(len(loc_roll_diffs))

L1 = loc_roll_diffs[0]
L2 = loc_roll_diffs[1]
L3 = loc_roll_diffs[2]
L4 = loc_roll_diffs[3]
L5 = loc_roll_diffs[4]
L7 = loc_roll_diffs[5]
L8 = loc_roll_diffs[6]
L9 = loc_roll_diffs[7]
L10 = loc_roll_diffs[8]
L11 = loc_roll_diffs[9]

all_locations = [L1, L2, L3, L4, L5, L7, L8, L9, L10, L11]

for ldx, location in enumerate(all_locations):
    mins = []
    devients = []
    #print(len(location))
    #print(location[2])
    #break
    for idx, i in enumerate(location[2]): # for each image
        #print(len(i))
        #print(len(i[1]))
        
        all = []
        for j in i[1]: # for tuple in rolls (roll, result)
            #print(j)
            all.append(j[1])
            
        mins.append((idx, min(all)))
    for m in mins:
        if m[1] >= 1.6e7:
            devients.append(m)#

    print(f"LOCATION : {ldx+1}, \n  DEVIENTS: {devients}")
#devients.append(get_Outliers(L1))
#print(devients)