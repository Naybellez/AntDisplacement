import sys
sys.path.append('../.')
import numpy as np
import pandas as pd
import sys

from s3_AntTrackFacet2_funcs import multiTrackplot3


#AntTrack\csv\AntStats_trim_290426.csv
#AntTrack/csv/RealAnts_ALL_TRIM.csv
anttracks = pd.read_csv("AntTrack\csv\RealAnts_ALL_TRIM2.csv", dtype = {"ID":"string", "Sector":"string"})
anttracks = anttracks.iloc[1:]


#anttracks['ID'] = anttracks['ID'].astype('str')
anttracks['ID'] = [str(x) for x in anttracks['ID']]


#print(np.unique(anttracks['ID']))
#k = anttracks[(anttracks['Nest']== 'Wigwam')]
#NN =  anttracks[(anttracks['Nest']== 'NewNest')]

CONDITIONS = np.unique(k['Condition'])

CONDITIONS = np.unique(k['Condition'])
#print(CONDITIONS)

#print(NN)
#print(np.unique(NN['Condition']))

Conditions_shared = ['On-route 1 ZV', 'Off-route 1 ZV', 'On-route 2 ZV', 'Unfamiliar FV', 'Unfamiliar ZV']

conditions_OR1 = ['On-route 1B ZV', 'On-route 1 ZV', 'Route 0m ZV']
["3.25m", "5m", "11m"]
condistions_distant = ['Unfamiliar ZV', 'Unfamiliar ZV 2', 'Unfamiliar ZV 3', 'Unfamiliar FV']

print('ABOUT TO PLOT')
#  TESTINGLEGEND "conditionsOR1_270226"  "conditionsDistant_270226" conditionsShared_270226

# multiTrackplot3 function creates the ant tracking multiplots seen in thesis.
# data passed in is always anttracks
# Change conditions variable (expects list of release condition names)    Conditions_shared, conditions_OR1, condistions_distant
# change nestnum (whether one or both nests are to be plotted)    nestnum='both' nestnum='NewNest', 'Wigwam'
finalHeadings = multiTrackplot3(anttracks, conditions_OR1,nestnum='both', savename = ".../plotting_tree/ReMakingPlots/", w_space=0, h_space=0.2, legendpos=(0.35, 0.47, 0.5, 0.5), startpo2_A=0.78) # "AntTrack/Images/conditionsOR1CI"
#, row_label_rotation=0, startpo2_B=0.91, startpo2_A=0.77) # OR1: 0.35, 0.47, 0.5, 0.5 ; Shared: 0.35, 0.49, 0.5, 0.5/ 0.33, 0.47, 0.5, 0.5  ;

#Save the final headings dictionary in a pickle for analysis in another file
#import pickle
#with open('FinalHeadingsDict_Shared.pkl', 'wb') as f:
#    pickle.dump(finalHeadings, f)