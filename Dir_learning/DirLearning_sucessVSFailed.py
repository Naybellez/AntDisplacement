# Dir learning number of sucessful and failed sims

import pandas as pd
import os
import numpy as np
import ast

allPath = "C:/Users/frogl/OneDrive - University of Sussex\OD_Sussex/phd/DirLearning/"
path452 = "[452, 144]/"
path226 = "[226, 72]/"
path113 = "[113, 36]/"
path57 = "[57, 18]/"
path29 = "[29, 9]/"
path15 = "[15, 5]/"
path8 = "[8, 3]/"

modelname2c = "2c2l/"
modelname3c = "3c2l/"
modelname4c = "4c3l/"
modelname6c = "6c3l/"
modelname7c = "7c3l/"
modelname8c = "8c3l/"
modelname10c = "10c4l/"

resultsfile = "Results.csv"

#print(modelname10c[:-1])
#print(path113[:-1])

modelname =  modelname2c
df_2c_452 = pd.read_csv(allPath+path452+modelname+resultsfile)
# ['preds', 'labs']

df_2c_226 = pd.read_csv(allPath+path226+modelname+resultsfile) # ['preds', 'labs']
df_2c_113 = pd.read_csv(allPath+path113+modelname+resultsfile) # ['preds', 'labs']
df_2c_57 = pd.read_csv(allPath+path57+modelname+resultsfile) # ['preds', 'labs']
df_2c_29 = pd.read_csv(allPath+path29+modelname+resultsfile) # ['preds', 'labs']
df_2c_15 = pd.read_csv(allPath+path15+modelname+resultsfile) # ['preds', 'labs']
df_2c_8 = pd.read_csv(allPath+path8+modelname+resultsfile) # ['preds', 'labs']

#print("first half read")
df_2c_452b = pd.read_csv(allPath+path452+modelname+str(modelname[:-1])+"_"+str(path452[:-1])+".csv")
df_2c_452b['TESTAccBase'] = df_2c_452b['TESTAccBase'].apply(ast.literal_eval)
"""
33.203125
29.296875
20.182291666666668
31.119791666666668
33.463541666666664
34.765625
"""

#df_2c_226b = pd.read_csv(allPath+path226+modelname+str(modelname[:-1])+"_"+str(path226[:-1])+".csv")
#df_2c_113b = pd.read_csv(allPath+path113+modelname+modelname[:-1]+"_"+path113[:-1]+".csv")
df_2c_57b = pd.read_csv(allPath+path57+modelname+modelname[:-1]+"_"+path57[:-1]+".csv")
df_2c_57b['TESTAccBase'] = df_2c_57b['TESTAccBase'].apply(ast.literal_eval)
"""
41.927083333333336
45.703125
37.239583333333336
43.229166666666664
44.921875
40.625
"""
df_2c_29b = pd.read_csv(allPath+path29+modelname+modelname[:-1]+"_"+path29[:-1]+".csv")
df_2c_29b['TESTAccBase'] = df_2c_29b['TESTAccBase'].apply(ast.literal_eval)
"""
30.729166666666668
27.994791666666668
28.645833333333332
36.848958333333336
32.161458333333336
30.338541666666668
"""

#df_2c_15b = pd.read_csv(allPath+path15+modelname+modelname[:-1]+"_"+path15[:-1]+".csv")
#df_2c_8b = pd.read_csv(allPath+path8+modelname+modelname[:-1]+"_"+path8[:-1]+".csv")

##################################################

modelname =  modelname3c
df_3c_452 = pd.read_csv(allPath+path452+modelname+resultsfile)
df_3c_226 = pd.read_csv(allPath+path226+modelname+resultsfile)
df_3c_113 = pd.read_csv(allPath+path113+modelname+resultsfile)
df_3c_57 = pd.read_csv(allPath+path57+modelname+resultsfile)
df_3c_29 = pd.read_csv(allPath+path29+modelname+resultsfile)
df_3c_15 = pd.read_csv(allPath+path15+modelname+resultsfile)
df_3c_8 = pd.read_csv(allPath+path8+modelname+resultsfile)

df_3c_452b = pd.read_csv(allPath+path452+modelname+str(modelname[:-1])+"_"+str(path452[:-1])+".csv")
df_3c_452b['TESTAccBase'] = df_3c_452b['TESTAccBase'].apply(ast.literal_eval)
"""
40.625
42.708333333333336
52.213541666666664
53.515625
42.1875
41.796875
"""

df_3c_226b = pd.read_csv(allPath+path226+modelname+str(modelname[:-1])+"_"+str(path226[:-1])+".csv")
df_3c_226b['TESTAccBase'] = df_3c_226b['TESTAccBase'].apply(ast.literal_eval)
"""
46.484375
46.223958333333336
51.692708333333336
52.994791666666664
52.864583333333336
47.265625
"""

df_3c_113b = pd.read_csv(allPath+path113+modelname+modelname[:-1]+"_"+path113[:-1]+".csv")
df_3c_113b['TESTAccBase'] = df_3c_113b['TESTAccBase'].apply(ast.literal_eval)

"""
47.395833333333336
45.572916666666664
55.729166666666664
56.380208333333336
56.119791666666664
46.744791666666664
"""

df_3c_57b = pd.read_csv(allPath+path57+modelname+modelname[:-1]+"_"+path57[:-1]+".csv")
df_3c_57b['TESTAccBase'] = df_3c_57b['TESTAccBase'].apply(ast.literal_eval)
"""
53.125
52.604166666666664
53.645833333333336
51.953125
48.046875
52.864583333333336
"""



df_3c_29b = pd.read_csv(allPath+path29+modelname+modelname[:-1]+"_"+path29[:-1]+".csv")
df_3c_29b['TESTAccBase'] = df_3c_29b['TESTAccBase'].apply(ast.literal_eval)
"""
40.885416666666664
40.234375
41.276041666666664
38.541666666666664
41.536458333333336
42.578125
"""

#df_3c_15b = pd.read_csv(allPath+path15+modelname+modelname[:-1]+"_"+path15[:-1]+".csv")
#df_3c_8b = pd.read_csv(allPath+path8+modelname+modelname[:-1]+"_"+path8[:-1]+".csv")


##################################################

modelname =  modelname4c
df_4c_452 = pd.read_csv(allPath+path452+modelname+resultsfile)
df_4c_226 = pd.read_csv(allPath+path226+modelname+resultsfile)
df_4c_113 = pd.read_csv(allPath+path113+modelname+resultsfile)
df_4c_57 = pd.read_csv(allPath+path57+modelname+resultsfile)
df_4c_29 = pd.read_csv(allPath+path29+modelname+resultsfile)
#df_4c_15 = pd.read_csv(allPath+path15+modelname+resultsfile)
#df_4c_8 = pd.read_csv(allPath+path8+modelname+resultsfile)

df_4c_452b = pd.read_csv(allPath+path452+modelname+str(modelname[:-1])+"_"+str(path452[:-1])+".csv")
df_4c_452b['TESTAccBase'] = df_4c_452b['TESTAccBase'].apply(ast.literal_eval)
"""
56.25
57.03125
53.90625
61.588541666666664
56.510416666666664
52.213541666666664
"""

df_4c_226b = pd.read_csv(allPath+path226+modelname+str(modelname[:-1])+"_"+str(path226[:-1])+".csv")
df_4c_226b['TESTAccBase'] = df_4c_226b['TESTAccBase'].apply(ast.literal_eval)
"""
58.723958333333336
62.369791666666664
54.296875
56.510416666666664
52.083333333333336
64.32291666666667
"""

df_4c_113b = pd.read_csv(allPath+path113+modelname+modelname[:-1]+"_"+path113[:-1]+".csv")
df_4c_113b['TESTAccBase'] = df_4c_113b['TESTAccBase'].apply(ast.literal_eval)
"""
62.5
65.49479166666667
63.28125
64.0625
59.375
62.369791666666664
"""

df_4c_57b = pd.read_csv(allPath+path57+modelname+modelname[:-1]+"_"+path57[:-1]+".csv")
df_4c_57b['TESTAccBase'] = df_4c_57b['TESTAccBase'].apply(ast.literal_eval)
"""
61.458333333333336
63.541666666666664
58.59375
59.895833333333336
59.765625
61.979166666666664
"""

df_4c_29b = pd.read_csv(allPath+path29+modelname+modelname[:-1]+"_"+path29[:-1]+".csv")
df_4c_29b['TESTAccBase'] = df_4c_29b['TESTAccBase'].apply(ast.literal_eval)
"""
46.614583333333336
45.052083333333336
46.354166666666664
44.401041666666664
45.703125
42.96875
"""
#df_4c_15b = pd.read_csv(allPath+path15+modelname+modelname[:-1]+"_"+path15[:-1]+".csv")
#df_4c_8b = pd.read_csv(allPath+path8+modelname+modelname[:-1]+"_"+path8[:-1]+".csv")

##################################################

modelname =  modelname6c
df_6c_452 = pd.read_csv(allPath+path452+modelname+resultsfile)
df_6c_226 = pd.read_csv(allPath+path226+modelname+resultsfile)
df_6c_113 = pd.read_csv(allPath+path113+modelname+resultsfile)
df_6c_57 = pd.read_csv(allPath+path57+modelname+resultsfile)
df_6c_29 = pd.read_csv(allPath+path29+modelname+resultsfile)
df_6c_15 = pd.read_csv(allPath+path15+modelname+resultsfile)
df_6c_8 = pd.read_csv(allPath+path8+modelname+resultsfile)

#df_6c_452b = pd.read_csv(allPath+path452+modelname+str(modelname[:-1])+"_"+str(path452[:-1])+".csv")
#df_6c_226b = pd.read_csv(allPath+path226+modelname+str(modelname[:-1])+"_"+str(path226[:-1])+".csv")
df_6c_113b = pd.read_csv(allPath+path113+modelname+modelname[:-1]+"_"+path113[:-1]+".csv")
df_6c_113b['TESTAccBase'] = df_6c_113b['TESTAccBase'].apply(ast.literal_eval)
"""
76.43229166666667
76.04166666666667
76.43229166666667
75.78125
73.30729166666667
72.78645833333333
"""

df_6c_57b = pd.read_csv(allPath+path57+modelname+modelname[:-1]+"_"+path57[:-1]+".csv")
df_6c_57b['TESTAccBase'] = df_6c_57b['TESTAccBase'].apply(ast.literal_eval)
"""
68.75
70.05208333333333
68.359375
67.05729166666667
66.015625
69.40104166666667
"""

df_6c_29b = pd.read_csv(allPath+path29+modelname+modelname[:-1]+"_"+path29[:-1]+".csv")
df_6c_29b['TESTAccBase'] = df_6c_29b['TESTAccBase'].apply(ast.literal_eval)
"""
64.32291666666667
61.979166666666664
59.635416666666664
62.239583333333336
62.760416666666664
60.546875
"""

#df_6c_15b = pd.read_csv(allPath+path15+modelname+modelname[:-1]+"_"+path15[:-1]+".csv")
#df_6c_8b = pd.read_csv(allPath+path8+modelname+modelname[:-1]+"_"+path8[:-1]+".csv")

##################################################
modelname =  modelname7c
df_7c_452 = pd.read_csv(allPath+path452+modelname+resultsfile)
df_7c_226 = pd.read_csv(allPath+path226+modelname+resultsfile)
df_7c_113 = pd.read_csv(allPath+path113+modelname+resultsfile)
df_7c_57 = pd.read_csv(allPath+path57+modelname+resultsfile)
df_7c_29 = pd.read_csv(allPath+path29+modelname+resultsfile)
#df_7c_15 = pd.read_csv(allPath+path15+modelname+resultsfile)
#df_7c_8 = pd.read_csv(allPath+path8+modelname+resultsfile)


df_7c_452b = pd.read_csv(allPath+path452+modelname+str(modelname[:-1])+"_"+str(path452[:-1])+".csv")
df_7c_452b['TESTAccBase'] = df_7c_452b['TESTAccBase'].apply(ast.literal_eval)
"""
69.27083333333333
43.489583333333336
68.61979166666667
70.57291666666667
69.01041666666667
71.484375
"""


df_7c_226b = pd.read_csv(allPath+path226+modelname+str(modelname[:-1])+"_"+str(path226[:-1])+".csv")
df_7c_226b['TESTAccBase'] = df_7c_226b['TESTAccBase'].apply(ast.literal_eval)
"""
76.5625
76.04166666666667
77.34375
74.73958333333333
72.78645833333333
76.171875
"""


df_7c_113b = pd.read_csv(allPath+path113+modelname+modelname[:-1]+"_"+path113[:-1]+".csv")
df_7c_113b['TESTAccBase'] = df_7c_113b['TESTAccBase'].apply(ast.literal_eval)
"""
77.47395833333333
72.52604166666667
17.057291666666668
75.390625
77.34375
73.828125
"""


df_7c_57b = pd.read_csv(allPath+path57+modelname+modelname[:-1]+"_"+path57[:-1]+".csv")
df_7c_57b['TESTAccBase'] = df_7c_57b['TESTAccBase'].apply(ast.literal_eval)
"""
65.625
70.05208333333333
66.66666666666667
65.75520833333333
68.09895833333333
69.140625
"""

df_7c_29b = pd.read_csv(allPath+path29+modelname+modelname[:-1]+"_"+path29[:-1]+".csv")
df_7c_29b['TESTAccBase'] = df_7c_29b['TESTAccBase'].apply(ast.literal_eval)
"""
21.614583333333332
20.703125
19.921875
23.177083333333332
19.401041666666668
19.010416666666668
"""

#df_7c_15b = pd.read_csv(allPath+path15+modelname+modelname[:-1]+"_"+path15[:-1]+".csv")
#df_7c_8b = pd.read_csv(allPath+path8+modelname+modelname[:-1]+"_"+path8[:-1]+".csv")

##################################################
modelname =  modelname8c
df_8c_452 = pd.read_csv(allPath+path452+modelname+resultsfile)
df_8c_226 = pd.read_csv(allPath+path226+modelname+resultsfile)
df_8c_113 = pd.read_csv(allPath+path113+modelname+resultsfile)
df_8c_57 = pd.read_csv(allPath+path57+modelname+resultsfile)
df_8c_29 = pd.read_csv(allPath+path29+modelname+resultsfile)
df_8c_15 = pd.read_csv(allPath+path15+modelname+resultsfile)
df_8c_8 = pd.read_csv(allPath+path8+modelname+resultsfile)

df_8c_452b = pd.read_csv(allPath+path452+modelname+str(modelname[:-1])+"_"+str(path452[:-1])+".csv")
df_8c_452b['TESTAccBase'] = df_8c_452b['TESTAccBase'].apply(ast.literal_eval)
"""
63.151041666666664
20.963541666666668
23.697916666666668
20.052083333333332
21.354166666666668
45.182291666666664
"""


df_8c_226b = pd.read_csv(allPath+path226+modelname+str(modelname[:-1])+"_"+str(path226[:-1])+".csv")
df_8c_226b['TESTAccBase'] = df_8c_226b['TESTAccBase'].apply(ast.literal_eval)
"""
17.708333333333332
18.880208333333332
18.880208333333332
70.83333333333333
20.572916666666668
73.69791666666667
"""


df_8c_113b = pd.read_csv(allPath+path113+modelname+modelname[:-1]+"_"+path113[:-1]+".csv")
df_8c_113b['TESTAccBase'] = df_8c_113b['TESTAccBase'].apply(ast.literal_eval)
"""
17.838541666666668
18.098958333333332
17.838541666666668
18.619791666666668
22.395833333333332
19.401041666666668
"""


df_8c_57b = pd.read_csv(allPath+path57+modelname+modelname[:-1]+"_"+path57[:-1]+".csv")
df_8c_57b['TESTAccBase'] = df_8c_57b['TESTAccBase'].apply(ast.literal_eval)
"""
65.234375
65.75520833333333
69.01041666666667
64.32291666666667
67.31770833333333
64.0625
61.328125
61.458333333333336
66.92708333333333
40.104166666666664
70.3125
65.625
"""


df_8c_29b = pd.read_csv(allPath+path29+modelname+modelname[:-1]+"_"+path29[:-1]+".csv")
df_8c_29b['TESTAccBase'] = df_8c_29b['TESTAccBase'].apply(ast.literal_eval)
"""
18.229166666666668
19.140625
20.3125
20.3125
20.052083333333332
18.880208333333332
"""


df_8c_15b = pd.read_csv(allPath+path15+modelname+modelname[:-1]+"_"+path15[:-1]+".csv")
df_8c_15b['TESTAccBase'] = df_8c_15b['TESTAccBase'].apply(ast.literal_eval)
"""
18.880208333333332
18.359375
15.885416666666666
20.3125
20.572916666666668
19.53125
"""

#df_8c_8b = pd.read_csv(allPath+path8+modelname+modelname[:-1]+"_"+path8[:-1]+".csv")

##################################################
modelname =  modelname10c
df_10c_452 = pd.read_csv(allPath+path452+modelname+resultsfile)
df_10c_226 = pd.read_csv(allPath+path226+modelname+resultsfile)
df_10c_113 = pd.read_csv(allPath+path113+modelname+resultsfile)
df_10c_57 = pd.read_csv(allPath+path57+modelname+resultsfile)
df_10c_29 = pd.read_csv(allPath+path29+modelname+resultsfile)
df_10c_15 = pd.read_csv(allPath+path15+modelname+resultsfile)
df_10c_8 = pd.read_csv(allPath+path8+modelname+resultsfile)

halfRange = 22


#print(list(df_8c_57b))

