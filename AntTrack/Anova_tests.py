# Anova tests
# 170626
"""
Heading - Trimmed
Speed - No Gaps
CRV Straightness - Chunked
"""
import pandas as pd
import numpy as np
from scipy.stats import ttest_ind, f_oneway
import ast


trimPath = "AntTrack/csv/AntStats_likeCornelia_trim_290426.xlsx"#"csv/AntStats_likeCornelia_trim_22426_RmProblemAnts.xlsx"#csv/AntStats_likeCornelia_trim_22426_StrictTrim.xlsx" # csv/AntStats_likeCornelia_trim_22426.xlsx" 
all_paths_trim = pd.read_excel(trimPath)

#print(list(all_paths_trim))
all_paths_trim = all_paths_trim.iloc[2:]
all_paths_trim = all_paths_trim.drop('A', axis=1)

#print(all_paths_trim.head())
#print(all_paths_trim['Condition'].unique())


# BETWEEN NESTS
# T- TEST
NEST1 = "Wigwam"
NEST2 = "NewNest"
CONDITION = "Off-route 1 ZV"
comparison = all_paths_trim[(all_paths_trim['Nest'] == NEST1) & (all_paths_trim['Condition'] == CONDITION)]
cond_df = all_paths_trim[(all_paths_trim['Nest'] == NEST2) & (all_paths_trim['Condition'] == CONDITION)]
# # SPEED
#print(ttest_ind(comparison['SpeedPerFrameNoGapsMeanNG'], cond_df['SpeedPerFrameNoGapsMeanNG']))
# TtestResult(statistic=np.float64(2.49884175359174), pvalue=np.float64(0.013980162273678941), df=np.float64(107.0)) # signif  speed
# # STRAIGHTNESS CRV
#print("CRV   :  ",ttest_ind(comparison['StraightnChunksCircR'], cond_df['StraightnChunksCircR']))
# TtestResult(statistic=np.float64(1.3742486583429978), pvalue=np.float64(0.1722361812920669), df=np.float64(107.0)) # not sig


NEST1 = "Wigwam"
NEST2 = "NewNest"
CONDITION = "On-route 1 ZV"
comparison = all_paths_trim[(all_paths_trim['Nest'] == NEST1) & (all_paths_trim['Condition'] == CONDITION)]
cond_df = all_paths_trim[(all_paths_trim['Nest'] == NEST2) & (all_paths_trim['Condition'] == CONDITION)]
# # SPEED
#print(ttest_ind(comparison['SpeedPerFrameNoGapsMeanNG'], cond_df['SpeedPerFrameNoGapsMeanNG']))
# TtestResult(statistic=np.float64(3.573805224167291), pvalue=np.float64(0.0005220093496499544), df=np.float64(111.0)) # signif speed
# # STRAIGHTNESS CRV
#print("CRV   :  ",ttest_ind(comparison['StraightnChunksCircR'], cond_df['StraightnChunksCircR']))
# TtestResult(statistic=np.float64(3.3520547820042577), pvalue=np.float64(0.0010974244320713967), df=np.float64(111.0)) # not sig


NEST1 = "Wigwam"
NEST2 = "NewNest"
CONDITION = "On-route 2 ZV"
comparison = all_paths_trim[(all_paths_trim['Nest'] == NEST1) & (all_paths_trim['Condition'] == CONDITION)]
cond_df = all_paths_trim[(all_paths_trim['Nest'] == NEST2) & (all_paths_trim['Condition'] == CONDITION)]
# # SPEED
#print(ttest_ind(comparison['SpeedPerFrameNoGapsMeanNG'], cond_df['SpeedPerFrameNoGapsMeanNG']))
# TtestResult(statistic=np.float64(3.4847474191718923), pvalue=np.float64(0.0007041520910436786), df=np.float64(112.0)) # signif  speed
# # STRAIGHTNESS CRV
#print("CRV   :  ",ttest_ind(comparison['StraightnChunksCircR'], cond_df['StraightnChunksCircR']))
# TtestResult(statistic=np.float64(1.1752342402310443), pvalue=np.float64(0.2423934018505872), df=np.float64(112.0)) # not sig

NEST1 = "Wigwam"
NEST2 = "NewNest"
CONDITION = "Unfamiliar ZV"
comparison = all_paths_trim[(all_paths_trim['Nest'] == NEST1) & (all_paths_trim['Condition'] == CONDITION)]
cond_df = all_paths_trim[(all_paths_trim['Nest'] == NEST2) & (all_paths_trim['Condition'] == CONDITION)]
# # SPEED
#print(ttest_ind(comparison['SpeedPerFrameNoGapsMeanNG'], cond_df['SpeedPerFrameNoGapsMeanNG']))
# TtestResult(statistic=np.float64(3.1980009173423203), pvalue=np.float64(0.0017841102031896474), df=np.float64(116.0)) # signif speed
# # STRAIGHTNESS CRV
#print("CRV   :  ",ttest_ind(comparison['StraightnChunksCircR'], cond_df['StraightnChunksCircR']))
# TtestResult(statistic=np.float64(-0.2732681540894007), pvalue=np.float64(0.7851330222073084), df=np.float64(116.0)) # not sig

NEST1 = "Wigwam"
NEST2 = "NewNest"
CONDITION = "Unfamiliar FV"
comparison = all_paths_trim[(all_paths_trim['Nest'] == NEST1) & (all_paths_trim['Condition'] == CONDITION)]
cond_df = all_paths_trim[(all_paths_trim['Nest'] == NEST2) & (all_paths_trim['Condition'] == CONDITION)]
# # SPEED
#print(ttest_ind(comparison['SpeedPerFrameNoGapsMeanNG'], cond_df['SpeedPerFrameNoGapsMeanNG']))
# TtestResult(statistic=np.float64(5.113495020575871), pvalue=np.float64(1.3631396541004234e-06), df=np.float64(109.0))  # Not Sig
# # STRAIGHTNESS CRV
#print("CRV   :  ",ttest_ind(comparison['StraightnChunksCircR'], cond_df['StraightnChunksCircR']))
#  TtestResult(statistic=np.float64(3.8127998681456257), pvalue=np.float64(0.00022804779454909649), df=np.float64(109.0)) ## Significant path straightness


# ALONG ROUTE
# ANOVA
# NEST 2
onRouteA = all_paths_trim[(all_paths_trim['Condition'] == "On-route 1B ZV") & (all_paths_trim['Nest'] == "NewNest")]
onRouteB = all_paths_trim[(all_paths_trim['Condition'] == "On-route 1 ZV") & (all_paths_trim['Nest'] == "NewNest")]
onRoutec = all_paths_trim[(all_paths_trim['Condition'] == "Route 0m ZV") & (all_paths_trim['Nest'] == "NewNest")]
# SPEED
#print(f_oneway(onRouteA['SpeedPerFrameNoGapsMeanNG'],onRouteB['SpeedPerFrameNoGapsMeanNG'],onRoutec['SpeedPerFrameNoGapsMeanNG']))
# F_onewayResult(statistic=np.float64(13.68740939234356), pvalue=np.float64(3.218218496153206e-06)) # Signif
# CRV
#print(f_oneway(onRouteA['StraightnChunksCircR'],onRouteB['StraightnChunksCircR'],onRoutec['StraightnChunksCircR']))
# F_onewayResult(statistic=np.float64(2.5579913043602733), pvalue=np.float64(0.0805859337453667))  # not sig


# Unfam releases
unfA = all_paths_trim[(all_paths_trim['Condition'] == "Unfamiliar ZV")&(all_paths_trim['Nest'] == "NewNest")]
unfB = all_paths_trim[(all_paths_trim['Condition'] == "Unfamiliar ZV 2")&(all_paths_trim['Nest'] == "NewNest")]
unfc = all_paths_trim[(all_paths_trim['Condition'] == "Unfamiliar ZV 3")&(all_paths_trim['Nest'] == "NewNest")]
# SPEED
#print("unfamiliar speed")
#print(f_oneway(unfA['SpeedPerFrameNoGapsMeanNG'],unfB['SpeedPerFrameNoGapsMeanNG'],unfc['SpeedPerFrameNoGapsMeanNG']))
# F_onewayResult(statistic=np.float64(0.9763476584174465), pvalue=np.float64(0.3785961342936075))    # not sig
# CRV
#print("unfamiliar CRV")
#print(f_oneway(unfA['StraightnChunksCircR'],unfB['StraightnChunksCircR'],unfc['StraightnChunksCircR']))
# F_onewayResult(statistic=np.float64(0.09222774425186021), pvalue=np.float64(0.9119388991106806))    # not sig


# HEADINGS
from circStatinPy import circ_CI
from pycircstat2.descriptive import circ_mean_ci
import scipy
NEST1 = "Wigwam"
NEST2 = "NewNest"
CONDITION = "Off-route 1 ZV"
N1MEAN = 159.0106117
N2MEAN = 137.8867161

N1 = all_paths_trim[(all_paths_trim['Nest'] == NEST1) & (all_paths_trim['Condition'] == CONDITION)]
N2 = all_paths_trim[(all_paths_trim['Nest'] == NEST2) & (all_paths_trim['Condition'] == CONDITION)]
# M1
print("")
print("N1")
stdDEv = std_heading_theta = scipy.stats.circstd(np.deg2rad(N1['FinalPointRel2Nest']))
print(f"std    {stdDEv}")
print(f"mean + std  {N1MEAN + np.rad2deg(stdDEv) }        mean - std  {N1MEAN - np.rad2deg(stdDEv) }")


low, up = circ_mean_ci(np.deg2rad(N1['FinalPointRel2Nest']), method ='dispersion')
print(f"RAD low {low}    high {up}         DEG low {np.rad2deg(low)}    high {np.rad2deg(up)}")
#print(f"copy of matlab : RAD      {circ_CI(np.deg2rad(N1['FinalPointRel2Nest']))}          DEG {np.rad2deg(circ_CI(np.deg2rad(N1['FinalPointRel2Nest'])))}")
#print(f" low   {N1MEAN - np.rad2deg(circ_CI(np.deg2rad(N1['FinalPointRel2Nest'])))}        high {N1MEAN + np.rad2deg(circ_CI(np.deg2rad(N1['FinalPointRel2Nest'])))}")
print("")


print("")
print("N2")
stdDEv = std_heading_theta = scipy.stats.circstd(np.deg2rad(N2['FinalPointRel2Nest']))
print(f"std    {stdDEv}")
print(f"mean + std  {N2MEAN +np.rad2deg(stdDEv) }        mean - std  {N2MEAN -np.rad2deg(stdDEv) }")

low, up = circ_mean_ci(np.deg2rad(N2['FinalPointRel2Nest']), method ='dispersion')
print(f"RAD low {low}    high {up}          DEG low {np.rad2deg(low)}    high {np.rad2deg(up)}")
#print(f"copy of matlab :    RAD  {circ_CI(np.deg2rad(N2['FinalPointRel2Nest']))}           DEG {np.rad2deg(circ_CI(np.deg2rad(N2['FinalPointRel2Nest'])))}")
#print(f" low   {N2MEAN - np.rad2deg(circ_CI(np.deg2rad(N1['FinalPointRel2Nest'])))}        high {N2MEAN + np.rad2deg(circ_CI(np.deg2rad(N1['FinalPointRel2Nest'])))}")
