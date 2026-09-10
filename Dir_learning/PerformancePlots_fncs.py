import pandas as pd
import numpy as np
import os
import seaborn as sns
import ast
import matplotlib.pyplot as plt

from P3_SimulationData_Combined import df_all_all_everything


def print_best_sims(df, threshold, thresholdMetric = "Mean_TESTAccBase", title="RoughPerformance"):
    #df_10c8c_226["TESTAccBase"] = df_10c8c_226["TESTAccBase"].apply(lambda x: [float(i) for i in ast.literal_eval(x)])
    df["Mean_TESTAccBase"] = (df['TESTAccBase'].map(ast.literal_eval)).explode().groupby(level=0).mean()
    df["Mean_TESTAccPeakDist"] = (df['TESTAccPeakDist'].map(ast.literal_eval)).explode().groupby(level=0).mean()

    filtered_df = df[df[thresholdMetric] >= threshold]
    failed_df = df[df[thresholdMetric] < threshold]
    #print(list(filtered_df_10c8c_226))
    #print(filtered_df[['model_name','seed','Mean_TESTAccBase']])
    #filtered_performace = filtered_df[['model_name', 'resolution','seed','Mean_TESTAccBase', 'Mean_TESTAccPeakDist']].copy()
    #failed_perfermance = failed_df[['model_name', 'resolution', 'seed', 'Mean_TESTAccBase', 'Mean_TESTAccPeakDist']]
    #filtered_performace.to_csv(f"C:/Users/frogl/Documents/P3/R3/{title}.csv")
    #failed_perfermance.to_csv(f"C:/Users/frogl/Documents/P3/R3/{title}_FAILED.csv")
    return filtered_df, failed_df #filtered_performace, failed_perfermance


def print_all_sims(df, threshold, thresholdMetric = "Mean_TESTAccBase", title="RoughPerformance"):
    usedf = df.copy()
    filtered_performace = usedf[['model_name', 'resolution', 'seed', 'Mean_TESTAccBase', 'Mean_TESTAccPeakDist']]
    #filtered_performace.to_csv(f"C:/Users/frogl/Documents/P3/R3/{title}.csv")
    #failed_perfermance.to_csv(f"C:/Users/frogl/Documents/P3/R3/{title}_FAILED.csv")
    return filtered_performace#, failed_perfermance


def P3PerformancePlot(df, accuracy_measure1, accuracy_measure2=None, accuracy_measure3=None):
    example_df = df#.drop(['Date'], axis=1)

    df[accuracy_measure1] = df[accuracy_measure1].apply(lambda x: [float(i) for i in ast.literal_eval(x)])
    av_m1 ="Av_"+str(accuracy_measure1)
    example_df[av_m1] = df[accuracy_measure1].apply(np.mean)
    
    g=sns.FacetGrid(example_df, col='resolution',  hue = 'lr', margin_titles=True, legend_out=True) # row ='scheduler value',
    g.map_dataframe(sns.boxplot, "model_name", av_m1, order = ["10c4l","8c3l", "7c3l", "6c3l", "4c3l", "3c2l", "2c2l"])



def twoPhasePerfPlot(df, df2, accuracy_measure1):
    GoodSims_df = df.copy()#.drop(['Date'], axis=1)
    AllSims_df = df2.copy()
    
    #df[accuracy_measure1] = df[accuracy_measure1].apply(lambda x: [float(i) for i in ast.literal_eval(x)])
    av_m1 ="Av_"+str(accuracy_measure1)
    mapping ={'[452, 144]': '452 X 144', '[226, 72]': '226 X 72', '[113, 36]' : '113 X 36','[57, 18]' : '57 X 18','[29, 9]' : '29 X 9'}
    
    GoodSims_df[av_m1] = df[accuracy_measure1].apply(np.mean)
    GoodSims_df['resolution'] = GoodSims_df['resolution'].map(mapping)
    
    AllSims_df[av_m1] = df2[accuracy_measure1].apply(np.mean)
    AllSims_df['resolution'] = AllSims_df['resolution'].map(mapping)
    

    #df[accuracy_measure1] = df[accuracy_measure1].apply(lambda x: [float(i) for i in ast.literal_eval(x)])
    #df2[accuracy_measure1] = df2[accuracy_measure1].apply(lambda x: [float(i) for i in ast.literal_eval(x)])
    
    g=sns.FacetGrid(GoodSims_df, col='resolution',  hue = 'model_name', margin_titles=True, legend_out=True, col_wrap=3) # row ='scheduler value',
    
    for resolution, ax in g.axes_dict.items():
        subset = AllSims_df[AllSims_df['resolution'] == resolution]
        sns.boxplot(data=subset, x="model_name", y=av_m1,color="0.99", linewidth=1, ax=ax, order = ["8c3l", "7c3l", "6c3l", "4c3l", "3c2l", "2c2l"])
    g.map_dataframe(sns.boxplot, "model_name", av_m1, order = ["8c3l", "7c3l", "6c3l", "4c3l", "3c2l", "2c2l"])
    
    if accuracy_measure1 == "Mean_TESTAccBase":
        g.map(plt.axhline, y=30, ls='--', c='lightcoral') # palevioletred
        y_label = "Rough Accuracy"
    elif accuracy_measure1 == "Mean_TESTAccPeakDist":
        y_label = "Peak Distance"
    else:
        y_label=""
        print(f"accuracy_measure1 {accuracy_measure1}")
    g.set_axis_labels(x_var="Model Name", y_var=y_label)

    


def P3_nonRandomPerformancePlot(df, accuracy_measure1, accuracy_measure2=None, accuracy_measure3=None):
    GoodSims_df = df.copy()#.drop(['Date'], axis=1)

    mapping ={'[452, 144]': '452 X 144', '[226, 72]': '226 X 72', '[113, 36]' : '113 X 36','[57, 18]' : '57 X 18','[29, 9]' : '29 X 9'}
    GoodSims_df['resolution'] = GoodSims_df['resolution'].map(mapping)   
    print(GoodSims_df['resolution'].head(2))
    #GoodSims_df['model_name'] = GoodSims_df['model_name'].replace({'[452, 144]': '452 X 144', '[226, 72]': '226 X 72', '[113, 36]' : '113 X 36','[57, 18]' : '57 X 18','[29, 9]' : '29 X 9'})


    #df[accuracy_measure1] = df[accuracy_measure1].apply(lambda x: [float(i) for i in ast.literal_eval(x)])
    av_m1 ="Av_"+str(accuracy_measure1)
    GoodSims_df[av_m1] = df[accuracy_measure1].apply(np.mean)

    if accuracy_measure1 == "Mean_TESTAccBase":
            ylab = "Mean Rough Accuracy (%)"
    
    g=sns.FacetGrid(GoodSims_df, col='resolution', hue ='model_name', margin_titles=True, legend_out=True, col_wrap=3) # row ='scheduler value',
    g.map_dataframe(sns.boxplot, "model_name", av_m1, order = ["8c3l", "7c3l", "6c3l", "4c3l", "3c2l", "2c2l"])
    for ax in g.axes.flat:
        #ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha='right')
        ax.tick_params(axis='x', rotation=45, labelsize=10)
    #g.set_ylabels(ylab)
    g.set_xlabels('Model')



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
    labs = ["452 X 144", "226 X 72", "113 X 36", "57 X 18", "29 X 9", "15 X 5", "8 X 3"]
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


def get_20(df):
    modelnames = ['2c2l', '3c2l', '4c3l', '6c3l', '7c3l', '8c3l']#, '10c4l']
    resolutions = ['[452, 144]', '[226, 72]', '[113, 36]', '[57, 18]', '[29, 9]','[15, 5]',]#, '[15, 5]', '[8, 3]']

    dic = {'model_name':[],'resolution':[],'seed':[],'Mean_TESTAccBase':[], 'Mean_TESTAccPeakDist':[]}
    dataframe = pd.DataFrame.from_dict(dic)
    all_20 = pd.DataFrame({'A':[]})
    all_20 = all_20.drop('A', axis=1)

    for model in modelnames:
        for res in resolutions:
            i = 0
            j = 20
            usedf = df[(df['model_name']==model)&(df['resolution']==res)]
            while i < min(j, len(usedf)):
                #print(i, len(usedf))
                newrow = {'model_name':[usedf['model_name'].iloc[i]],'resolution':[usedf['resolution'].iloc[i]],'seed':[usedf['seed'].iloc[i]],'Mean_TESTAccBase':[usedf['Mean_TESTAccBase'].iloc[i]], 'Mean_TESTAccPeakDist':[usedf['Mean_TESTAccPeakDist'].iloc[i]]}
                #newrow = usedf.iloc[i].copy()
                dataframe = pd.concat([dataframe, pd.DataFrame(newrow)], ignore_index=True)
                i += 1
    return dataframe


def get_samples(df, threshold=25):
    modelnames = ['2c2l', '3c2l', '4c3l', '6c3l', '7c3l', '8c3l']#, '10c4l']
    resolutions = ['[452, 144]', '[226, 72]', '[113, 36]', '[57, 18]', '[29, 9]','[15, 5]',]#, '[15, 5]', '[8, 3]']

    dic = {'model_name':[],'resolution':[],'seed':[],'Mean_TESTAccBase':[], 'Mean_TESTAccPeakDist':[]}
    dataframe = pd.DataFrame.from_dict(dic)
    all_20 = pd.DataFrame({'A':[]})
    all_20 = all_20.drop('A', axis=1)
    samples = []
    for model in modelnames:
        for res in resolutions:
            i = 0
            j = 2
            usedf = df[(df['model_name']==model)&(df['resolution']==res)]

            l = 0
            #print(np.mean(np.array(ast.literal_eval(usedf['TESTAccBase'].iloc[0]))))
            while l < len(usedf):
                #print(np.mean(np.array(ast.literal_eval(usedf['TESTAccBase'].iloc[l]))))
                if np.mean(np.array(ast.literal_eval(usedf['TESTAccBase'].iloc[l]))) > threshold:
                    model_name= usedf['model_name'].iloc[l]
                    #print(model_name, type(model_name))
                    epochs = usedf['Current_Epoch'].iloc[l]
                    resolution = usedf['resolution'].iloc[l]
                    seed = usedf['seed'].iloc[l]
                    #print(usedf['TESTAccBase'].iloc[l])
                    
                    l = len(usedf)
                else:
                    l +=1
            #except:
            #continue
            #print("could not find above threshold sample")
            #model_name= usedf['model_name'].iloc[0]
            #epochs = usedf['Current_Epoch'].iloc[0]
            #resolution = usedf['resolution'].iloc[0]
            #seed = usedf['seed'].iloc[0]
            name = f"{model_name}_{epochs}E_1e-4_ADAM_{resolution}_{resolution}_0.0001_NoSched_{seed}_MSE.pkl"
            samples.append(name)
    return samples





def get_means(df):
    modelnames = ['2c2l', '3c2l', '4c3l', '6c3l', '7c3l', '8c3l']#, '10c4l']
    resolutions = ['[452, 144]', '[226, 72]', '[113, 36]', '[57, 18]', '[29, 9]', '[15, 5]',]#, '[15, 5]', '[8, 3]']

    dic = {'model_name':[],'resolution':[],'seed':[],'Mean_TESTAccBase':[], 'Mean_TESTAccPeakDist':[]}
    dataframe = pd.DataFrame.from_dict(dic)
    all_20 = pd.DataFrame({'A':[]})
    all_20 = all_20.drop('A', axis=1)

    for model in modelnames:
        for res in resolutions:
            i = 0
            
            usedf = df[(df['model_name']==model)&(df['resolution']==res)]
            j = len(usedf)
            while i < min(j, len(usedf)):
                #print(i, len(usedf))
                newrow = {'model_name':[usedf['model_name'].iloc[i]],'resolution':[usedf['resolution'].iloc[i]],'seed':[usedf['seed'].iloc[i]],'Mean_TESTAccBase':[usedf['Mean_TESTAccBase'].iloc[i]], 'Mean_TESTAccPeakDist':[usedf['Mean_TESTAccPeakDist'].iloc[i]]}
                #newrow = usedf.iloc[i].copy()
                dataframe = pd.concat([dataframe, pd.DataFrame(newrow)], ignore_index=True)
                i += 1
    return dataframe



def count_sims(df, sf):
    modelnames = ['2c2l', '3c2l', '4c3l', '6c3l', '7c3l', '8c3l', '10c4l']
    resolutions = ['[452, 144]', '[226, 72]', '[113, 36]', '[57, 18]', '[29, 9]', '[15, 5]', '[8, 3]']
    for model in modelnames:
        for res in resolutions:
            print(f"{model}   {res} {sf}   Count: {((df['model_name'] == model) & (df['resolution'] == res)).sum()}")

fig_dir = "C:/Users/frogl/Documents/P3/figs/"

