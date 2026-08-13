import pandas as pd
import json


"""
# csv 
# df_csv = pd.read_csv("D:/3c2l/R1_3c2l_transfer_TEST/3c2l_[113, 36].csv")
print(df_csv.head())
print(list(df_csv))
print(df_csv['test_predict'])"""

# json
with open("D:/3c2l/R1_3c2l_transfer_TEST/3c2l_[452, 144]_[452, 144]_0.0001_NoSched_289_MSE.json", 'r') as file:
    df_jsn = json.load(file)

saveloc = "C:UsersfroglOneDriveDesktopp4_plots/"

df = df_jsn
#print(list(df))



preds = df['test_predict']
labs = df['test_labels']

print(type(labs),len(labs), type(labs[0]), len(labs[0]), type(labs[0][0]), labs[0][0])

# C:\Users\frogl\LecunBackup_repo\AntvisBackup\Dir_learning\P4_transferLearning\checkingTestCsv.py
# C:\Users\frogl\LecunBackup_repo\AntvisBackup\Dir_learning\P3_polarPreds.py
# Dir_learning\P3_polarPreds.py

import sys
sys.path.append("./.")
#from plottingP3Direction import plot_confusion
from Dir_learning.P3_polarPreds import plot_pred_polar

# preds, targets, num_samples=5, runname="", save_loc=""

#plot_pred_polar(preds = preds[0], targets=labs[0], save_loc=saveloc)