import pandas as pd


dir_path = "C:/Users/frogl/Documents/P3/DirLrnTests/"


IMAGE_path = dir_path+"R1_3c2l_transfer_TEST_0_imgNorm.jpeg"


dir_452 = "[452, 144]/"
dir_226 = "[226, 72]/"
dir_113 =  "[113, 36]/"
dir_57 = "[57, 18]/"
dir_29 = "[29, 9]/"

mod_folder_2c2l = "2c2l/"
mod_folder_3c2l = "3c2l/"
mod_folder_4c3l = "4c3l/"
mod_folder_6c3l = "6c3l/"
mod_folder_7c3l = "7c3l/"
mod_folder_8c3l = "8c3l/"

results_file = "Results.csv"

# 2c
df_2c_452 = pd.read_csv(dir_path+dir_452+mod_folder_2c2l+results_file)
df_2c_452['resolution'] = "[452, 144]"
df_2c_226 = pd.read_csv(dir_path+dir_226+mod_folder_2c2l+results_file)
df_2c_226['resolution'] = "[226, 72]"
df_2c_113 = pd.read_csv(dir_path+dir_113+mod_folder_2c2l+results_file)
df_2c_113['resolution'] = "[113, 36]"
df_2c_57 = pd.read_csv(dir_path+dir_57+mod_folder_2c2l+results_file)
df_2c_57['resolution'] = "[57, 18]"
df_2c_29 = pd.read_csv(dir_path+dir_29+mod_folder_2c2l+results_file)
df_2c_29['resolution'] = "[29, 9]"
df_2c = pd.concat([df_2c_452,df_2c_226,df_2c_113,df_2c_57,df_2c_29], ignore_index=True)
df_2c['model_name'] = "2c2l"

# 3c
df_3c_452 = pd.read_csv(dir_path+dir_452+mod_folder_3c2l+results_file)
df_3c_452['resolution'] = "[452, 144]"
df_3c_226 = pd.read_csv(dir_path+dir_226+mod_folder_3c2l+results_file)
df_3c_226['resolution'] = "[226, 72]"
df_3c_113 = pd.read_csv(dir_path+dir_113+mod_folder_3c2l+results_file)
df_3c_113['resolution'] = "[113, 36]"
df_3c_57 = pd.read_csv(dir_path+dir_57+mod_folder_3c2l+results_file)
df_3c_57['resolution'] = "[57, 18]"
df_3c_29 = pd.read_csv(dir_path+dir_29+mod_folder_3c2l+results_file)
df_3c_29['resolution'] = "[29, 9]"
df_3c = pd.concat([df_3c_452,df_3c_226,df_3c_113,df_3c_57,df_3c_29], ignore_index=True)
df_3c['model_name'] = "3c2l"

# 4c
df_4c_452 = pd.read_csv(dir_path+dir_452+mod_folder_4c3l+results_file)
df_4c_452['resolution'] = "[452, 144]"
df_4c_226 = pd.read_csv(dir_path+dir_226+mod_folder_4c3l+results_file)
df_4c_226['resolution'] = "[226, 72]"
df_4c_113 = pd.read_csv(dir_path+dir_113+mod_folder_4c3l+results_file)
df_4c_113['resolution'] = "[113, 36]"
df_4c_57 = pd.read_csv(dir_path+dir_57+mod_folder_4c3l+results_file)
df_4c_57['resolution'] = "[57, 18]"
df_4c_29 = pd.read_csv(dir_path+dir_29+mod_folder_4c3l+results_file)
df_4c_29['resolution'] = "[29, 9]"
df_4c = pd.concat([df_4c_452,df_4c_226,df_4c_113,df_4c_57,df_4c_29], ignore_index=True)
df_4c['model_name'] = "4c3l"

# 6c
df_6c_452 = pd.read_csv(dir_path+dir_452+mod_folder_6c3l+results_file)
df_6c_452['resolution'] = "[452, 144]"
df_6c_226 = pd.read_csv(dir_path+dir_226+mod_folder_6c3l+results_file)
df_6c_226['resolution'] = "[226, 72]"
df_6c_113 = pd.read_csv(dir_path+dir_113+mod_folder_6c3l+results_file)
df_6c_113['resolution'] = "[113, 36]"
df_6c_57 = pd.read_csv(dir_path+dir_57+mod_folder_6c3l+results_file)
df_6c_57['resolution'] = "[57, 18]"
df_6c_29 = pd.read_csv(dir_path+dir_29+mod_folder_6c3l+results_file)
df_6c_29['resolution'] = "[29, 9]"
df_6c = pd.concat([df_6c_452,df_6c_226,df_6c_113,df_6c_57,df_6c_29], ignore_index=True)
df_6c['model_name'] = "6c3l"

# 7c
df_7c_452 = pd.read_csv(dir_path+dir_452+mod_folder_7c3l+results_file)
df_7c_452['resolution'] = "[452, 144]"
df_7c_226 = pd.read_csv(dir_path+dir_226+mod_folder_7c3l+results_file)
df_7c_226['resolution'] = "[226, 72]"
df_7c_113 = pd.read_csv(dir_path+dir_113+mod_folder_7c3l+results_file)
df_7c_113['resolution'] = "[113, 36]"
df_7c_57 = pd.read_csv(dir_path+dir_57+mod_folder_7c3l+results_file)
df_7c_57['resolution'] = "[57, 18]"
#df_7c_29 = pd.read_csv(dir_path+dir_29+mod_folder_7c3l+results_file)
#df_7c_29['resolution'] = "[29, 9]"
df_7c = pd.concat([df_7c_452,df_7c_226,df_7c_113,df_7c_57,], ignore_index=True)
df_7c['model_name'] = "7c3l"

# 8c
df_8c_452 = pd.read_csv(dir_path+dir_452+mod_folder_8c3l+results_file)
df_8c_452['resolution'] = "[452, 144]"
df_8c_226 = pd.read_csv(dir_path+dir_226+mod_folder_8c3l+results_file)
df_8c_226['resolution'] = "[226, 72]"
df_8c_113 = pd.read_csv(dir_path+dir_113+mod_folder_8c3l+results_file)
df_8c_113['resolution'] = "[113, 36]"
df_8c_57 = pd.read_csv(dir_path+dir_57+mod_folder_8c3l+results_file)
df_8c_57['resolution'] = "[57, 18]"
#df_8c_29 = pd.read_csv(dir_path+dir_29+mod_folder_8c3l+results_file)
#df_8c_29['resolution'] = "[29, 9]"
df_8c = pd.concat([df_8c_452,df_8c_226,df_8c_113,df_8c_57], ignore_index=True)
df_8c['model_name'] = "8c3l"

df_ReTestResults = pd.concat([df_2c,df_3c,df_4c,df_6c,df_7c,df_8c], ignore_index=True)