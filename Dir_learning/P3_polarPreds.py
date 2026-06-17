import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from PerformancePlots import df_all, all_10c, all_8c, all_7c, all_6c, all_4c, all_3c, all_2c


def plot_pred_polar(preds, targets, num_samples=5, runname="", save_loc =""):

    fig = plt.figure(figsize=(15, 20))  
    axarr = fig.add_subplot(projection='polar')

    preds = np.array(preds)
    labs = np.array(targets)
    
    index = [i for i in range(360)]
    index = np.deg2rad(index)
    
    axarr.scatter(index,labs, alpha=0.3,c='dimgray')
    axarr.scatter(index,preds, alpha=0.3,c='red') # fine  # theta # R2N

    from matplotlib.lines import Line2D
    legend_elements = [
        Line2D(
            [0], [0],
            marker='o',   # <-- your letter here
            color='none',
            markerfacecolor='dimgrey', markeredgecolor='dimgrey',
            markeredgewidth=0.1,
            markersize=8,
            label='Target'),

        Line2D(
            [0], [0],
            marker='8',   # <-- your letter here
            color='none',
            markerfacecolor='red', markeredgecolor='red',
            markeredgewidth=0.1,
            markersize=8,
            label='Prediction'),
    ]

    fig.legend(handles=legend_elements,bbox_to_anchor= (0.25, 0.45, 0.5, 0.5), # (x, y, width, height)
           frameon=True, fontsize=10, labelspacing=1, borderpad=0.001)
    plt.show()


print(all_2c.head())

print(list(all_2c))
index = 1
#print(all_3c['t_labels'].iloc[index])
print('labels len  Train')
print(len(all_3c['t_labels'].iloc[index]))

#print(all_3c['v_labels'].iloc[index])
print('labels len  Val')
print(len(all_3c['v_labels'].iloc[index]))



#print(all_3c['test_predict'].iloc[index])
print('labels len  Test')
print(len(all_3c['test_predict'].iloc[index]))