
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from PerformancePlots_fncs import print_best_sims, get_20,print_all_sims,get_means,P3_nonRandomPerformancePlot, twoPhasePerfPlot
from P3_SimulationData_Combined import df_all_all_everything

non_random, failed_perfermance = print_best_sims(df_all_all_everything, 30, title="RoughPerformance4")

#count_sims(non_random, sf="Learned")
#count_sims(failed_perfermance, sf="Failed")

fig_dir = "C:/Users/frogl/OneDrive/Desktop/P3_plots/"


print(non_random.head())
#non_random_minus = non_random[non_random['resolution'] != '[15, 5]']
non_random_minus = non_random[non_random['model_name'] != '10c4l']



# 20 sims
all_20Sims = get_20(non_random_minus)
#print('here comes the 20s')
#print(all_20Sims.head(10))
#count_sims(all_20Sims, sf="Succsess")

#P3_nonRandomPerformancePlot(all_20Sims, "Mean_TESTAccBase")
#plt.savefig(fig_dir+"NonRand_20Each_0707.png", dpi=500)
#plt.show()

#all_20Sims.to_csv("C:/Users/frogl/Documents/P3/twentySims2.csv")
#P3_nonRandomPerformancePlot(all_20Sims, "Mean_TESTAccPeakDist")
#plt.savefig(fig_dir+"NonRand_peakDist_20Each_0707.png", dpi=500)
#plt.show()



# All sims include random tests
filtered_all = print_all_sims(df_all_all_everything, threshold=0)
filtered_all_metrics = get_means(filtered_all)
"""P3_nonRandomPerformancePlot(filtered_all_metrics, "Mean_TESTAccBase")
plt.savefig(fig_dir+"allIncRand_090926.png", dpi=500)
plt.show()"""


#P3_nonRandomPerformancePlot(filtered_all_metrics, "Mean_TESTAccPeakDist")
#plt.savefig(fig_dir+"allIncRand_peakDist_1307.png", dpi=500)
#plt.show()

# all plot ?
twoPhasePerfPlot(df = all_20Sims, df2 = filtered_all_metrics, accuracy_measure1 = "Mean_TESTAccBase")
plt.savefig(fig_dir+"allIncRand_MRTestAcc_090926.png", dpi=500)
plt.show()

twoPhasePerfPlot(df = all_20Sims, df2 = filtered_all_metrics, accuracy_measure1 = "Mean_TESTAccPeakDist")
plt.savefig(fig_dir+"allIncRand_MeanPeakDist_090926.png", dpi=500)
plt.show()
 







# df_10c8c_226
#P3PerformancePlot(df_10c8c_226, "TESTAccBase")
#plt.savefig(fig_dir+"AllRes_TESTAccBase")
#plt.show()
"""
# Performance for all models. facet split by image resolution
P3PerformancePlot(non_random, "TESTAccBase")
#plt.savefig(fig_dir+"AllRes_TESTAccBase")
plt.show()"""


# Performance for all models. facet split by image resolution
#P3_nonRandomPerformancePlot(non_random_minus, "Mean_TESTAccBase")
#plt.savefig(fig_dir+"AllnonRand_TESTAccBase_060726.png", dpi=500)
#plt.show()


#P3PerformancePlot(df_all, "TESTAccMSE")
#plt.savefig(fig_dir+"AllRes_TESTAccMSE")
#plt.show()

#P3PerformancePlot(df_all, "TESTAccMAE")
#plt.savefig(fig_dir+"AllRes_TESTAccMAE")
#plt.show()

#P3PerformancePlot(df_all, "TESTAccPeakDist")
#plt.savefig(fig_dir+"AllRes_TESTAccPeakDist")
#plt.show()


# Performance for single model. one cel. image resolution along x axis
# 10C
"""P3ModelPerformancePlot(all_10c, "TESTAccBase")
plt.savefig(fig_dir+"8c/"+"TESTAccBase", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_10c, "TESTAccMSE")
plt.savefig(fig_dir+"10c/"+"TESTAccMSE", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_10c, "TESTAccMAE")
plt.savefig(fig_dir+"10c/"+"TESTAccMAE", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_10c, "TESTAccPeakDist")
plt.savefig(fig_dir+"10c/"+"TESTAccPeakDist", dpi=500,  bbox_inches="tight")
plt.show()
"""

# Performance for single model. one cel. image resolution along x axis
# 8C
"""P3ModelPerformancePlot(all_8c, "TESTAccBase")
plt.savefig(fig_dir+"8c/"+"TESTAccBase", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_8c, "TESTAccMSE")
plt.savefig(fig_dir+"8c/"+"TESTAccMSE", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_8c, "TESTAccMAE")
plt.savefig(fig_dir+"8c/"+"TESTAccMAE", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_8c, "TESTAccPeakDist")
plt.savefig(fig_dir+"8c/"+"TESTAccPeakDist", dpi=500,  bbox_inches="tight")
plt.show()"""

# 7C
"""P3ModelPerformancePlot(all_7c, "TESTAccBase")
plt.savefig(fig_dir+"7c/"+"TESTAccBase", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_7c, "TESTAccMSE")
plt.savefig(fig_dir+"7c/"+"TESTAccMSE", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_7c, "TESTAccMAE")
plt.savefig(fig_dir+"7c/"+"TESTAccMAE", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_7c, "TESTAccPeakDist")
plt.savefig(fig_dir+"7c/"+"TESTAccPeakDist", dpi=500,  bbox_inches="tight")
plt.show()"""





"""# 6C
P3ModelPerformancePlot(all_6c, "TESTAccBase")
plt.savefig(fig_dir+"6c/"+"TESTAccBase", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_6c, "TESTAccMSE")
plt.savefig(fig_dir+"6c/"+"TESTAccMSE", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_6c, "TESTAccMAE")
plt.savefig(fig_dir+"6c/"+"TESTAccMAE", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_6c, "TESTAccPeakDist")
plt.savefig(fig_dir+"6c/"+"TESTAccPeakDist", dpi=500,  bbox_inches="tight")
plt.show()


# 4c
P3ModelPerformancePlot(all_4c, "TESTAccBase")
plt.savefig(fig_dir+"4c/"+"TESTAccBase", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_4c, "TESTAccMSE")
plt.savefig(fig_dir+"4c/"+"TESTAccMSE", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_4c, "TESTAccMAE")
plt.savefig(fig_dir+"4c/"+"TESTAccMAE", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_4c, "TESTAccPeakDist")
plt.savefig(fig_dir+"4c/"+"TESTAccPeakDist", dpi=500,  bbox_inches="tight")
plt.show()


# 3c
P3ModelPerformancePlot(all_3c, "TESTAccBase")
plt.savefig(fig_dir+"3c/"+"TESTAccBase", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_3c, "TESTAccMSE")
plt.savefig(fig_dir+"3c/"+"TESTAccMSE", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_3c, "TESTAccMAE")
plt.savefig(fig_dir+"3c/"+"TESTAccMAE", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_3c, "TESTAccPeakDist")
plt.savefig(fig_dir+"3c/"+"TESTAccPeakDist", dpi=500,  bbox_inches="tight")
plt.show()


# 2c
P3ModelPerformancePlot(all_2c, "TESTAccBase")
plt.savefig(fig_dir+"2c/"+"TESTAccBase", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_2c, "TESTAccMSE")
plt.savefig(fig_dir+"2c/"+"TESTAccMSE", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_2c, "TESTAccMAE")
plt.savefig(fig_dir+"2c/"+"TESTAccMAE", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_2c, "TESTAccPeakDist")
plt.savefig(fig_dir+"2c/"+"TESTAccPeakDist", dpi=500,  bbox_inches="tight")
plt.show()"""


"""
# 10C
P3ModelPerformancePlot(all_10c, "TESTAccBase")
plt.savefig(fig_dir+"10c/"+"TESTAccBase", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_10c, "TESTAccMSE")
plt.savefig(fig_dir+"10c/"+"TESTAccMSE", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_10c, "TESTAccMAE")
plt.savefig(fig_dir+"10c/"+"TESTAccMAE", dpi=500,  bbox_inches="tight")
plt.show()

P3ModelPerformancePlot(all_10c, "TESTAccPeakDist")
plt.savefig(fig_dir+"10c/"+"TESTAccPeakDist", dpi=500,  bbox_inches="tight")
plt.show()"""
