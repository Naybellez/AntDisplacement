import pandas as pd
import ast

dir = "C:/Users/frogl/Documents/P3/R2/"

from P3_SimulationData import df_226_8c, df_226_8c_0


#*#*# 10c #*#*#

#subdir_452 = "R2_10c4l_300E_1e-4_ADAM_[452, 144]/"
#csv_452 = "10c4l_[452, 144]"
#pd.read_csv()

subdir_226 = "R2_10c4l_300E_1e-4_ADAM_[226, 72]/"
csv_226 = "10c4l_[226, 72].csv"
df_10c_226 = pd.read_csv(dir+subdir_226+csv_226)

subdir_113 = "R2_10c4l_300E_1e-4_ADAM_[113, 36]/"
csv_113 = "10c4l_[113, 36].csv"
df_10c_113 = pd.read_csv(dir+subdir_113+csv_113)

#*#*# 8c #*#*#
subdir_452 = "R2_8c3l_300E_1e-4_ADAM_[452, 144]/"
csv_452 = "8c3l_[452, 144].csv"
df_8c_452 = pd.read_csv(dir+subdir_452+csv_452)

subdir_226 = "R2_8c3l_300E_1e-4_ADAM_[226, 72]/"
csv_226 = "8c3l_[226, 72].csv"
df_8c_226 = pd.read_csv(dir+subdir_226+csv_226)

df_10c8c_226 = pd.concat([df_10c_226, df_8c_226], ignore_index=True)
df_8c_226_all = pd.concat([df_226_8c, df_226_8c_0, df_8c_226])

#*#*# 6c #*#*#
#subdir_452 = "R2_6c3l_300E_1e-4_ADAM_[452, 144]/"
#csv_452 = "6c3l_[452, 144].csv"
#df_6c_452 = pd.read_csv(dir+subdir_452+csv_452)

#*#*# 4c #*#*#
subdir_226 = "R2_4c3l_300E_1e-4_ADAM_[226, 72]/"
csv_226 = "4c3l_[226, 72].csv"
df_4c_226 = pd.read_csv(dir+subdir_226+csv_226)

#*#*# 3c #*#*#
subdir_226 = "R2_3c2l_300E_1e-4_ADAM_[226, 72]/"
csv_226 = "3c2l_[226, 72].csv"
df_3c_226 = pd.read_csv(dir+subdir_226+csv_226)

#*#*# 2c #*#*#
subdir_452 = "R2_2c2l_300E_1e-4_ADAM_[452, 144]/"
csv_452 = "2c2l_[452, 144].csv"
df_2c_452 = pd.read_csv(dir+subdir_452+csv_452)

print(list(df_2c_452))

R2_all = pd.concat([df_10c_226,df_10c_113,df_8c_452,df_8c_226,df_4c_226,df_3c_226,df_2c_452], ignore_index=True)

def print_best_sims(df, threshold):
    #df_10c8c_226["TESTAccBase"] = df_10c8c_226["TESTAccBase"].apply(lambda x: [float(i) for i in ast.literal_eval(x)])
    df["Mean_TESTAccBase"] = (df['TESTAccBase'].map(ast.literal_eval)).explode().groupby(level=0).mean()

    filtered_df = df[df['Mean_TESTAccBase'] > threshold]
    #print(list(filtered_df_10c8c_226))
    print(filtered_df[['model_name','resolution','seed','Mean_TESTAccBase']])

#print_best_sims(df_8c_226_all, 30)