import sys
sys.path.append('../.')
import numpy as np
import pandas as pd
import os
import sys
sys.path.append("../../.'")
from  AT_plots import polarPlot_largeDF, cart2pola, rel2Nest, get_angle
import AntTrack.Maps.N1_distDir as N1

#from AntTrackFacet2_funcs import multiTrackplot3

#anttracks = pd.read_csv("AntTrack/csv/RealAnts_ALL_TRIM.csv", dtype = {"ID":"string", "Sector":"string"})#, "Direction":float})
#anttracks = anttracks.iloc[1:]

#print(anttracks[(anttracks['Nest']=='Wigwam')&(anttracks['Condition']=="On-route 1 ZV")])
print(f"Tree dir raw (rads) {N1.MainTree[1]}")
print(f"Tree Dir degrees  {np.rad2deg(N1.MainTree[1])}")
print(f"Tree Dir rel2nest {rel2Nest(np.rad2deg(N1.MainTree[1]))}")

print(f"onroute1 raw (rads)  {N1.OR1[1]}")
print(f"onroute1 degrees   {np.rad2deg(N1.OR1[1])}")
print(f"onroute1  rel2nest  {rel2Nest(np.rad2deg(N1.OR1[1]))}")


print("onroute1 - maintree. rel2nest. degrees.",np.deg2rad(rel2Nest(np.rad2deg(N1.OR1[1] - N1.MainTree[1]))))
