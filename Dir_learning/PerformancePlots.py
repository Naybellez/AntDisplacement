import pandas as pd
import numpy as np
import os
import seaborn as sns
import ast
import matplotlib.pyplot as plt

from P3_SimulationData import df_all, all_10c, all_8c, all_7c, all_6c, all_4c, all_3c, all_2c
from P3_R2_SimulationData import df_10c8c_226, R2_all

def print_best_sims(df, threshold):
    #df_10c8c_226["TESTAccBase"] = df_10c8c_226["TESTAccBase"].apply(lambda x: [float(i) for i in ast.literal_eval(x)])
    df["Mean_TESTAccBase"] = (df['TESTAccBase'].map(ast.literal_eval)).explode().groupby(level=0).mean()

    filtered_df = df[df['Mean_TESTAccBase'] > threshold]
    #print(list(filtered_df_10c8c_226))
    print(filtered_df[['model_name','seed','Mean_TESTAccBase']])
    filtered_performace = filtered_df[['model_name', 'resolution','seed','Mean_TESTAccBase']].copy()
    #filtered_performace.to_csv("C:/Users/frogl/Documents/P3/RoughPerformance.csv")


def P3PerformancePlot(df, accuracy_measure1, accuracy_measure2=None, accuracy_measure3=None):
    example_df = df#.drop(['Date'], axis=1)

    df[accuracy_measure1] = df[accuracy_measure1].apply(lambda x: [float(i) for i in ast.literal_eval(x)])
    av_m1 ="Av_"+str(accuracy_measure1)
    example_df[av_m1] = df[accuracy_measure1].apply(np.mean)
    
    g=sns.FacetGrid(example_df, col='resolution',  hue = 'lr', margin_titles=True, legend_out=True) # row ='scheduler value',
    g.map_dataframe(sns.boxplot, "model_name", av_m1, order = ["10c4l","8c3l", "7c3l", "6c3l", "4c3l", "3c2l", "2c2l"])



def P3ModelPerformancePlot(df, accuracy_measure1, accuracy_measure2=None, accuracy_measure3=None):
    example_df = df#.drop(['Date'], axis=1)

    df[accuracy_measure1] = df[accuracy_measure1].apply(lambda x: [float(i) for i in ast.literal_eval(x)])

    #df['resolution'] = df['resolution'].apply(ast.literal_eval(df['resolution'])])
    av_m1 ="Av_"+str(accuracy_measure1)
    example_df[av_m1] = df[accuracy_measure1].apply(np.mean)
    
    #g=sns.FacetGrid(example_df,   hue = 'lr', margin_titles=True, legend_out=True) # row ='scheduler value', col='resolution',
    
    #g.map_dataframe(sns.boxplot, "resolution", av_m1)#, order = ["8c3l", "7c3l", "6c3l", "4c3l", "3c2l", "2c2l"])#
    g = sns.boxplot(data =df, x = "resolution", y = av_m1)

    #g.set_xticks(range(len(av_m1)))
    labs = ["452, 144", "226, 72", "113, 36", "57, 18", "29, 9", "15, 5", "8, 3"]
    g.set_xticks(range(len(labs)), labs, rotation = 45)
    if accuracy_measure1 == "TESTAccBase":
        ylab = "Accuracy"
    elif accuracy_measure1 == "TESTAccMSE":
        ylab = "MSE Error"
    elif accuracy_measure1 == "TESTAccMAE":
        ylab = "MAE Error"
    elif accuracy_measure1 =="TESTAccPeakDist":
        ylab = "Peak Distance"

    g.set_ylabel(ylab)
    g.set_xlabel('Image Resolution')

    plt.title(df['model_name'].unique()[0])

fig_dir = "C:/Users/frogl/Documents/P3/figs/"

df_all_all_everything = pd.concat([df_all, R2_all], ignore_index=True)
print_best_sims(df_all_all_everything, 30)


# df_10c8c_226
#P3PerformancePlot(df_10c8c_226, "TESTAccBase")
#plt.savefig(fig_dir+"AllRes_TESTAccBase")
#plt.show()

"""# Performance for all models. facet split by image resolution
P3PerformancePlot(df_all, "TESTAccBase")
#plt.savefig(fig_dir+"AllRes_TESTAccBase")
plt.show()"""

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
