import numpy as np
import os
import pandas as pd

from AT_plots import cart2pola

# Reading in csvs
# trimmed path
trimPath = "csv/AntStats_likeCornelia_trim_290426.xlsx"#"csv/AntStats_likeCornelia_trim_22426_RmProblemAnts.xlsx"#csv/AntStats_likeCornelia_trim_22426_StrictTrim.xlsx" # csv/AntStats_likeCornelia_trim_22426.xlsx" 
all_paths_trim = pd.read_excel(trimPath)


print(all_paths_trim.head())
# remove mess from dataframes
all_paths_trim = all_paths_trim.drop(columns=['A'])
all_paths_trim =  all_paths_trim.iloc[2:]
print(all_paths_trim.head())
# checking conditions
#print(all_paths_trim['Condition'].astype(str).unique())
#print(all_paths_trim.head(2))
#print(all_paths_ng.head(2))

# splt by nest
# trimmed paths
all_paths_trim_Wigwam = all_paths_trim[all_paths_trim['Nest']=='Wigwam']
all_paths_trim_NewNest = all_paths_trim[all_paths_trim['Nest']=='NewNest']

from AT_plots import rel2Nest
#print(all_paths_trim_NewNest['Condition'].unique)

def get_meaan_var_std(df, target:str, unit:str, savefile = "csv/AntStats_trim_290426.csv"):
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
        
        if  target == 'FinalPoint':
            ids = np.unique(usedf['ID'].astype(str))
            #print(len(ids))
            finalHeading = []
            for ID in ids:
                subdf =  usedf[usedf['ID'] == ID]
                lastDir = subdf['FinalPoint'].iloc[-1]
                #if cond == 'Unfamiliar ZV 3':
                #    lastDir = np.deg2rad(np.rad2deg(lastDir) - 22.5)
                #print(lastDir, lastDir) # checks out
                finalHeading.append(lastDir) # all last dirs are radians

            from rayleighTest import rayleigh
            rayleigh_p, rayleigh_ans = rayleigh(np.array(finalHeading))
            #rayleigh_ans = rayleightest(np.array(finalHeading))
            if rayleigh_p <= 0.05:
                mean_target = np.rad2deg(np.mean(finalHeading)) # this is a bit of a nonsence checkpoint
                mean = np.rad2deg(scipy.stats.circmean(finalHeading)) # circ mean wants radian

                if cond == 'Unfamiliar ZV 3':
                    mean = mean - 22.5
                mean_R2N = rel2Nest(mean)

                varience_target = np.rad2deg(scipy.stats.circvar(finalHeading))
                std_target = np.rad2deg(scipy.stats.circstd(finalHeading))
                
            else:
                mean_target = 0
                varience_target = 0
                std_target = 0
                mean_R2N = 0
            #rayleigh_p = rayleigh_p[0]
        elif  target == 'StraightnChunksCircR' or target == 'TrimNGCircR':
            mean_target = scipy.stats.circmean(usedf[target]) # circ mean wants radians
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
    print("Done!")

# 
# N1
# Trimmed path
get_meaan_var_std(all_paths_trim_Wigwam, target = "SpeedPerFrameNoGapsMeanT", unit = 'cm/s')
get_meaan_var_std(all_paths_trim_Wigwam, target = "SpeedPerFrameNoGapsMeanNG", unit = 'cm/s')
get_meaan_var_std(all_paths_trim_Wigwam, target = "StraightnessIndex", unit = "")
get_meaan_var_std(all_paths_trim_Wigwam, target = "StraightnChunksCircR", unit = "")
get_meaan_var_std(all_paths_trim_Wigwam, target = "FrameHeadingsNoGaps2_CircR", unit = "")
get_meaan_var_std(all_paths_trim_Wigwam, target = "FinalPoint", unit = "")


# N2
# Trimmed path
get_meaan_var_std(all_paths_trim_NewNest, target = "SpeedPerFrameNoGapsMeanT", unit = 'cm/s')
get_meaan_var_std(all_paths_trim_NewNest, target = "SpeedPerFrameNoGapsMeanNG", unit = 'cm/s')
get_meaan_var_std(all_paths_trim_NewNest, target = "StraightnessIndex", unit = "")
get_meaan_var_std(all_paths_trim_NewNest, target = "StraightnChunksCircR", unit = "")
get_meaan_var_std(all_paths_trim_NewNest, target = "FrameHeadingsNoGaps2_CircR", unit = "")
get_meaan_var_std(all_paths_trim_NewNest, target = "FinalPoint", unit = "")

