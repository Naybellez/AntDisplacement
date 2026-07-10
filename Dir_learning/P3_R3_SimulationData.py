import pandas as pd
import ast

dir = "C:/Users/frogl/Documents/P3/R3/"

subdir_10c = "10c4l/R3_10c4l_300E_1e-4_ADAM_R3/"
t_452 = "10c4l_[452, 144].csv"
t_226 = "10c4l_[226, 72].csv"
t_113 = "10c4l_[113, 36].csv"
t_57 = "10c4l_[57, 18].csv"
t_29 = "10c4l_[29, 9].csv"
t_15 = "10c4l_[15, 5].csv"
t_8 = "10c4l_[8, 3].csv"
df_10c_452 = pd.read_csv(dir+subdir_10c+t_452)
df_10c_226 = pd.read_csv(dir+subdir_10c+t_226)
df_10c_113 = pd.read_csv(dir+subdir_10c+t_113)
df_10c_57 = pd.read_csv(dir+subdir_10c+t_57)
df_10c_29 = pd.read_csv(dir+subdir_10c+t_29)
df_10c_15 = pd.read_csv(dir+subdir_10c+t_15)
df_10c_8 = pd.read_csv(dir+subdir_10c+t_8)

R3_all_10c = pd.concat([df_10c_452,df_10c_226,df_10c_113,df_10c_57,df_10c_29,df_10c_15,df_10c_8], ignore_index=True)


subdir_8c = "8c3l/R3_8c3l_300E_1e-4_ADAM_R3/"
t_452 = "8c3l_[452, 144].csv"
t_226 = "8c3l_[226, 72].csv"
t_113 = "8c3l_[113, 36].csv"
t_113B = "8c3l_[113, 36]B.csv"
t_113C = "8c3l_[113, 36]C.csv"
t_57 = "8c3l_[57, 18].csv"
t_29 = "8c3l_[29, 9].csv"
t_15 = "8c3l_[15, 5].csv"
t_8 = "8c3l_[8, 3].csv"
df_8c_452 = pd.read_csv(dir+subdir_8c+t_452)
df_8c_226 = pd.read_csv(dir+subdir_8c+t_226)
df_8c_113 = pd.read_csv(dir+subdir_8c+t_113)
df_8c_113B = pd.read_csv(dir+subdir_8c+t_113B)
df_8c_113C = pd.read_csv(dir+subdir_8c+t_113C)
df_8c_57 = pd.read_csv(dir+subdir_8c+t_57)
df_8c_29 = pd.read_csv(dir+subdir_8c+t_29)
df_8c_15 = pd.read_csv(dir+subdir_8c+t_15)
df_8c_8 = pd.read_csv(dir+subdir_8c+t_8)

R3_all_8c = pd.concat([df_8c_452,df_8c_226,df_8c_113,df_8c_113B,df_8c_113C,df_8c_57,df_8c_29,df_8c_15,df_8c_8], ignore_index=True)

subdir_7c = "7c3l/R3_7c3l_300E_1e-4_ADAM_R3/"
t_452 = "7c3l_[452, 144].csv"
t_226 = "7c3l_[226, 72].csv"
t_113 = "7c3l_[113, 36].csv"
#t_57 = "7c3l_[57, 18].csv"
t_29 = "7c3l_[29, 9].csv"
t_29B = "7c3l_[29, 9]_B.csv"
t_15 = "7c3l_[15, 5].csv"
t_8 = "7c3l_[8, 3].csv"
df_7c_452 = pd.read_csv(dir+subdir_7c+t_452)
df_7c_226 = pd.read_csv(dir+subdir_7c+t_226)
df_7c_113 = pd.read_csv(dir+subdir_7c+t_113)
#df_7c_57 = pd.read_csv(dir+subdir_7c+t_57)
df_7c_29 = pd.read_csv(dir+subdir_7c+t_29)
df_7c_29B = pd.read_csv(dir+subdir_7c+t_29B)
df_7c_15 = pd.read_csv(dir+subdir_7c+t_15)
df_7c_8 = pd.read_csv(dir+subdir_7c+t_8)

R3_all_7c = pd.concat([df_7c_452,df_7c_226,df_7c_113,df_7c_29,df_7c_29B,df_7c_15,df_7c_8], ignore_index=True)


subdir_6c = "6c3l/R3_6c3l_300E_1e-4_ADAM_R3/"
#t_452 = "6c3l_[452, 144].csv"
t_226 = "6c3l_[226, 72].csv"
t_113 = "6c3l_[113, 36].csv"
t_57 = "6c3l_[57, 18].csv"
t_29 = "6c3l_[29, 9].csv"
t_15 = "6c3l_[15, 5].csv"
t_8 = "6c3l_[8, 3].csv"
#df_6c_452 = pd.read_csv(dir+subdir_6c+t_452)
df_6c_226 = pd.read_csv(dir+subdir_6c+t_226)
df_6c_113 = pd.read_csv(dir+subdir_6c+t_113)
df_6c_57 = pd.read_csv(dir+subdir_6c+t_57)
df_6c_29 = pd.read_csv(dir+subdir_6c+t_29)
df_6c_15 = pd.read_csv(dir+subdir_6c+t_15)
df_6c_8 = pd.read_csv(dir+subdir_6c+t_8)

R3_all_6c = pd.concat([df_6c_226,df_6c_113,df_6c_57,df_6c_29,df_6c_15,df_6c_8], ignore_index=True)

subdir_4c = "4c3l/R3_4c3l_300E_1e-4_ADAM_R3/"
t_452 = "4c3l_[452, 144].csv"
#t_226 = "4c3l_[226, 72].csv"
t_113 = "4c3l_[113, 36].csv"
t_57 = "4c3l_[57, 18].csv"
t_29 = "4c3l_[29, 9].csv"
t_15 = "4c3l_[15, 5].csv"
t_8 = "4c3l_[8, 3].csv"
df_4c_452 = pd.read_csv(dir+subdir_4c+t_452)
#df_4c_226 = pd.read_csv(dir+subdir_4c+t_226)
df_4c_113 = pd.read_csv(dir+subdir_4c+t_113)
df_4c_57 = pd.read_csv(dir+subdir_4c+t_57)
df_4c_29 = pd.read_csv(dir+subdir_4c+t_29)
df_4c_15 = pd.read_csv(dir+subdir_4c+t_15)
df_4c_8 = pd.read_csv(dir+subdir_4c+t_8)

R3_all_4c = pd.concat([df_4c_452,df_4c_113,df_4c_57,df_4c_29,df_4c_15,df_4c_8], ignore_index=True)

subdir_3c = "3c2l/R3_3c2l_300E_1e-4_ADAM_R3/"
t_452 = "3c2l_[452, 144].csv"
#t_226 = "3c2l_[226, 72].csv"
t_113 = "3c2l_[113, 36].csv"
t_57 = "3c2l_[57, 18].csv"
t_29 = "3c2l_[29, 9].csv"
t_15 = "3c2l_[15, 5].csv"
t_8 = "3c2l_[8, 3].csv"
df_3c_452 = pd.read_csv(dir+subdir_3c+t_452)
#df_3c_226 = pd.read_csv(dir+subdir_3c+t_226)
df_3c_113 = pd.read_csv(dir+subdir_3c+t_113)
df_3c_57 = pd.read_csv(dir+subdir_3c+t_57)
df_3c_29 = pd.read_csv(dir+subdir_3c+t_29)
df_3c_15 = pd.read_csv(dir+subdir_3c+t_15)
df_3c_8 = pd.read_csv(dir+subdir_3c+t_8)

R3_all_3c = pd.concat([df_3c_452,df_3c_113,df_3c_57,df_3c_29,df_3c_15,df_3c_8], ignore_index=True)

subdir_2c = "2c2l/R3_2c2l_300E_1e-4_ADAM_R3/"
t_452 = "2c2l_[452, 144].csv"
t_226 = "2c2l_[226, 72].csv"
t_113 = "2c2l_[113, 36].csv"
t_57 = "2c2l_[57, 18].csv"
t_29 = "2c2l_[29, 9].csv"
t_15 = "2c2l_[15, 5].csv"
t_8 = "2c2l_[8, 3].csv"
df_2c_452 = pd.read_csv(dir+subdir_2c+t_452)
df_2c_226 = pd.read_csv(dir+subdir_2c+t_226)
df_2c_113 = pd.read_csv(dir+subdir_2c+t_113)
df_2c_57 = pd.read_csv(dir+subdir_2c+t_57)
df_2c_29 = pd.read_csv(dir+subdir_2c+t_29)
df_2c_15 = pd.read_csv(dir+subdir_2c+t_15)
df_2c_8 = pd.read_csv(dir+subdir_2c+t_8)

R3_all_2c = pd.concat([df_2c_452,df_2c_226,df_2c_113,df_2c_57,df_2c_29,df_2c_15,df_2c_8], ignore_index=True)

R3_all = pd.concat([R3_all_10c, R3_all_8c, R3_all_7c, R3_all_6c, R3_all_4c, R3_all_3c, R3_all_2c], ignore_index=True)

