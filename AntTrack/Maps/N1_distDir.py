# distance and coordinates for releases and important sites at Nest1 (Wigwam)
# Distance, Angle   for important sites
# Focus trail and trail 2 are 115 degrees apart


import numpy as np


Nest = 0, np.deg2rad(0)
MainTree = 15, np.deg2rad(136)# SE
tree2 = 15, np.deg2rad(21) # N
tree2_colour = "skyblue"
MainTree_colour = "brown"

# Below nest horiozn
# ON ROUTE 1    5M
OR1 = 5, np.deg2rad(136)
OR1T = np.deg2rad(180) # SE
OR1T2 = np.deg2rad(49) 
OR1H = 5, 180-136-183#(180-136) - 183 #
OR1_colour = "#5BC7B8"
# OFF ROUTE 1   5M
ofR1 = 5, np.deg2rad(191)
ofR1T = np.deg2rad(105)#np.deg2rad(250) # S  x,y, T
ofR1T2 = np.deg2rad(8)
ofR1H = 5, 180-191-183#(180-191)-185 #185#182
ofR1_colour = "#c75b6a"

# Above nest horizon
# ON ROUTE 2    5M
OR2 = 5, np.deg2rad(21)
OR2T  = np.deg2rad(360-53)#np.deg2rad(310)  # N
OR2T2 = np.deg2rad(180)
OR2H = 5, (180-21) + 68#360-64#68
OR2_colour = "#023E8A"

# DISTANT       37M
unfam = 37, np.deg2rad(34)
unfamT = np.deg2rad(360-21)#np.deg2rad(55) # 11
unfamT2 = np.deg2rad(10)
unfamH = 37, (180-34) + 103
unfam_colour = "#d16aff"