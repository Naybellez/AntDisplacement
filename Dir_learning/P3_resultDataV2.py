# data held on memory stick
# remember to upload to box - backup2 on its way

import pandas as pd



start_path = "E:/"
path_452 = "[452,144]/"
path_226 = "[226, 72]/"
path_113 = "[113, 36]/"
path_57 = "[57, 18]/"
path_29 = "[29, 9]/"
path_R3 = "R3/"
path_R4 = "R4/"

modelName_8c = "8c3l/"
modelName_7c = "7c3l/"
modelName_6c = "6c3l/"
modelName_4c = "4c3l/"
modelName_3c = "3c2l/"
modelName_2c = "2c2l/"




# 452
# 8c
path_8c_452A = start_path+path_452+modelName_8c+"8c3l_[452, 144]A.csv"
path_8c_452B = start_path+path_452+modelName_8c+"8c3l_[452, 144]B.csv"
path_8c_452C = start_path+path_R3+modelName_8c+"8c3l_[452, 144].csv"
df_8c_452A = pd.read_csv(path_8c_452A)
df_8c_452B = pd.read_csv(path_8c_452B)
df_8c_452C = pd.read_csv(path_8c_452C)
df_8c_452 = pd.concat([df_8c_452A,df_8c_452B,df_8c_452C], ignore_index=True)

# 7c
path_7c_452A = start_path+path_452+modelName_7c+"7c3l_[452, 144].csv"
path_7c_452C = start_path+path_R3+modelName_7c+"7c3l_[452, 144].csv"
df_7c_452A = pd.read_csv(path_7c_452A)
ImgPath_7c_452A = start_path+path_452+modelName_7c#+"R2_8c3l_300E_1e-4_ADAM_[452, 144]_11_imgNorm.jpeg"
df_7c_452C = pd.read_csv(path_7c_452C)
df_7c_452 = pd.concat([df_7c_452A, df_7c_452C], ignore_index=True)

# 6c
path_6c_452A = start_path+path_452+modelName_6c+"6c3l_[452, 144].csv"
#path_6c_452C = start_path+path_R3+modelName_6c+"6c3l_[452, 144].csv"
df_6c_452A = pd.read_csv(path_6c_452A)
#df_6c_452C = pd.read_csv(path_6c_452C)
df_6c_452 = pd.concat([df_6c_452A], ignore_index=True)

# 4c
path_4c_452A = start_path+path_452+modelName_4c+"4c3l_[452, 144].csv"
path_4c_452C = start_path+path_R3+modelName_4c+"4c3l_[452, 144].csv"
df_4c_452A = pd.read_csv(path_4c_452A)
df_4c_452C = pd.read_csv(path_4c_452C)
df_4c_452 = pd.concat([df_4c_452A, df_4c_452C], ignore_index=True)

# 3c
path_3c_452A = start_path+path_452+modelName_3c+"3c2l_[452, 144].csv"
path_3c_452C = start_path+path_R3+modelName_3c+"3c2l_[452, 144].csv"
df_3c_452A = pd.read_csv(path_3c_452A)
df_3c_452C = pd.read_csv(path_3c_452C)
df_3c_452 = pd.concat([df_3c_452A, df_3c_452C], ignore_index=True)

# 2c
path_2c_452A = start_path+path_452+modelName_2c+"2c2l_[452, 144].csv"
path_2c_452C = start_path+path_R3+modelName_2c+"2c2l_[452, 144].csv"
df_2c_452A = pd.read_csv(path_2c_452A)
df_2c_452C = pd.read_csv(path_2c_452C)
df_2c_452 = pd.concat([df_2c_452A, df_2c_452C], ignore_index=True)

# 226
# 8c
path_8c_226A = start_path+path_226+modelName_8c+"8c3l_[226, 72]A.csv"
path_8c_226B = start_path+path_226+modelName_8c+"8c3l_[226, 72]B.csv"
path_8c_226C = start_path+path_R3+modelName_8c+"8c3l_[226, 72].csv"
df_8c_226A = pd.read_csv(path_8c_226A)
df_8c_226B = pd.read_csv(path_8c_226B)
df_8c_226C = pd.read_csv(path_8c_226C)
df_8c_226 = pd.concat([df_8c_226A,df_8c_226B,df_8c_226C], ignore_index=True)

# 7c
path_7c_226A = start_path+path_226+modelName_7c+"7c3l_[226, 72].csv"
path_7c_226C = start_path+path_R3+modelName_7c+"7c3l_[226, 72].csv"
df_7c_226A = pd.read_csv(path_7c_226A)
df_7c_226C = pd.read_csv(path_7c_226C)
df_7c_226 = pd.concat([df_7c_226A, df_7c_226C], ignore_index=True)

# 6c
path_6c_226A = start_path+path_226+modelName_6c+"6c3l_[226, 72].csv"
path_6c_226C = start_path+path_R3+modelName_6c+"6c3l_[226, 72].csv"
df_6c_226A = pd.read_csv(path_6c_226A)
df_6c_226C = pd.read_csv(path_6c_226C)
df_6c_226 = pd.concat([df_6c_226A, df_6c_226C], ignore_index=True)

# 4c
path_4c_226A = start_path+path_226+modelName_4c+"4c3l_[226, 72].csv"
#path_4c_226C = start_path+path_R3+modelName_4c+"4c3l_[226, 72].csv"
df_4c_226A = pd.read_csv(path_4c_226A)
#df_4c_226C = pd.read_csv(path_4c_226C)
df_4c_226 = pd.concat([df_4c_226A], ignore_index=True)

# 3c
path_3c_226A = start_path+path_226+modelName_3c+"3c2l_[226, 72].csv"
#path_3c_226C = start_path+path_R3+modelName_3c+"3c2l_[226, 72].csv"
df_3c_226A = pd.read_csv(path_3c_226A)
#df_3c_226C = pd.read_csv(path_3c_226C)
df_3c_226 = pd.concat([df_3c_226A], ignore_index=True)

# 2c
path_2c_226A = start_path+path_226+modelName_2c+"2c2l_[226, 72].csv"
path_2c_226C = start_path+path_R3+modelName_2c+"2c2l_[226, 72].csv"
df_2c_226A = pd.read_csv(path_2c_226A)
df_2c_226C = pd.read_csv(path_2c_226C)
df_2c_226 = pd.concat([df_2c_226A, df_2c_226C], ignore_index=True)
# 113
# 8c
path_8c_113A = start_path+path_113+modelName_8c+"8c3l_[113, 36].csv"
path_8c_113C = start_path+path_R3+modelName_8c+"8c3l_[113, 36].csv"
path_8c_113D = start_path+path_R4+"8c3l_[113, 36].csv"
df_8c_113A = pd.read_csv(path_8c_113A)
df_8c_113C = pd.read_csv(path_8c_113C)
df_8c_113D = pd.read_csv(path_8c_113D)
df_8c_113 = pd.concat([df_8c_113A,df_8c_113C,df_8c_113D], ignore_index=True)

#7c
path_7c_113A = start_path+path_113+modelName_7c+"7c3l_[113, 36].csv"
path_7c_113C = start_path+path_R3+modelName_7c+"7c3l_[113, 36].csv"
df_7c_113A = pd.read_csv(path_7c_113A)
df_7c_113C = pd.read_csv(path_7c_113C)
df_7c_113 = pd.concat([df_7c_113A, df_7c_113C], ignore_index=True)

# 6c
path_6c_113A = start_path+path_113+modelName_6c+"6c3l_[113, 36].csv"
path_6c_113C = start_path+path_R3+modelName_6c+"6c3l_[113, 36].csv"
df_6c_113A = pd.read_csv(path_6c_113A)
df_6c_113C = pd.read_csv(path_6c_113C)
df_6c_113 = pd.concat([df_6c_113A, df_6c_113C], ignore_index=True)

# 4c
path_4c_113A = start_path+path_113+modelName_4c+"4c3l_[113, 36].csv"
path_4c_113C = start_path+path_R3+modelName_4c+"4c3l_[113, 36].csv"
df_4c_113A = pd.read_csv(path_4c_113A)
df_4c_113C = pd.read_csv(path_4c_113C)
df_4c_113 = pd.concat([df_4c_113A, df_4c_113C], ignore_index=True)

# 3c
path_3c_113A = start_path+path_113+modelName_3c+"3c2l_[113, 36].csv"
path_3c_113C = start_path+path_R3+modelName_3c+"3c2l_[113, 36].csv"
df_3c_113A = pd.read_csv(path_3c_113A)
df_3c_113C = pd.read_csv(path_3c_113C)
df_3c_113 = pd.concat([df_3c_113A, df_3c_113C], ignore_index=True)


# 2c
path_2c_113A = start_path+path_113+modelName_2c+"2c2l_[113, 36].csv"
path_2c_113C = start_path+path_R3+modelName_2c+"2c2l_[113, 36].csv"
df_2c_113A = pd.read_csv(path_2c_113A)
df_2c_113C = pd.read_csv(path_2c_113C)
df_2c_113 = pd.concat([df_2c_113A, df_2c_113C], ignore_index=True)

# 57
# 8c
path_8c_57A = start_path+path_57+modelName_8c+"8c3l_[57, 18].csv"
path_8c_57C = start_path+path_R3+modelName_8c+"8c3l_[57, 18].csv"
df_8c_57A = pd.read_csv(path_8c_57A)
df_8c_57C = pd.read_csv(path_8c_57C)
df_8c_57 = pd.concat([df_8c_57A, df_8c_57C], ignore_index=True)

# 7c
path_7c_57A = start_path+path_57+modelName_7c+"7c3l_[57, 18].csv"
#path_7c_57C = start_path+path_R3+modelName_7c+"7c3l_[57, 18].csv"
df_7c_57A = pd.read_csv(path_7c_57A)
#df_7c_57C = pd.read_csv(path_7c_57C)
df_7c_57 = pd.concat([df_7c_57A], ignore_index=True)

# 6c
path_6c_57A = start_path+path_57+modelName_6c+"6c3l_[57, 18].csv"
path_6c_57C = start_path+path_R3+modelName_6c+"6c3l_[57, 18].csv"
df_6c_57A = pd.read_csv(path_6c_57A)
df_6c_57C = pd.read_csv(path_6c_57C)
df_6c_57 = pd.concat([df_6c_57A, df_6c_57C], ignore_index=True)

# 4c
path_4c_57A = start_path+path_57+modelName_4c+"4c3l_[57, 18].csv"
path_4c_57C = start_path+path_R3+modelName_4c+"4c3l_[57, 18].csv"
df_4c_57A = pd.read_csv(path_4c_57A)
df_4c_57C = pd.read_csv(path_4c_57C)
df_4c_57 = pd.concat([df_4c_57A, df_4c_57C], ignore_index=True)

# 3c
path_3c_57A = start_path+path_57+modelName_3c+"3c2l_[57, 18].csv"
path_3c_57C = start_path+path_R3+modelName_3c+"3c2l_[57, 18].csv"
df_3c_57A = pd.read_csv(path_3c_57A)
df_3c_57C = pd.read_csv(path_3c_57C)
df_3c_57 = pd.concat([df_3c_57A, df_3c_57C], ignore_index=True)

# 2c
path_2c_57A = start_path+path_57+modelName_2c+"2c2l_[57, 18].csv"
path_2c_57C = start_path+path_R3+modelName_2c+"2c2l_[57, 18].csv"
df_2c_57A = pd.read_csv(path_2c_57A)
df_2c_57C = pd.read_csv(path_2c_57C)
df_2c_57 = pd.concat([df_2c_57A, df_2c_57C], ignore_index=True)

# 29
# 8c
path_8c_29A = start_path+path_29+modelName_8c+"8c3l_[29, 9].csv"
path_8c_29C = start_path+path_R3+modelName_8c+"8c3l_[29, 9].csv"
df_8c_29A = pd.read_csv(path_8c_29A)
df_8c_29C = pd.read_csv(path_8c_29C)
df_8c_29 = pd.concat([df_8c_29A, df_8c_29C], ignore_index=True)

# 7c
path_7c_29A = start_path+path_29+modelName_7c+"7c3l_[29, 9].csv"
path_7c_29C = start_path+path_R3+modelName_7c+"7c3l_[29, 9].csv"
df_7c_29A = pd.read_csv(path_7c_29A)
df_7c_29C = pd.read_csv(path_7c_29C)
df_7c_29 = pd.concat([df_7c_29A, df_7c_29C], ignore_index=True)

# 6c
path_6c_29A = start_path+path_29+modelName_6c+"6c3l_[29, 9].csv"
path_6c_29C = start_path+path_R3+modelName_6c+"6c3l_[29, 9].csv"
df_6c_29A = pd.read_csv(path_6c_29A)
df_6c_29C = pd.read_csv(path_6c_29C)
df_6c_29 = pd.concat([df_6c_29A, df_6c_29C], ignore_index=True)

# 4c
path_4c_29A = start_path+path_29+modelName_4c+"4c3l_[29, 9].csv"
path_4c_29C = start_path+path_R3+modelName_4c+"4c3l_[29, 9].csv"
df_4c_29A = pd.read_csv(path_4c_29A)
df_4c_29C = pd.read_csv(path_4c_29C)
df_4c_29 = pd.concat([df_4c_29A, df_4c_29C], ignore_index=True)

# 3c
path_3c_29A = start_path+path_29+modelName_3c+"3c2l_[29, 9].csv"
path_3c_29C = start_path+path_R3+modelName_3c+"3c2l_[29, 9].csv"
df_3c_29A = pd.read_csv(path_3c_29A)
df_3c_29C = pd.read_csv(path_3c_29C)
df_3c_29 = pd.concat([df_3c_29A, df_3c_29C], ignore_index=True)

# 2c
path_2c_29A = start_path+path_29+modelName_2c+"2c2l_[29, 9].csv"
path_2c_29C = start_path+path_R3+modelName_2c+"2c2l_[29, 9].csv"
df_2c_29A = pd.read_csv(path_2c_29A)
df_2c_29C = pd.read_csv(path_2c_29C)
df_2c_29 = pd.concat([df_2c_29A, df_2c_29C], ignore_index=True)

df_p3_resultsV2 = pd.concat([df_8c_452,df_7c_452,df_6c_452,df_4c_452,df_3c_452,df_2c_452,df_8c_226,df_7c_226,df_6c_226,
                             df_4c_226,df_3c_226,df_2c_226,df_8c_113,df_7c_113,df_6c_113,df_4c_113,df_3c_113,df_2c_113,
                             df_8c_57,df_7c_57,df_6c_57,df_4c_57,df_3c_57,df_2c_57,df_8c_29,df_7c_29,df_6c_29,df_4c_29,
                             df_3c_29,df_2c_29], ignore_index=True)