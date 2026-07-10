import os
import pandas as pd
import sys
import numpy as np

def print_best_sims(df, threshold, title="RoughPerformance"):
    import ast
    #df_10c8c_226["TESTAccBase"] = df_10c8c_226["TESTAccBase"].apply(lambda x: [float(i) for i in ast.literal_eval(x)])
    df["Mean_test_acc"] = (df['test_acc'].map(float)).explode().groupby(level=0).mean()
    #df["Mean_TESTAccPeakDist"] = (df['TESTAccPeakDist'].map(ast.literal_eval)).explode().groupby(level=0).mean()

    filtered_df = df[df['Mean_test_acc'] >= threshold]
    failed_df = df[df['Mean_test_acc'] < threshold]
    #print(list(filtered_df_10c8c_226))
    print(filtered_df[['model_name','seed','Mean_test_acc']])
    filtered_performace = filtered_df[['model_name', 'resolution','loss_fn', 'lr', 'wd', 'scheduler value', 'seed','Mean_test_acc']].copy()
    failed_perfermance = failed_df[['model_name', 'resolution','loss_fn', 'lr', 'wd', 'scheduler value', 'seed', 'Mean_test_acc']]
    #filtered_performace.to_csv(f"C:/Users/frogl/Documents/P3/R3/{title}.csv")
    #failed_perfermance.to_csv(f"C:/Users/frogl/Documents/P3/R3/{title}_FAILED.csv")
    return filtered_performace, failed_perfermance


path = "C:/Users/frogl/Documents/P4/"

path_2c = path+ "2c2l_csv/"
path_3c = path+ "3c2l_csv/"
path_4c = path+ "4c3l_csv/"
path_6c = path+ "6c3l_csv/"
path_7c = path+ "7c3l_csv/"
path_VGG = path+ "VGG_csv/"

def getP1DF(fpath):
    "takes in file path"
    "returns pandas df"
    "creates DF of all P1 simulations"
    dict = pd.DataFrame.from_dict({})
    for file in os.listdir(fpath):
        if file[-3:] =="csv":
            read_file = pd.read_csv(fpath+file)
            dict = pd.concat([dict, read_file])
    return dict

df_2c = getP1DF(path_2c)
#print(list(df_2c))
df_3c = getP1DF(path_3c)
#print(list(df_3c))
df_4c = getP1DF(path_4c)
#print(list(df_4c))
df_6c = getP1DF(path_6c)
#print(list(df_6c))
df_7c = getP1DF(path_7c)
#print(list(df_7c))
df_VGG = getP1DF(path_VGG)
#print(list(df_VGG))
"""
['Date', 'gitHASH', 'model_name', 'loss_fn', 'lr', 'wd', 'scheduler value', 'seed', 'resolution', 'pad',
 'lin_lay', 'run time', 'Run', 'Current_Epoch', 'save_location', 'training_samples', 'validation_samples',
   't_accuracy_list', 'v_accuracy_list', 't_loss_list', 'v_loss_list', 't_labels', 'v_labels',
     't_predict_list', 'v_predict_list', 'test_acc', 'test_predict', 'test_labels']
"""

df_2c_filtered = df_2c[['model_name', 'loss_fn', 'lr', 'wd', 'scheduler value', 'seed', 'resolution', 'Current_Epoch', 'test_acc']].copy()
df_3c_filtered = df_3c[['model_name', 'loss_fn','lr' , 'wd', 'scheduler value', 'seed', 'resolution', 'Current_Epoch', 'test_acc']].copy()
df_4c_filtered = df_4c[['model_name', 'loss_fn','lr' , 'wd', 'scheduler value', 'seed', 'resolution', 'Current_Epoch', 'test_acc']].copy()
print("continue")
df_6c_filtered = df_6c[['model_name', 'loss_fn', 'lr', 'wd', 'scheduler value', 'seed', 'resolution', 'Current_Epoch', 'test_acc']].copy()
df_7c_filtered = df_7c[['model_name', 'loss_fn','lr' , 'wd', 'scheduler value', 'seed', 'resolution', 'Current_Epoch', 'test_acc']].copy()
df_VGG_filtered = df_VGG[['model_name', 'loss_fn','lr' , 'wd', 'scheduler value', 'seed', 'resolution', 'Current_Epoch', 'test_acc']].copy()

#print(list(df_6c_filtered))

#print(df_6c_filtered.head(20))
print(df_2c_filtered.head())
# filter for MSE
"""
lr
wd
scheduler value
"""
df_2c_filtered = df_2c_filtered[(df_2c_filtered['loss_fn']=="MSE")&(df_2c_filtered['lr']==0.0001)&(df_2c_filtered['wd']==0)&(df_2c_filtered['scheduler value']==0)]
df_3c_filtered = df_3c_filtered[(df_3c_filtered['loss_fn']=="MSE")&(df_3c_filtered['lr']==0.0001)&(df_3c_filtered['wd']==0)&(df_3c_filtered['scheduler value']==0)]
df_4c_filtered = df_4c_filtered[(df_4c_filtered['loss_fn']=="MSE")&(df_4c_filtered['lr']==0.0001)&(df_4c_filtered['wd']==0)&(df_4c_filtered['scheduler value']==0)]
df_6c_filtered = df_6c_filtered[(df_6c_filtered['loss_fn']=="MSE")&(df_6c_filtered['lr']==0.0001)&(df_6c_filtered['wd']==0)&(df_6c_filtered['scheduler value']==0)]
df_7c_filtered = df_7c_filtered[(df_7c_filtered['loss_fn']=="MSE")&(df_7c_filtered['lr']==0.0001)&(df_7c_filtered['wd']==0)&(df_7c_filtered['scheduler value']==0)]
df_VGG_filtered = df_VGG_filtered[(df_VGG_filtered['loss_fn']=="MSE")&(df_VGG_filtered['lr']==0.0001)&(df_VGG_filtered['wd']==0)&(df_VGG_filtered['scheduler value']==0)]
# Filter for above random results     ($1/11 * 100\%$)
chance = 1/11*100
print("chance: ",chance)
chance=30
filtered_2, failed_2 = print_best_sims(df_2c_filtered,threshold=chance)
filtered_3, failed_3 = print_best_sims(df_3c_filtered ,threshold=chance)
filtered_4, failed_4 = print_best_sims(df_4c_filtered ,threshold=chance)
filtered_6, failed_6= print_best_sims(df_6c_filtered,threshold=chance)
filtered_7, failed_7 = print_best_sims(df_7c_filtered ,threshold=chance)
filtered_VGG, failed_VGG = print_best_sims(df_VGG_filtered ,threshold=chance)

P4_path = "C:/Users/frogl/Documents/P4/"
filtered_2.to_csv(P4_path+"P1_filtered_2c.csv")
filtered_3.to_csv(P4_path+"P1_filtered_3c.csv")
filtered_4.to_csv(P4_path+"P1_filtered_4c.csv")
filtered_6.to_csv(P4_path+"P1_filtered_6c.csv")
filtered_7.to_csv(P4_path+"P1_filtered_7c.csv")
filtered_VGG.to_csv(P4_path+"P1_filtered_VGG.csv")

#print(filtered_6.head(20))
# filter