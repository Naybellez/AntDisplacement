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


#trimPath = "AntTrack/csv/AntStats_likeCornelia_trim_290426.xlsx"#"csv/AntStats_likeCornelia_trim_22426_RmProblemAnts.xlsx"#csv/AntStats_likeCornelia_trim_22426_StrictTrim.xlsx" # csv/AntStats_likeCornelia_trim_22426.xlsx" 
trimPath = "AntTrack/csv/AntStats_likeCornelia_trim_190626.xlsx"
all_paths_trim = pd.read_excel(trimPath)

print(list(all_paths_trim))
print(all_paths_trim['Condition'].unique())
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
# TtestResult(statistic=np.float64(3.3520547820042577), pvalue=np.float64(0.0010974244320713967), df=np.float64(111.0)) # signif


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

# T-Test on speed
# 3.25  5
#print("T-Test. On Route 1.    3.25   5")
#print(ttest_ind(onRouteA['SpeedPerFrameNoGapsMeanNG'], onRouteB['SpeedPerFrameNoGapsMeanNG']))
# TtestResult(statistic=np.float64(-4.879931624077374), pvalue=np.float64(3.168100107073471e-06), df=np.float64(125.0)) # Sig

# 3.25  11
#print("T-Test. On Route 1.    3.25   11")
#print(ttest_ind(onRouteA['SpeedPerFrameNoGapsMeanNG'], onRoutec['SpeedPerFrameNoGapsMeanNG']))
# TtestResult(statistic=np.float64(-0.5440709710323477), pvalue=np.float64(0.5876283550165777), df=np.float64(98.0)) # Not

# 5  11
#print("T-Test. On Route 1.    5   11")
#print(ttest_ind(onRouteB['SpeedPerFrameNoGapsMeanNG'], onRoutec['SpeedPerFrameNoGapsMeanNG']))
# TtestResult(statistic=np.float64(3.333127457115957), pvalue=np.float64(0.0012011785444909714), df=np.float64(101.0)) # Sig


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

#from circStatinPy import circ_CI
from pycircstat2.descriptive import circ_mean_ci

import scipy
NEST1 = "Wigwam"
NEST2 = "NewNest"
CONDITION = "Off-route 1 ZV"
METHOD = 'approximate' # dispersion

N1 = all_paths_trim[(all_paths_trim['Nest'] == NEST1) & (all_paths_trim['Condition'] == CONDITION)]
N2 = all_paths_trim[(all_paths_trim['Nest'] == NEST2) & (all_paths_trim['Condition'] == CONDITION)]
# M1
print("")
print(CONDITION)
print("N1")

low, up = circ_mean_ci(np.deg2rad(N1['FinalPointRel2Nest']), method =METHOD)
#print(f"RAD low {low}    high {up}         DEG low {np.rad2deg(low)}    high {np.rad2deg(up)}")
#RAD low 5.741295900942195    high 0.4503045445946112         DEG low 328.9520240597473    high 25.80054990083179

print("N2")
low, up = circ_mean_ci(np.deg2rad(N2['FinalPointRel2Nest']), method =METHOD)
#print(f"RAD low {low}    high {up}          DEG low {np.rad2deg(low)}    high {np.rad2deg(up)}")
"""
Off-route 1 ZV
N1
RAD low 5.741295900942195    high 0.4503045445946112         DEG low 328.9520240597473    high 25.80054990083179
N2
RAD low 5.742842554082166    high 0.239465829277548          DEG low 329.0406407570384    high 13.720381355203804
"""
print("")
print("")
CONDITION = "On-route 1B ZV"

N2 = all_paths_trim[(all_paths_trim['Nest'] == NEST2) & (all_paths_trim['Condition'] == CONDITION)]

print(CONDITION)
print("N2")
low, up = circ_mean_ci(np.deg2rad(N2['FinalPointRel2Nest']), method = METHOD)
#print(f"RAD low {low}    high {up}          DEG low {np.rad2deg(low)}    high {np.rad2deg(up)}")
"""
On-route 1B ZV
N2
RAD low 6.157426245686237    high 0.47388036513313203          DEG low 352.79453654090486    high 27.151344916246877
"""

print("")
print("")
CONDITION = "On-route 1 ZV"

N1 = all_paths_trim[(all_paths_trim['Nest'] == NEST1) & (all_paths_trim['Condition'] == CONDITION)]
N2 = all_paths_trim[(all_paths_trim['Nest'] == NEST2) & (all_paths_trim['Condition'] == CONDITION)]

print("")
print("")
print(CONDITION)
print("N1")
low, up = circ_mean_ci(np.deg2rad(N1['FinalPointRel2Nest']), method = METHOD)
#print(f"RAD low {low}    high {up}         DEG low {np.rad2deg(low)}    high {np.rad2deg(up)}")


print("N2")
low, up = circ_mean_ci(np.deg2rad(N2['FinalPointRel2Nest']), method = METHOD)
#print(f"RAD low {low}    high {up}          DEG low {np.rad2deg(low)}    high {np.rad2deg(up)}")
"""
On-route 1 ZV
N1
RAD low 5.727418555445912    high 0.44295353568380946         DEG low 328.1569107319654    high 25.37936811507979
N2
RAD low 4.946370867882305    high 0.41897120446794744          DEG low 283.4061746361182    high 24.00528175352605
"""
print("")
print("")
CONDITION = "Route 0m ZV"

N2 = all_paths_trim[(all_paths_trim['Nest'] == NEST2) & (all_paths_trim['Condition'] == CONDITION)]
print(CONDITION)
print("N2")
low, up = circ_mean_ci(np.deg2rad(N2['FinalPointRel2Nest']), method = METHOD)
#print(f"RAD low {low}    high {up}          DEG low {np.rad2deg(low)}    high {np.rad2deg(up)}")
"""
Route 0m ZV
N2
RAD low 0.19342492253978172    high 1.201268318178629          DEG low 11.08243171417436    high 68.82760469441395
"""
print("")
print("")
CONDITION = "On-route 2 ZV"

N1 = all_paths_trim[(all_paths_trim['Nest'] == NEST1) & (all_paths_trim['Condition'] == CONDITION)]
N2 = all_paths_trim[(all_paths_trim['Nest'] == NEST2) & (all_paths_trim['Condition'] == CONDITION)]
print(CONDITION)
print("N1")
low, up = circ_mean_ci(np.deg2rad(N1['FinalPointRel2Nest']), method = METHOD)
#print(f"RAD low {low}    high {up}         DEG low {np.rad2deg(low)}    high {np.rad2deg(up)}")
"""
On-route 2 ZV
N1
RAD low 1.217761560856374    high 2.7069664813580623         DEG low 69.77259789033378    high 155.0977546651958
"""


print("")
print("")
CONDITION = "Unfamiliar ZV"

N1 = all_paths_trim[(all_paths_trim['Nest'] == NEST1) & (all_paths_trim['Condition'] == CONDITION)]
N2 = all_paths_trim[(all_paths_trim['Nest'] == NEST2) & (all_paths_trim['Condition'] == CONDITION)]
# M1
print("")
print(CONDITION)
print("N1")
low, up = circ_mean_ci(np.deg2rad(N1['FinalPointRel2Nest']), method = METHOD)
#print(f"RAD low {low}    high {up}         DEG low {np.rad2deg(low)}    high {np.rad2deg(up)}")

print("N2")
low, up = circ_mean_ci(np.deg2rad(N2['FinalPointRel2Nest']), method = METHOD)
#print(f"RAD low {low}    high {up}          DEG low {np.rad2deg(low)}    high {np.rad2deg(up)}")
"""
Unfamiliar ZV
N1
RAD low 0.5469378797458031    high 2.141119391938677         DEG low 31.33723216526827    high 122.67710459170333
N2
RAD low 0.49244737902083546    high 1.8734333445188014          DEG low 28.21515645017307    high 107.33982384000564
"""

"""CONDITION = "Unfamiliar FV"

N1 = all_paths_trim[(all_paths_trim['Nest'] == NEST1) & (all_paths_trim['Condition'] == CONDITION)]
N2 = all_paths_trim[(all_paths_trim['Nest'] == NEST2) & (all_paths_trim['Condition'] == CONDITION)]
# M1
print("")
print(CONDITION)
print("N1")
low, up = circ_mean_ci(np.deg2rad(N1['FinalPointRel2Nest']), method ='dispersion')
print(f"RAD low {low}    high {up}         DEG low {np.rad2deg(low)}    high {np.rad2deg(up)}")
print("")
print("N2")
low, up = circ_mean_ci(np.deg2rad(N2['FinalPointRel2Nest']), method ='dispersion')
print(f"RAD low {low}    high {up}          DEG low {np.rad2deg(low)}    high {np.rad2deg(up)}")"""


CONDITION = "Unfamiliar ZV 2"

N2 = all_paths_trim[(all_paths_trim['Nest'] == NEST2) & (all_paths_trim['Condition'] == CONDITION)]
# M1
print("")
print(CONDITION)
print("N2")
low, up = circ_mean_ci(np.deg2rad(N2['FinalPointRel2Nest']), method = METHOD)
#print(f"RAD low {low}    high {up}          DEG low {np.rad2deg(low)}    high {np.rad2deg(up)}")
"""
Unfamiliar ZV 2
N2
RAD low 4.165859300865165    high 5.643839349828841          DEG low 238.68615598489376    high 323.36817499505116
"""

CONDITION = "Unfamiliar ZV 3"

N2 = all_paths_trim[(all_paths_trim['Nest'] == NEST2) & (all_paths_trim['Condition'] == CONDITION)]
# M1
print("")
print(CONDITION)
print("N2")
low, up = circ_mean_ci(np.deg2rad(N2['FinalPointRel2Nest']), method = METHOD)
#print(f"RAD low {low}    high {up}          DEG low {np.rad2deg(low)}    high {np.rad2deg(up)}")
"""
Unfamiliar ZV 3
N2
RAD low 5.064416111330999    high 0.5008306931291999          DEG low 290.1696688773227    high 28.695484966914833
"""
