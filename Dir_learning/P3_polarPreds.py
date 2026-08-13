import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import ast
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots


# C:\Users\frogl\LecunBackup_repo\AntvisBackup\Dir_learning\P3_SimDataReTest.py
# C:\Users\frogl\LecunBackup_repo\AntvisBackup\Dir_learning\P3_polarPreds.py
#from P3_SimulationData_Combined import df_all_all_everything#, non_random #df_all, all_10c, all_8c, all_7c, all_6c, all_4c, all_3c, all_2c

#from P3_SimDataReTest import df_ReTestResults
#from PerformancePlots_show import non_random
#from sklearn.preprocessing import MinMaxScaler, StandardScaler



def max_normalize(p):
    p = np.asarray(p, dtype=float)
    return p / p.max()

def minmax_normalize(p):
    p = np.asarray(p, dtype=float)
    return (p - p.min()) / (p.max() - p.min())

def peak_normalize(p):
    p = np.asarray(p, dtype=float)
    return p / p.max()


def plot_pred_polar_base(preds, targets, num_samples=5, runname="", save_loc=""):
    label_colour = "#A99AC1"
    pred_colour = "#E8735F"
    print("preds        ",type(preds), len(preds))
    print("targets      ",type(targets), len(targets))
    #Attempt 1 and 2
    fig, axarr = plt.subplots(nrows= num_samples, ncols=1, figsize=(6.4, num_samples*2), subplot_kw={'projection':'polar'})
    predictions_scaled = [p / np.sqrt(np.sum(p**2)) for p in preds]
    targets_scaled = [l / np.sqrt(np.sum(l**2)) for l in targets]
    index = [i for i in range(360)]
    index = np.deg2rad(index)   
    
    for i in range(0, num_samples):
        labels = targets_scaled[i]
        predictions = predictions_scaled[i]

        axarr[i].scatter(index,labels, alpha=0.3,c=label_colour)
        axarr[i].scatter(index,predictions, alpha=0.3,c=pred_colour) # fine  # theta # R2N

    
    axarr[0].set_thetagrids(range(0, 360, 90), labels=['0°', '90°', '180°', ''])
    axarr[1].set_thetagrids(range(0, 360, 90), labels=['0°', '', '180°', ''])
    axarr[2].set_thetagrids(range(0, 360, 90), labels=['0°', '', '180°', ''])
    axarr[3].set_thetagrids(range(0, 360, 90), labels=['0°', '', '180°', ''])
    axarr[4].set_thetagrids(range(0, 360, 90), labels=['0°', '', '180°', '270°'])

    from matplotlib.lines import Line2D
    legend_elements = [
        Line2D(
            [0], [0],
            marker='o',   # <-- your letter here
            color='none',
            markerfacecolor=label_colour, markeredgecolor=label_colour,
            markeredgewidth=0.1,
            markersize=8,
            label='Target'),

        Line2D(
            [0], [0],
            marker='8',   # <-- your letter here
            color='none',
            markerfacecolor=pred_colour, markeredgecolor=pred_colour,
            markeredgewidth=0.1,
            markersize=8,
            label='Prediction'),
    ]
    fig.legend(handles=legend_elements,bbox_to_anchor= (0.25, 0.45, 0.5, 0.5), # (x, y, width, height)
            frameon=True, fontsize=10, labelspacing=1, borderpad=0.001)
    fig.suptitle(runname)    
    #plt.savefig(f"{save_loc}PolarPreds_{runname}.jpg", dpi=500, bbox_inches='tight')
    #plt.show()
    #fig.show()

def plot_pred_polar(preds, targets, fig=None, num_samples=5, runname="", save_loc=""):
    label_colour = "#4C2EF4"
    pred_colour = "red"
    # Attempt 3. Plotly
    #if fig == None:
    fig = make_subplots(rows=num_samples, cols=1, specs=[[{'type':'polar'}] for _ in range(num_samples)],
                            vertical_spacing=0.06)
        
    predictions_scaled = [p / np.sqrt(np.sum(p**2)) for p in preds]
    targets_scaled = [l / np.sqrt(np.sum(l**2)) for l in targets]
    predictions_scaled = peak_normalize(predictions_scaled)
    targets_scaled = peak_normalize(targets_scaled)
    #predictions_scaled = max_normalize(preds)
    #targets_scaled = max_normalize(targets)
    #print(predictions_scaled)
    #print(len(predictions_scaled), type(predictions_scaled))

    index = [i for i in range(360)]
    #index = np.deg2rad(index)   

    for i in range(0, num_samples):
        labels = targets_scaled[i]
        predictions = predictions_scaled[i]
        #print(labels, type(labels), len(labels))

        fig.add_trace(go.Scatterpolar(r=labels, theta=index, 
                                      mode='lines',fill='toself',line=dict(color=label_colour, width=1.5),
                                      fillcolor=label_colour, opacity=0.5, name="Target", legendgroup='target',
                                      showlegend=(i==0)), row=i+1, col=1)
        fig.add_trace(go.Scatterpolar(
            r=predictions, theta=index,
            mode='lines',
            fill='toself',
            line=dict(color=pred_colour, width=1.5),
            fillcolor=pred_colour,
            opacity=0.5,
            name='Prediction',
            legendgroup='prediction',
            showlegend=(i == 0)
        ), row=i+1, col=1)
        # consistent radial scale + hide radial ticks, keep it clean
        polar_layout = dict(
            radialaxis=dict(visible=True, range=[0, 1], showticklabels=False, ticks=''),
            angularaxis=dict(direction='clockwise', rotation=90)
        )
        for j in range(num_samples):
            fig.update_layout(**{f'polar{j+1 if j > 0 else ""}': polar_layout})

        fig.update_layout(
            height=300 * num_samples,
            width=500,
            title_text=runname,
            title_x=0.5,
            showlegend=True,
            legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='center', x=0.5)
        )
        
    #if save_loc:
    # fig.write_image(f"{save_loc}PolarPreds_{runname}.jpg", scale=3)  # requires kaleido
    #fig.show()

import numpy as np

def plot_pred_polar_mpl(preds, targets, fig=None, pred_colour = "red", label_colour="grey",subplot_spec=None, num_samples=5, runname="", theta_label_pad=-3, y_labels=None):
    from matplotlib.gridspec import GridSpec
    import seaborn as sns
    if fig is None:
        fig = plt.figure(figsize=(5, 3 * num_samples))

    if subplot_spec is None:
        gs = GridSpec(nrows=num_samples, ncols=1, figure=fig, hspace=0.7)
    else:
        gs = subplot_spec.subgridspec(nrows=num_samples, ncols=1, hspace=0.5)
    sns.set()
    predictions_scaled = [p / np.sqrt(np.sum(p**2)) for p in preds]
    targets_scaled = [l / np.sqrt(np.sum(l**2)) for l in targets]
    predictions_scaled = peak_normalize(predictions_scaled)
    targets_scaled = peak_normalize(targets_scaled)

    theta = np.deg2rad(np.arange(360))
    axes = []

    for i in range(num_samples):
        ax = fig.add_subplot(gs[i, 0], projection='polar')
        #ax.set_theta_direction(-1)      # clockwise, like your plotly version
        ax.set_theta_offset(np.pi / 2)  # rotation=90 equivalent
        ax.set_ylim(0, 1)
        ax.set_yticklabels([])
        #ax.set_xticklabels(['0', '45', '90', '135', '180', '225', '270', '315'],fontsize=5)
        ax.set_thetagrids(np.arange(0, 360, 45), labels=['0', '45', '90', '135', '180', '225', '270', '315'], fontsize=5)
        ax.tick_params(axis='x', pad=theta_label_pad)
        if y_labels:
            ax.set_ylabel(y_labels[i], fontsize=8, fontdict={'weight': 'bold'}, rotation=0)
            ax.yaxis.set_label_coords(-0.25, 0.45)

        ax.plot(theta, targets_scaled[i], color=label_colour,  alpha=0.5, linewidth=1,
                label="Label" if i == 0 else None)
        ax.fill(theta, targets_scaled[i], color=label_colour)#, alpha=0.5)

        ax.plot(theta, predictions_scaled[i], color=pred_colour, alpha=0.5,  linewidth=1,
                label="Pred" if i == 0 else None)
        ax.fill(theta, predictions_scaled[i], color=pred_colour)


        axes.append(ax)

    #axes[0].legend(loc="upper right", bbox_to_anchor=(3, 1.1), fontsize=8)
    if runname:
        fig.suptitle(runname)

    return fig, axes

def plot_pred_polar_mpl_sing(preds, targets, pred_colour = "red", label_colour="grey",subplot_spec=None, fig=None, runname="", theta_label_pad=-3, y_labels=None):    
    predictions_scaled = [p / np.sqrt(np.sum(p**2)) for p in preds]
    targets_scaled = [l / np.sqrt(np.sum(l**2)) for l in targets]
    predictions_scaled = peak_normalize(predictions_scaled)
    targets_scaled = peak_normalize(targets_scaled)

    theta = np.deg2rad(np.arange(360))
    axes = []

    ax = fig.add_subplot(subplot_spec, projection='polar')
    #ax.set_theta_direction(-1)      # clockwise, like your plotly version
    ax.set_theta_offset(np.pi / 2)  # rotation=90 equivalent
    ax.set_ylim(0, 1)
    ax.set_yticklabels([])
    ax.set_xticklabels(['0', '45', '90', '135', '180', '225', '270', '315'],fontsize=5)
    ax.tick_params(axis='x', pad=theta_label_pad)
    if y_labels:
        ax.set_ylabel(y_labels, fontsize=8, fontdict={'weight': 'bold'}, rotation=0)
        ax.yaxis.set_label_coords(-0.25, 0.45)

    ax.plot(theta, targets_scaled, color=label_colour, linewidth=1) # label="Label" if i == 0 else None)
    ax.fill(theta, targets_scaled, color=label_colour)#, alpha=0.5)

    ax.plot(theta, predictions_scaled, color=pred_colour, linewidth=1) #        label="Pred" if i == 0 else None)
    ax.fill(theta, predictions_scaled, color=pred_colour)
    axes.append(ax)
    if runname:
        fig.suptitle(runname)
    return fig, axes


def ppp(df, modelname, resolution, num_samples=5, save_location=""):
    from plottingP3Direction import plot_predictions
    #print(f"len df    {len(df)}")
    df_plot = df[(df['model_name'] == modelname)&(df['resolution']== resolution)]
    #print(f"len df_plot      {len(df_plot)}")
    print("data extracted...")
    step = 10
    num_samples = min(num_samples, len(df_plot))
    mod = df_plot['model_name'].unique()[0]
    #print(f"mod  {mod.unique()}")

    pr = df_plot['preds'].copy()
    la = df_plot['labs'].copy()

    pr = [ast.literal_eval(p) for p in pr]
    ls = [ast.literal_eval(l) for l in la]
    print(type(ls), len(ls), type(ls[0]), len(ls[0][0]))
    print(type(pr), len(pr), type(pr[0]), len(pr[0][0]))
    
    pr = pr[0]
    ls = ls[0]
    ls = np.array(ls)
    pr = np.array(pr)
    #print(type(ast.literal_eval(pr)))

    res = df_plot['resolution'].unique()[0]
    print(f"{mod} {res}")
    #print("Selection occurred. Sending to plotting function...")
    plot_pred_polar(pr,ls, runname=f"{mod} {res[1:-1]}", save_loc=save_location)
    #preds, targets, peakdists, num_samples=5, runname="", save_loc =""
    plot_predictions(pr,ls,peakdists="", runname=f"{mod} {res[1:-1]}", save_loc=save_location)

def plot_pred_polar_facet(dataframe):
    df = dataframe.copy()
    index = [i for i in range(360)]
    index = np.deg2rad(index)

    import seaborn as sns
    
    df['preds'] = [ast.literal_eval(p) for p in df['preds']]
    df['labs'] = [ast.literal_eval(l) for l in df['labs']]
    preds = df['preds'].iloc[0]#[0]
    labs = df['labs'].iloc[0]#[0]
    print(f"preds len  {len(preds)}")
    #preds =  np.array(preds) / np.linalg.norm(preds)
    #labs = np.array(labs) / np.linalg.norm(labs)
    preds = minmax_normalize(preds)
    labs = minmax_normalize(labs)
    df_plot = pd.DataFrame({
        'preds' : preds,
        'labs' : labs,
        'ind':index,
        "model_name" :df['model_name'],
        "resolution" : df['resolution']
    })
    #print("PRedszz   ",type(df['preds'].iloc[0][0]), len(df['preds'].iloc[0][0]))
    #print([[[p[j]/np.sqrt(np.sum(p[j])) for p in df['preds'].iloc[i]] for j in range(len(df['preds'].iloc[i]))]for i in range(len(df['preds'])-1)])
    #print(df['preds'][0], type(df['preds'][0]), len(df['preds'][0]))
    #predictions_scaled = [[p / np.sqrt(np.sum(p**2)) for p in pr] for pr in df['preds']]
    #targets_scaled = [l / np.sqrt(np.sum(l**2)) for l in df['labs']]
    #targets_scaled = [[(l[i] / np.sqrt(np.sum(l[i]))) for l in df['labs']] for i in range(len(df['labs']))]

    #df['preds'] =[[[pd.Series(p[j] / np.sqrt(np.sum(p[j**2]))) for p in df['preds'].iloc[i]] for j in range(len(df['preds'].iloc[i]))] for i in range(len(df['preds']))]
    #df['labs'] =[[[pd.Series(p[j] / np.sqrt(np.sum(p[j**2]))) for p in df['labs'].iloc[i]] for j in range(len(df['labs'].iloc[i]))] for i in range(len(df['labs']))]
    g = sns.FacetGrid(df_plot, col="model_name", row="resolution", subplot_kws=dict(projection='polar'), #, col_wrap=2
                          height = 4.5, sharex=False, sharey=False, despine=False)
    
    g.map(sns.scatterplot, "ind", "preds") # df['labs'].iloc[0]
    g.map(sns.scatterplot, "ind", "labs") #df['preds'].iloc[0]
    plt.show()
"""
# "C:/Users/frogl/Documents/P3/Practice plots/"
# "C:/Users/frogl/OneDrive/Desktop/TestPlot2.png"
#saveLocation = "C:/Users/frogl/Documents/P3/Figs/PredictionPlots/"
test_saveLoc = "C:/Users/frogl/OneDrive/Desktop/P3_plots/"
ppp(df=df_ReTestResults, modelname="6c3l", resolution='[226, 72]', save_location=test_saveLoc)
#plot_pred_polar_facet(df_ReTestResults)"""
"""reses = ['[452, 144]','[226, 72]','[113, 36]', '[57, 18]']#, '[29, 9]']
#res = "[29, 9]"
for res in reses:
    ppp(df=df_ReTestResults, modelname="2c2l", resolution=res, save_location=saveLocation)
    ppp(df=df_ReTestResults, modelname="3c2l", resolution=res, save_location=saveLocation)
    ppp(df=df_ReTestResults, modelname="4c3l", resolution=res, save_location=saveLocation)
    ppp(df=df_ReTestResults, modelname="6c3l", resolution=res, save_location=saveLocation)
    ppp(df=df_ReTestResults, modelname="7c3l", resolution=res, save_location=saveLocation)
    ppp(df=df_ReTestResults, modelname="8c3l", resolution=res, save_location=saveLocation)"""

# preds, targets, peakdists, num_samples=5, runname="", save_loc =""
#print(df_ReTestResults.head()) save_name = f""

