import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from P3_SimDataReTest import df_ReTestResults, IMAGE_path
#from P3_resultDataV2 import df_7c_452C, ImgPath_7c_452A
from P3_polarPreds import plot_pred_polar_mpl#, plot_pred_polar_mpl_sing
from plottingP3Direction import  plot_predictions_mpl, plot_confusion_mlp
import ast
import numpy as np
import cv2
import os

label_colour = "#785EF0" #"#44AA99"
pred_colour = "#FE6100" #"#CC6677"

num_samples = 5

#img_path = "D:/3c2l/"
#img_path = ImgPath_7c_452
DF = df_ReTestResults


#print(list(DF))


def get_testImages(img_path, num_samples):
    image_list = []
    for i in range(num_samples):
        img_name = f"R1_3c2l_transfer_TEST_{i}_imgNorm.jpeg"
        if os.path.exists(img_path+img_name):
            image_list.append(img_path+img_name)
        else:
            print("image not found")
    return image_list

#print(get_testImages(img_path, num_samples=5))

def display_testImages(img_list:list, num_samples=5, fig=None, subplot_spec=None, y_labels=None):
    #subplot_spec.subgridspec(nrows=num_samples, ncols=1, hspace=0.5)
    from matplotlib.ticker import NullLocator
    gs = subplot_spec.subgridspec(nrows=num_samples, ncols=1)
    for i in range(num_samples):
            axes = fig.add_subplot(gs[i, 0])
            axes.imshow(cv2.imread(img_list[i]))
            #axes.axis('off')
            axes.set_xticks([])
            #axes.xaxis.set_major_locator(NullLocator())
            axes.yaxis.set_major_locator(NullLocator())
            if y_labels:
                axes.set_ylabel(y_labels[i], fontsize=8, fontdict={'weight': 'bold'}, rotation=0)
                axes.yaxis.set_label_coords(-0.15, 0.5)
            

def df_plot_p4(DF, resolution='[452, 144]'):
    fig = plt.figure(figsize=(5,8))

                    # rows, cols 3, 2
    outer_gs = fig.add_gridspec(nrows=1, ncols=2,width_ratios=[1, 1], wspace=0.3) # GridSpec(nrows=1, ncols=2, figure=fig,  width_ratios=[1, 1], height_ratios=[1])
    left_gs = outer_gs[0,0].subgridspec(nrows=2, ncols=1, height_ratios=[1, 1])

    model_names = ['6c3l']# ['8c3l', '3c2l', '4c3l', '6c3l', '7c3l', '8c3l'] #['6c3l']

    #resolution = '[226, 144]'#'[113, 36]'

    y_labels = ['i', 'ii', 'iii', 'iv', 'v']
    for model_name in model_names:
        DF_xcyl = DF[DF['model_name'] == model_name]
        df_plot = DF_xcyl[(DF_xcyl['model_name'] == model_name)&(DF_xcyl['resolution']== resolution)]
        pr = df_plot['preds'].copy()#df_plot['test_predict']#df_plot['preds'].copy()
        la = df_plot['labs'].copy()#df_plot['test_labels']#df_plot['labs'].copy()
        fig.text(0.07, 0.91, 'A', fontweight='bold',style='oblique', fontsize=14, color='LightCoral')#, bbox={'facecolor': 'red', 'alpha': 0.5, 'pad': 10})
        fig.text(0.6, 0.91, 'B',fontweight='bold', style='oblique', fontsize=14, color='LightCoral')#, bbox={'facecolor': 'red', 'alpha': 0.5, 'pad': 10})
        fig.text(0.07, 0.42, 'C',fontweight='bold', style='oblique', fontsize=14, color='LightCoral')#, bbox={'facecolor': 'red', 'alpha': 0.5, 'pad': 10})
        pr = [ast.literal_eval(p) for p in pr]
        ls = [ast.literal_eval(l) for l in la]
        pr = pr[0]
        ls = ls[0]
        ls = np.array(ls)
        pr = np.array(pr)
        res = df_plot['resolution'].unique()[0]
        #ppp(df_ReTestResults_xcyl, modelname=model_name, resolution='[452, 144]', save_location=f"C:/Users/frogl/OneDrive/Desktop/p4_plots/{model_name}/")
        # Polar Plot Right
        plot_pred_polar_mpl(fig=fig, subplot_spec=outer_gs[0,1], preds=pr, targets=ls,num_samples=num_samples, pred_colour=pred_colour, label_colour=label_colour, y_labels=y_labels) # preds, targets, num_samples=5, runname="", save_loc=""
        # Rect Plot Left Upper
        #ax2_low = fig.add_subplot(left_gs[1,0])
        plot_predictions_mpl(fig=fig, subplot_spec=left_gs[0,0], preds=pr, targets=ls,num_samples=num_samples, pred_colour=pred_colour, label_colour=label_colour, y_labels=y_labels) # preds, targets, peakdists, num_samples=5, runname="", save_loc =""
        # Test Images Left Lower
        #test_images = get_testImages(img_path, num_samples=num_samples)
        #display_testImages(img_list=test_images, num_samples=num_samples, fig=fig, subplot_spec= left_gs[1,0], y_labels=y_labels)
        # preds, targets, fig=None, pred_colour = "red", label_colour="grey",subplot_spec=None, num_samples=5, runname="", theta_label_pad=-3, y_labels=None
        plot_confusion_mlp(predictions=pr, actual=ls,fig=fig, subplot_spec=left_gs[1,0])
        #C:\Users\frogl\OneDrive\Desktop\P3_plots
        plt.savefig(f"C:/Users/frogl/OneDrive/Desktop/P3_plots/MultiPlots_{resolution}_{model_name}_alpha.jpg", dpi=500)
        #plt.show()


def df_plot_p3(DF):
    fig = plt.figure(figsize=(5,8))

                    # rows, cols 2, 5
    outer_gs = fig.add_gridspec(nrows=5, ncols=2,width_ratios=[1, 1], wspace=0.3) # GridSpec(nrows=1, ncols=2, figure=fig,  width_ratios=[1, 1], height_ratios=[1])
    left_gs = outer_gs[0,0].subgridspec(nrows=2, ncols=1, hspace=0.2)

    model_names = ['7c3l'] # ['2c2l', '3c2l', '4c3l', '6c3l', '7c3l', '8c3l']
    resolution = '[452, 144]'#'[113, 36]'

    y_labels = ['i', 'ii', 'iii', 'iv', 'v']
    for model_name in model_names:
        DF_xcyl = DF[DF['model_name'] == model_name]
        df_plot = DF_xcyl[(DF_xcyl['model_name'] == model_name)&(DF_xcyl['resolution']== resolution)]
        pr = df_plot['preds'].copy()#df_plot['test_predict']#df_plot['preds'].copy()
        la = df_plot['labs'].copy()#df_plot['test_labels']#df_plot['labs'].copy()
        fig.text(0.07, 0.91, 'A', fontweight='bold',style='oblique', fontsize=10)#, bbox={'facecolor': 'red', 'alpha': 0.5, 'pad': 10})
        fig.text(0.6, 0.91, 'B',fontweight='bold', style='oblique', fontsize=10)#, bbox={'facecolor': 'red', 'alpha': 0.5, 'pad': 10})

        pr = [ast.literal_eval(p) for p in pr]
        ls = [ast.literal_eval(l) for l in la]
        pr = pr[0]
        ls = ls[0]
        ls = np.array(ls)
        pr = np.array(pr)
        res = df_plot['resolution'].unique()[0]

        plot_pred_polar_mpl_sing(fig=fig, subplot_spec=outer_gs[0,1], preds=pr[0], targets=ls[0],num_samples=num_samples, pred_colour=pred_colour, label_colour=label_colour, y_labels=y_labels) # preds, targets, num_samples=5, runname="", save_loc=""
        plot_pred_polar_mpl_sing(fig=fig, subplot_spec=outer_gs[1,1], preds=pr[1], targets=ls[1],num_samples=num_samples, pred_colour=pred_colour, label_colour=label_colour, y_labels=y_labels)
        plot_pred_polar_mpl_sing(fig=fig, subplot_spec=outer_gs[2,1], preds=pr[2], targets=ls[2],num_samples=num_samples, pred_colour=pred_colour, label_colour=label_colour, y_labels=y_labels)
        plot_pred_polar_mpl_sing(fig=fig, subplot_spec=outer_gs[3,1], preds=pr[3], targets=ls[3],num_samples=num_samples, pred_colour=pred_colour, label_colour=label_colour, y_labels=y_labels)
        plot_pred_polar_mpl_sing(fig=fig, subplot_spec=outer_gs[4,1], preds=pr[4], targets=ls[4],num_samples=num_samples, pred_colour=pred_colour, label_colour=label_colour, y_labels=y_labels)

        plot_predictions_mpl(fig=fig, subplot_spec=outer_gs[0,0], preds=pr[0], targets=ls[0],num_samples=num_samples, pred_colour=pred_colour, label_colour=label_colour, y_labels=y_labels) # preds, targets, peakdists, num_samples=5, runname="", save_loc =""
        plot_predictions_mpl(fig=fig, subplot_spec=outer_gs[1,0], preds=pr[1], targets=ls[1],num_samples=num_samples, pred_colour=pred_colour, label_colour=label_colour, y_labels=y_labels)
        plot_predictions_mpl(fig=fig, subplot_spec=outer_gs[2,0], preds=pr[2], targets=ls[2],num_samples=num_samples, pred_colour=pred_colour, label_colour=label_colour, y_labels=y_labels)
        plot_predictions_mpl(fig=fig, subplot_spec=outer_gs[3,0], preds=pr[3], targets=ls[3],num_samples=num_samples, pred_colour=pred_colour, label_colour=label_colour, y_labels=y_labels)
        plot_predictions_mpl(fig=fig, subplot_spec=outer_gs[4,0], preds=pr[4], targets=ls[4],num_samples=num_samples, pred_colour=pred_colour, label_colour=label_colour, y_labels=y_labels)

    plt.savefig("C:/Users/frogl/OneDrive/Desktop/p3_plots/.jpeg", dpi=500)
    plt.show()
df_plot_p4(DF, resolution='[113, 36]')
#df_plot_p4(DF, resolution='[226, 72]')
#df_plot_p4(DF, resolution='[113, 36]')
#df_plot_p4(DF, resolution='[57, 18]')
