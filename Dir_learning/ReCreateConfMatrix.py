import pandas as pd
import numpy as np
import ast
from plottingP3Direction import plot_confusion

def print_best_sims(df, threshold, thresholdMetric = "Mean_TESTAccBase", title="RoughPerformance"):
    print(df[thresholdMetric])
    #df[thresholdMetric] = ast.literal_eval(df[thresholdMetric])[0]
    #df["mean_TESTAccBase"] = (df[thresholdMetric].map(float)).explode().groupby(level=0).mean()
    #print(type(df["mean_TESTAccBase"]))
    #filtered_df = df[df["mean_TESTAccBase"] >= threshold]
    #failed_df = df[df["mean_TESTAccBase"] < threshold]
    #filtered_performace = filtered_df[['model_name', 'resolution','seed',thresholdMetric]].copy()
    #failed_perfermance = failed_df[['model_name', 'resolution', 'seed', thresholdMetric]]
    #return filtered_performace, failed_perfermance
    return "a", "b"

path = "C:/Users/frogl/Documents/P3/R3/" 
path7c = "7c3l/R3_7c3l_300E_1e-4_ADAM_R3/"

csv_7c_452 = "7c3l_[452, 144].csv"
csv_7c_226 = "7c3l_[226, 72].csv"
csv_7c_113 = "7c3l_[113, 36].csv"
#csv_7c_57 = "7c3l_[57, 18].csv"

df_7c_452 = pd.read_csv(path+path7c+csv_7c_452)
df_7c_226 = pd.read_csv(path+path7c+csv_7c_226)
df_7c_113 = pd.read_csv(path+path7c+csv_7c_113)
#df_7c_57 = pd.read_csv(path+path7c+csv_7c_57)
#print(df_7c_452.head(2))
print(list(df_7c_452))
#print(df_7c_452["TESTAccBase"])
def confPerSim(df):
    for row in range(len(df)):
        sim = df.iloc[row]
        title = f"{sim['model_name']}_{sim['resolution']}_{sim['seed']}"
        #filtered_sim = sim[['model_name', 'resolution', 'test_predict', 'test_labels']]
        sim["test_predict"] = ast.literal_eval(sim["test_predict"])
        sim["test_labels"] = ast.literal_eval(sim["test_labels"] )
        #print(filtered_sim)
        #print(list(sim))
        # predictions:list, actual:list, title:str, run_name:str,save_location =None
        good_sims, bad_sims = print_best_sims(sim, 30, thresholdMetric="TESTAccBase")
        print("TESTPREDICT:    ",sim["test_predict"], type(sim['test_predict']), type(sim["test_predict"][0]))
        #test_predict = ast.literal_eval(sim["test_predict"])
        #test_labels = ast.literal_eval(sim["test_labels"] )
        #print(test_labels[0])
        plot_confusion(predictions=sim["test_predict"], actual=sim["test_labels"], title=title, run_name="")
        
        

confPerSim(df_7c_452)
#confPerSim(df_7c_226)
#confPerSim(df_7c_113)
