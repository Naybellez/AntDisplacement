import pandas as pd


#anttracks = pd.read_csv("AntTrack/csv/RealAnts_ALL_TRIM.csv", dtype = {"ID":"string", "Sector":"string"})#, "Direction":float})


Trim_all = pd.read_csv("AntTrack/csv/RealAnts_ALL_TRIM.csv")
TrimNG_all = pd.read_csv("AntTrack/csv/RealAnts_ALL_TRIMNG.csv")

# Wigwam 

wig_onR1 = "AntTrack/csv/Wigwam_On-route 1 ZV.csv"
wig_offR1 = "csv/Wigwam_Off-route 1 ZV.csv"
wig_onR2 = "csv/Wigwam_On-route 2 ZV.csv"
wig_unfZV ="csv/Wigwam_Unfamiliar ZV.csv"
wig_unfFV = "csv/Wigwam_Unfamiliar FV.csv"

wig_onR1_df = pd.read_csv(wig_onR1)
wig_offR1_df = pd.read_csv(wig_offR1)
wig_onR2_df = pd.read_csv(wig_onR2)
wig_unfZV_df = pd.read_csv(wig_unfZV)
wig_unfFV_df = pd.read_csv(wig_unfFV)#

# NewNest
newN_onR1ZV = "csv/NewNest_On-route 1 ZV.csv"
newN_offR1ZV = "csv/NewNest_Off-route 1 ZV.csv"
newN_onR1bZV = "csv/NewNest_On-route 1B ZV.csv"
newN_onR2ZV = "csv/NewNest_On-route 2 ZV.csv"
newN_unfZV = "csv/NewNest_Unfamiliar ZV.csv"
newN_unfFV = "csv/NewNest_Unfamiliar FV.csv"
newN_unfZV2 = "csv/NewNest_Unfamiliar ZV 2.csv"
newN_unfZV3 = "csv/NewNest_Unfamiliar ZV 3.csv"
newN_OR0 = "csv/NewNest_Route 0m ZV.csv"
newN_OR3m = "csv/NewNest_Plus 3m ZV.csv"##

newN_onR1ZV_df = pd.read_csv(newN_onR1ZV)
newN_offR1ZV_df = pd.read_csv(newN_offR1ZV)
newN_onR1bZV_df = pd.read_csv(newN_onR1bZV)

newN_onR2ZV_df = pd.read_csv(newN_onR2ZV)

newN_unfZV_df = pd.read_csv(newN_unfZV)
newN_unfFV_df = pd.read_csv(newN_unfFV)
newN_unfZV2_df = pd.read_csv(newN_unfZV2)
newN_unfZV3_df = pd.read_csv(newN_unfZV3)

newN_OR0_df = pd.read_csv(newN_OR0)
newN_OR3m_df = pd.read_csv(newN_OR3m)


wig_main = pd.concat([wig_onR1_df, wig_offR1_df, wig_onR2_df, wig_unfZV_df, wig_unfFV_df], ignore_index=True)

NewN_main = pd.concat([newN_onR1ZV_df, newN_offR1ZV_df, newN_onR2ZV_df, newN_unfZV_df, newN_unfFV_df], ignore_index=True)
#NewN_main = Trim_all[(Trim_all['Nest']=='NewNest')&  (Trim_all['Condition'] == "On-route 1 ZV")| (Trim_all['Condition'] == "Off-route 1 ZV")| (Trim_all['Condition'] == "On-route 2 ZV")| (Trim_all['Condition'] == "Unfamiliar FV")| (Trim_all['Condition'] == "Unfamiliar ZV")]
NewN_ONR = pd.concat([newN_onR1bZV_df, newN_onR1ZV_df, newN_OR0_df], ignore_index=True) #newN_offR1ZV_df
#NewN_ONR = Trim_all[(Trim_all['Nest']=='NewNest')&(Trim_all['Condition'].isin(conditions_OR1))]
WigNew_ONR = pd.concat([wig_onR1_df], ignore_index=True)
#WigNew_ONR = Trim_all[(Trim_all['Nest']=='Wigwam')&(Trim_all['Condition'].isin(conditions_OR1))]
both_ONR = pd.concat([WigNew_ONR, NewN_ONR], ignore_index=True)


both_ONR = both_ONR.replace('Wigwam', 'Nest1')
both_ONR = both_ONR.replace('NewNest', 'Nest2')

NewN_ONROFR = pd.concat([newN_onR1ZV_df, newN_offR1ZV_df, newN_onR1bZV_df, newN_OR0_df, newN_OR3m_df], ignore_index=True)

both_main = pd.concat([wig_main, NewN_main], ignore_index=True)

both_all = pd.concat([wig_main, NewN_main, newN_onR1bZV_df, newN_OR0_df, newN_OR3m_df, newN_unfZV2_df, newN_unfZV3_df], ignore_index=True)

distant_only = pd.concat([wig_unfZV_df, wig_unfFV_df, newN_unfZV_df, newN_unfFV_df, newN_unfZV2_df, newN_unfZV3_df],  ignore_index=True)

# Change names
both_main = both_main.drop(columns=['Unnamed: 0'])
both_main = both_main.replace('Wigwam', 'Nest1')
both_main = both_main.replace('NewNest', 'Nest2')

both_main = both_main.replace('Unfamiliar ZV', 'Distant ZV')
both_main = both_main.replace('Unfamiliar FV', 'Distant FV')
both_main = both_main.replace('Unfamiliar ZV 2', 'Distant ZV 2')
both_main = both_main.replace('Unfamiliar ZV 3', 'Distant ZV 3')

distant_only = distant_only.replace('Unfamiliar ZV', 'Distant ZV')
distant_only = distant_only.replace('Unfamiliar FV', 'Distant FV')
distant_only = distant_only.replace('Unfamiliar ZV 2', 'Distant ZV 2')
distant_only = distant_only.replace('Unfamiliar ZV 3', 'Distant ZV 3')

distant_only = distant_only.replace('Wigwam', 'Nest1')
distant_only = distant_only.replace('NewNest', 'Nest2')

print(list(both_main))