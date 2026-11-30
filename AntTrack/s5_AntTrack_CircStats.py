import numpy as np
import pandas as pd
from AT_plots import cart2pola

# Prints mean statistics for path metics

# Reading in csvs
# trimmed path
#trimPath = "csv/RealAnts_ALL_TRIM_15426.csv" # RealAnts_ALL_TRIM
trimPath = "csv/RealAnts_ALL_TRIM_slimmed_28426.csv" 

# trimed paths no gapRealAnts_ALL_TRIM_slimmed_16426
ngPath = "csv/RealAnts_ALL_TRIMNG_slimmed_28426.csv" # RealAnts_ALL_TRIMNG
all_paths_trim = pd.read_csv(trimPath)
#print(all_paths_trim['Condition'].astype(str).unique())
#print(all_paths_trim.head())
all_paths_ng = pd.read_csv(ngPath)


# remove mess from dataframes
all_paths_trim = all_paths_trim.drop(columns=['Unnamed: 0.1', 'Unnamed: 0', 'index'])
all_paths_ng = all_paths_ng.drop(columns=['Unnamed: 0.1', 'Unnamed: 0', 'index'])
all_paths_trim =  all_paths_trim.iloc[1:]
all_paths_ng =  all_paths_ng.iloc[1:]

# checking conditions
#print(all_paths_trim['Condition'].astype(str).unique())
#print(all_paths_trim.head(2))
#print(all_paths_ng.head(2))

# splt by nest
# trimmed paths
all_paths_trim_Wigwam = all_paths_trim[all_paths_trim['Nest']=='Wigwam']
all_paths_trim_NewNest = all_paths_trim[all_paths_trim['Nest']=='NewNest']
# Trimmed No Gaps
all_paths_ng_Wigwam = all_paths_ng[all_paths_ng['Nest']=='Wigwam']
all_paths_ng_newNest= all_paths_ng[all_paths_ng['Nest']=='NewNest']

from AT_plots import rel2Nest
#print(all_paths_trim_NewNest['Condition'].unique)

def get_meaan_var_std(df, target:str, unit:str, savefile = "csv/AntStats_trim_280426_B.csv"):
    import astropy.stats as astro
    import scipy
    import csv
    import os
    
    conditions = np.unique(df['Condition'])
    statsDicts = []
    if not os.path.exists(os.path.join(savefile)):
        print('No File Found!')
        
        with open(savefile, 'w') as file:
            fieldnames = ['Nest', 'Condition', 'Metric', 'Mean','MeanR2N', 'StdDev', 'Varience','Rayleigh_ANS', 'Rayleigh_pVal','N']
            writer = csv.DictWriter(file,  fieldnames=fieldnames)
            writer.writeheader()
        print('headers Added')
        
    for cond in conditions:
        TheMissing = 0
        usedf = df[df['Condition'] == cond]
        N = len(np.unique(usedf['ID'].astype(str)))

        usedf.loc[:,target] = pd.to_numeric(usedf[target], errors='coerce')
        TheMissing = usedf[target].isna().sum()
        usedf.dropna(subset = [target])
        
        if  target == 'theta':
            ids = np.unique(usedf['ID'].astype(str))
            #print(len(ids))
            finalHeading = []
            for ID in ids:
                #print('ID = ', ID)
                lildf = usedf[usedf['ID'].astype(str) == str(ID)]
                #print(type(lildf))
                #print(len(lildf))
                if lildf.shape[0] > 0:
                    #lastDir = lildf['theta'].iloc[-1]
                    lx = lildf['x'].iloc[-1]
                    ly = lildf['y'].iloc[-1]
                    lastDir, r = cart2pola(lx, ly)
                    if cond == 'Unfamiliar ZV 3':
                        lastDir = np.deg2rad(np.rad2deg(lastDir) - 20)
                    
                    finalHeading.append(lastDir)
                else:
                    print("PROBLEM ID : ",ID, type(ID))
                    continue
            #print("final heading list len: ",len(finalHeading))
            #rayleigh_ans = astro.rayleightest(np.array(finalHeading))
            from rayleighTest import rayleigh
            print(cond, )
            rayleigh_p, rayleigh_ans = rayleigh(np.array(finalHeading))
            #rayleigh_ans = rayleightest(np.array(finalHeading))
            if rayleigh_p <= 0.05:
                mean_target = np.rad2deg(scipy.stats.circmean(finalHeading)) # circ mean wants radians
                mean_R2N = rel2Nest(mean_target)
                varience_target = np.rad2deg(scipy.stats.circvar(finalHeading))
                std_target = np.rad2deg(scipy.stats.circstd(finalHeading))
                
            else:
                mean_target = 0
                varience_target = 0
                std_target = 0
                mean_R2N = 0
            #rayleigh_p = rayleigh_p[0]
        elif target == "trim_circR":
            mean_target = scipy.stats.circmean(usedf[target])  # circ mean wants radians
            varience_target = scipy.stats.circvar(usedf[target])
            std_target = scipy.stats.circstd(usedf[target])
            rayleigh_p = 'nan'
            rayleigh_ans = 'nan'
            mean_R2N = 'nan'
        else:
            mean_target = np.mean(usedf[target]) # circ mean wants radians
            varience_target = np.var(usedf[target])
            std_target = np.std(usedf[target])
            rayleigh_p = 'nan'
            rayleigh_ans = 'nan'
            mean_R2N = 'nan'


        stats_dict = {'Nest': np.unique(df['Nest'])[0], 'Condition' : cond, 'Metric' : target, 'Mean': mean_target,'MeanR2N': mean_R2N, 'StdDev': std_target, 'Varience': varience_target,'Rayleigh_ANS': rayleigh_ans, 'Rayleigh_pVal' : rayleigh_p, 'N': N}
        statsDicts.append(stats_dict)
        # WRITE TO CSV
    with open(savefile, 'a') as file:
        fieldnames = ['Nest', 'Condition', 'Metric', 'Mean','MeanR2N', 'StdDev', 'Varience','Rayleigh_ANS', 'Rayleigh_pVal', 'N']
        writer = csv.DictWriter(file,  fieldnames=fieldnames)
        #writer.writeheader()
        writer.writerows(statsDicts)

# 
# N1
# Trimmed path
print("N1")
get_meaan_var_std(all_paths_trim_Wigwam, target = "speed", unit = 'cm/s')
get_meaan_var_std(all_paths_trim_Wigwam, target = "trim_StraightnessIDX", unit = "")
get_meaan_var_std(all_paths_trim_Wigwam, target = "trim_circR", unit = "")
#get_meaan_var_std(all_paths_trim_Wigwam, target = "Sector", unit = "")
#get_meaan_var_std(all_paths_trim_Wigwam, target = "Direction", unit = "")
get_meaan_var_std(all_paths_trim_Wigwam, target = "theta", unit = "")

# Trimmed No Gaps
"""get_meaan_var_std(all_paths_ng_Wigwam, target = "speed", unit = 'cm/s')
get_meaan_var_std(all_paths_ng_Wigwam, target = "trimNG_StraightnessIDX", unit = "")
get_meaan_var_std(all_paths_ng_Wigwam, target = "trimNG_circR", unit = "")
get_meaan_var_std(all_paths_ng_Wigwam, target = "Sector", unit = "")
get_meaan_var_std(all_paths_ng_Wigwam, target = "Direction", unit = "")
get_meaan_var_std(all_paths_ng_Wigwam, target = "theta", unit = "")"""

#print(np.unique(all_paths_trim_NewNest['Condition'].astype(str)))

# N2
# Trimmed path
print("N2")
get_meaan_var_std(all_paths_trim_NewNest, target = "speed", unit = 'cm/s')
get_meaan_var_std(all_paths_trim_NewNest, target = "trim_StraightnessIDX", unit = "")
get_meaan_var_std(all_paths_trim_NewNest, target = "trim_circR", unit = "")
#get_meaan_var_std(all_paths_trim_NewNest, target = "Sector", unit = "")
#get_meaan_var_std(all_paths_trim_NewNest, target = "Direction", unit = "")
get_meaan_var_std(all_paths_trim_NewNest, target = "theta", unit = "")

# Trimmed No Gaps
"""get_meaan_var_std(all_paths_ng_newNest, target = "speed", unit = 'cm/s')
get_meaan_var_std(all_paths_ng_newNest, target = "trimNG_StraightnessIDX", unit = "")
get_meaan_var_std(all_paths_ng_newNest, target = "trimNG_circR", unit = "")
get_meaan_var_std(all_paths_ng_newNest, target = "Sector", unit = "")
get_meaan_var_std(all_paths_ng_newNest, target = "Direction", unit = "")
get_meaan_var_std(all_paths_ng_newNest, target = "theta", unit = "")"""