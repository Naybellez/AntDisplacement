import pandas as pd
import numpy as np

from ArtPaths_slim import stats_condition

"""
Run this script to create csv holding statistical information for ant releases - seporated by nest, condition
"""

antTrackDF = pd.read_csv("AntTrack/csv/AbbottsWoodsCombinedTidy.csv")

antTrackDF['ID'] = antTrackDF.ID.astype(str)

antTrackDF['Condition'] = antTrackDF['Condition'].astype('str')

print(np.unique(antTrackDF['Condition']))



usedf = antTrackDF.copy()

# Create blank dicitonary to hold data created later
dict = {"Nest": [], "Condition": [],"Ant ID": [], "TrimStraightnessIndex": [], "TrimNoGaps_CircR": [], "TrimChunksCircR":[], "TrimSpeedPerFrameNoGapsMean":[],
       "TrimFinalPointRelToNest":[], "TrimLengthTotalmm":[], "TrimBeelinePath (mm)":[]}

# create blank dataframes to hold data created later
# Trimmed path data
allTrimdata =  pd.DataFrame({'A':[]})
allTrimdata = allTrimdata.drop('A', axis = 1)
# Trimmed no gaps data
allTrimNGdata =  pd.DataFrame({'A':[]})
allTrimNGdata = allTrimNGdata.drop('A', axis = 1)
# full path (No trimming)
allFPdata =  pd.DataFrame({'A':[]})
allFPdata = allFPdata.drop('A', axis = 1)

# full path (No trimming)
allCHUNKdata =  pd.DataFrame({'A':[]})
allCHUNKdata = allCHUNKdata.drop('A', axis = 1)


wig_uniqconds = np.unique(usedf[usedf['Nest']=="Wigwam"]['Condition']) # All conditions
print(f"Wig conds {wig_uniqconds}")

nn_uniqconds =  np.unique(usedf[usedf['Nest']=="NewNest"]['Condition'])  # All conditions
print(f"NN conds {nn_uniqconds}")

unique_nests = ['Wigwam','NewNest'] # specify nest  NewNest ,'''Wigwam',
outdf = pd.DataFrame({'A' : [np.nan]})
outdf.dropna().empty
for nest in unique_nests:
    if nest ==  "Wigwam":
        unique_conditions = wig_uniqconds
    elif nest == "NewNest":
        unique_conditions = nn_uniqconds
    ndist_list = []
    nspeed_list = []
    
    nstraight_list = []
    print('----    ------')
    print(nest)
    for condition in unique_conditions:
        dataframe = pd.DataFrame.from_dict(dict, orient = 'columns')
        cond=condition
        print(nest, condition)
        # Get the stats for a nest, codntion combo
        outdf_Trim, outdf_TNG, trimchunkDict, trimNGchunkDict  = stats_condition(usedf, nest=nest, condition=condition, pplot=False,all=True)
        #outdf_FP, outdf_Trim, outdf_TNG, fpchunkDict, trimchunkDict, trimNGchunkDict  = stats_condition(usedf, nest=nest, condition=condition, pplot=False,all=True)

        ids = outdf_Trim['ID'].astype(str).unique()
        for idx, i in enumerate(ids): # np.unique(trimchunkDict['ID'].astype(str))
            print(f"Ant {i}")
            print(list(trimchunkDict))
            trimchunkdf =  trimchunkDict[trimchunkDict['ID']== i]
            trimdf = outdf_Trim[outdf_Trim['ID']==i]
            trimNGdf = outdf_TNG[outdf_TNG['ID']==i]
            
            if len(trimchunkdf) >1 and len(trimdf) >1:

                newrow = {"Nest": [nest], "Condition": [condition],"Ant ID": [i], "TrimStraightnessIndex": [np.array(trimdf['trim_StraightnessIDX'])[-1]],
                          "TrimNoGaps_CircR": [np.array(trimNGdf['trimNG_circR'])[-1]], "TrimChunksCircR":[np.array(trimchunkdf['trimChunkCIRCR'])[-1]],
                          "TrimSpeedPerFrameNoGapsMean":[np.array(trimNGdf['meanSpeed'])[-1]], "TrimFinalPointRelToNest":[np.array(trimdf['thetaR2N'])[-1]],
                          "TrimLengthTotalmm":[np.array(trimdf['accumDist'])[-1]], "TrimBeelinePath (mm)":[np.array(trimdf['trim_beeline'])[-1]]}
            else:
                #newrow = {"Nest": [nest], "Condition": [condition],"Ant ID": [i], "finalhead29": [np.nan],"finalhead29rel2Nest":[np.nan],
                #          "Straightness_Index" : [np.nan], "trim_CircR_chunked" : [np.nan],
                #          "trimChunk_CircR": [np.nan], "TrimspeedPerFramemean": [np.nan]}
                newrow = {"Nest": [nest], "Condition": [condition],"Ant ID": [i], "TrimStraightnessIndex":[np.nan], "TrimNoGaps_CircR": [np.nan], "TrimChunksCircR": [np.nan],
                         "TrimSpeedPerFrameNoGapsMean":[np.nan], "TrimFinalPointRelToNest":[np.nan], "TrimLengthTotalmm" :[np.nan], "TrimBeelinePath (mm)" :[np.nan], "trim_CircR_chunked": np.nan}
            dataframe = pd.concat([dataframe, pd.DataFrame(newrow)], ignore_index=True)
        #dataframe.to_csv(f"csv/{nest}_{cond}.csv")
        allTrimdata = pd.concat([allTrimdata, outdf_Trim], ignore_index=True)
        allTrimNGdata = pd.concat([allTrimNGdata, outdf_TNG], ignore_index=True)
        allCHUNKdata = pd.concat([allCHUNKdata, trimNGchunkDict], ignore_index=True)
        #allFPdata = pd.concat([allFPdata, outdf_FP], ignore_index=True)
        #clear_output()
            
if len(trimchunkDict) >1 and len(outdf_Trim) >1:
    #print("df > 1")
    #print(len([np.array(outdf_Trim['theta'])[-1]]))
    #print(len([np.array(outdf_Trim['trim_circR'])[-1]]))
    #print(len([np.array(trimchunkDict['trimChunkCIRCR'])[-1]]))
    #print(len([np.array(outdf_Trim['theta'])[-1]]))
    #print(len([np.array(outdf_Trim['ID'].astype(str).unique())]))

    
    newrow = {"Nest": [nest], "Condition": [condition],"Ant ID": [np.array(outdf_Trim['ID'].astype(str).unique())],
              "finalhead29": [np.array(outdf_Trim['theta'])[-1]], "finalhead29rel2Nest":[np.array(outdf_Trim['thetaR2N'])[-1]],
              "Straightness_Index" : [np.array(outdf_Trim['trim_StraightnessIDX'])[-1]],
              "trim_CircR_chunked" : [np.array(outdf_Trim['trim_circR'])[-1]], "trimChunk_CircR": [np.array(trimchunkDict['trimChunkCIRCR'])[-1]],
              "TrimspeedPerFramemean": [np.array(outdf_Trim['meanSpeed'])[-1]]}
    dataframe = pd.concat([dataframe, pd.DataFrame(newrow)], ignore_index=True)
    dataframe.update(newrow, join='left')
else:
    #print("df < 1")
    newrow = {"Nest": [nest], "Condition": [condition],"Ant ID": [i], "finalhead29": [np.nan],"finalhead29rel2Nest":[np.nan],
              "Straightness_Index" : [np.nan], "trim_CircR_chunked" : [np.nan],
              "trimChunk_CircR": [np.nan], "TrimspeedPerFramemean": [np.nan]}
    dataframe = pd.concat([dataframe, pd.DataFrame(newrow)], ignore_index=True)



# Save Dataframes as csvs   # Save Dataframes as csvs   # Save Dataframes as csvs   # Save Dataframes as csvs   

# Save the Trimmed data
allTrimdata.to_csv("AntTrack/csv/RealAnts_ALL_TRIM_slimmed_170626.csv")

# Save the Trimmed No Gap data
allTrimNGdata.to_csv("AntTrack/csv/RealAnts_ALL_TRIMNG_slimmed_170626.csv")

# chunked data
allCHUNKdata.to_csv("AntTrack/csv/RealAnts_ALL_CHUNKED_slimmed_170626.csv")