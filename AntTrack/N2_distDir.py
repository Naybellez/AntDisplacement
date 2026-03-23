# distance and coordinates for releases and important sites at Nest2 (NewNest)
# Distance, Angle   for important sites

import numpy as np

Nest = 0, np.deg2rad(0)
MainTree = 14.25, np.deg2rad(324) # NW
MainTree_colour = "brown"

# ON ROUTE 1B   3.25M
OR1B = 3.25, np.deg2rad(308)
OR1BT = np.deg2rad(157) #202 157
OR1BH =  180-308+170 #170
OR1B_colour = "#aaf8ee"
# ON ROUTE 1    5M      
OR1 = 5, np.deg2rad(308)
OR1T = np.deg2rad(202) # 202 153
OR1H = 180-308+210#210
OR1_colour = "#5BC7B8" #"#3d8ed2"#5BC7B8"
# ON ROUTE 1C   11M
OR1C = 11, np.deg2rad(308)
OR1CT = np.deg2rad(233) # 233 123
OR1C_colour = "#1b4f48"#369f91"
ORCH = 180-308+131
# OFF ROUTE 1   5M
ofR1 = 5, np.deg2rad(357) # N   
ofR1T = np.deg2rad(132) # 132
ofR1H = 180-357+186 #186 131
ofR1_colour = "#c75b6a" #"#3d6ac6"
# ON ROUTE 2    5M
OR2 = 5, np.deg2rad(166) # S
OR2T = np.deg2rad(344) # 344 15
OR2_colour= "#023E8A"
# DISTANT 1     32.6M
unfam1 = 32.6, np.deg2rad(275)# W
unfam1T = np.deg2rad(360-333)#np.deg2rad(333) # 205 # purple 360-27 = 333
unfam1H = 180-275 +122 #122
unfam1_colour= "#e8b4ff"
# DISTANT 2     27M
unfam2 = 37, np.deg2rad(52)
unfam2T = np.deg2rad(27) # 154 # yellow
unfam2_colour = "#bb44f0"
unfam2H = 180-52 + 259
# DISTANT 3     40M
unfam3 = 40, np.deg2rad(46)
unfam3T = np.deg2rad(20) # 20 # orange 340
unfam3_colour = "#532a66"
unfam3H = 180-46 + 178