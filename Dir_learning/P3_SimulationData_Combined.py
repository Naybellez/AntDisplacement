import pandas as pd

from P3_SimulationData import df_all, all_10c, all_8c, all_7c, all_6c, all_4c, all_3c, all_2c
from P3_R2_SimulationData import df_10c8c_226, R2_all
from P3_R3_SimulationData import R3_all


df_all_all_everything = pd.concat([df_all, R2_all, R3_all], ignore_index=True)
#print(list(df_all_all_everything))
#print(df_all_all_everything['t_labels'])