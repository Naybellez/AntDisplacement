import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import f1_score, accuracy_score, confusion_matrix, ConfusionMatrixDisplay
import pickle
import seaborn as sns
from .plotting import check_save_path
import os
import re

def checkSaveName(saveloc, savename):
    print("checkSaveName Start")
    name, ext = os.path.splitext(savename)
    match = re.search(r"_(\d+)$", name)
    if match:
        base = name[:match.start()]
        i = int(match.group(1))
        print("checkSaveName match")
    else:
        base =  name
        i = 0
        print("checkSaveName else")
    new_name = savename
    print("checkSaveName while loop starting")
    if os.path.exists(os.path.join(saveloc,savename)):
        i +=1
        new_name = f"{base}_{i}"
    print("checkSaveName while loop end")
    return new_name


def plot_confusion(predictions:list, actual:list, title:str, run_name:str,save_location =None, save_name=None, detach=True):
    #this wasn't designed to be given a list of batches
    #print(len(predictions), len(actual))
    save_location = check_save_path(save_location)
    sns.set()
    #print(predictions)
    #if detach:
    if type(predictions[0]) != int and type(predictions[0]) != list:
        predict_list = [int(t.argmax()) for t in predictions] ##
        #predict_list = [int(t.numpy()) for t in predictions]
        print("check pred type: ",predict_list[0], type(predict_list[0]))
    else:
        predict_list = predictions
            
    if type(actual[0])!= int:
            actual = [int(l.argmax()) for l in actual]

        
    print(predict_list[0], type(predict_list[0]))
    #actual = [int(np.round(i/10)) for i in actual]
    #print("plot_confusion ACTUAL",np.unique(actual))
    #predict_list = [int(np.round(i/10)) for i in predict_list]
    #print("plot_confusion PREDICTION",np.unique(predict_list))
    actual = np.array(actual)
    predict_list = np.array(predict_list)
    #print(f"actual  {actual}")
    #print(f"preds  {predict_list}")

    
    font1 = {'family':'serif','color':'darkblue','size':14}
    font2 = {'family':'serif','color':'darkblue','size':12}
    
    #label = np.zeros(36, dtype='float32') # 360
    label = np.arange(0,10)#(0, 36, 1)
    disp_labels = np.arange(0, 10)#(0, 36, 1)
    #print(f"confmatrx labels  {type(label)}   {label.shape}   {label}")

    train_epoch_matrix = confusion_matrix(actual, predict_list, labels = label)
    disp = ConfusionMatrixDisplay(train_epoch_matrix, display_labels = disp_labels)# label)

    #disp= ConfusionMatrixDisplay.from_estimator()
    print(f"plot_conf  len label {len(label)}   len disp_labels {len(disp_labels)}")
    
    disp.plot(cmap='plasma',  include_values=False)
    plt.title(run_name+'\n'+title, font1) #label="Accuracy Curve \n"+title, font1)
    plt.xlabel('Predicted Label', font2)
    plt.ylabel('Target Label', font2)
    #ax = disp.ax_
    #xticks = ax.get_xticks()
    #xticklabels = [label.get_text() for label in ax.get_xticklabels()]
    #yticks = ax.get_yticks()
    #yticklabels = [label.get_text() for label in ax.get_yticklabels()]
    #ax.set_xticks(xticks[::10])
    #ax.set_xticklabels(xticklabels[::10])

    #ax.set_yticks(yticks[::10])
    #ax.set_yticklabels(yticklabels[::10])
    """for label in disp.ax_.get_xticklabels():
        label.set_rotation(45)
        label.set_ha('right')
        label.set_rotation_mode('anchor')"""
    #plt.xticks(rotation=45, ha='right', rotation_mode='anchor')

    if save_location != None:
        plt.savefig(save_location+save_name, format='png', bbox_inches="tight",) # '/'+'Conf_mtrx'+title+run_name+'.png'
    else:
        print("Save Location Not Specified!")
    #plt.show()


def plot_confusion_mlp(predictions: list, actual: list,
                         save_location=None, fig=None, subplot_spec=None):

    gs = subplot_spec.subgridspec(nrows=1, ncols=1, wspace=0.3, hspace=0.3)

    save_location = check_save_path(save_location)
    sns.set()

    font1 = {'family': 'serif', 'color': 'darkblue', 'size': 14}
    font2 = {'family': 'serif', 'color': 'darkblue', 'size': 12}
    label = np.arange(0, 36, 1)
    disp_labels = np.arange(0, 36, 1)

    if type(predictions[0]) != int:
        predict_base = [int(l.argmax()) for l in predictions]
    if type(actual[0]) != int:
        actual_base = [int(l.argmax()) for l in actual]

    predict_array = np.array([int(np.round(i/10)) for i in predict_base])
    actual_array = np.array([int(np.round(i/10)) for i in actual_base])

    ax = fig.add_subplot(gs[0, 0])

    train_epoch_matrix = confusion_matrix(actual_array, predict_array, labels=label)
    disp = ConfusionMatrixDisplay(train_epoch_matrix, display_labels=disp_labels)
    disp.plot(cmap='plasma', include_values=False, ax=ax, colorbar=False)   # <-- ax added

    ax.set_xlabel('Predicted Label', fontdict=font2)
    ax.set_ylabel('Target Label', fontdict=font2)

    xticks = ax.get_xticks()
    xticklabels = [t.get_text() for t in ax.get_xticklabels()]
    yticks = ax.get_yticks()
    yticklabels = [t.get_text() for t in ax.get_yticklabels()]
    ax.set_xticks(xticks[::10])
    ax.set_xticklabels(xticklabels[::10])
    ax.set_yticks(yticks[::10])
    ax.set_yticklabels(yticklabels[::10])

    if save_location is not None:
        plt.savefig(save_location + '/' + 'Conf_mtrx' + '.png',
                    format='png', bbox_inches="tight")



def plot_predictions(preds, targets, num_samples=5, runname="", save_loc ="", peakdists=None):
    print("plot_predictions     ACTIVATED")
    preds = preds#.detach().cpu()
    targets = targets#.detach().cpu()
    print(type(targets), len(targets))
    num_samples = min(num_samples, len(preds))

    fig, axes = plt.subplots(nrows=num_samples, ncols=1, sharex=True,  figsize=(6.4, num_samples*2)) # *2

        
    for i in range(0,num_samples): # range(num_samples):

        predictions_scaled = [p / np.sqrt(np.sum(p**2)) for p in preds]
        targets_scaled = [l / np.sqrt(np.sum(l**2)) for l in targets]

        axes[i].plot(targets_scaled[i], label="Label", color='grey', linewidth=2) #black
        axes[i].plot(predictions_scaled[i], label="Pred", color='red', linestyle='--')
        #axes[i].set_title(f"Sample {i} | Target Peak : {targets[i].argmax().item()} | Pred Peak : {preds[i].argmax().item()} | PeakDist : {peakdists[i]}") 
        #axes[i].set_title(f"Sample {i} | Target Peak : {max(targets[i])} | Pred Peak : {max(preds[i])} | PeakDist : {peakdists}") 

        if i != num_samples-1:
            axes[i].tick_params(
                axis='x',          # changes apply to the x-axis
                which='both',      # both major and minor ticks are affected
                bottom=False,      # ticks along the bottom edge are off
                top=False,         # ticks along the top edge are off
                labelbottom=False)
    axes[0].legend(loc="right")
        
    #plt.legend()#loc='upper left')
    savename = checkSaveName(save_loc, f"PlotPreds_"+runname) # saveloc, savename)
    #plt.savefig(save_loc+savename+".jpg", dpi=100, bbox_inches="tight")#, )
    #print("plot_predictions SAVED")
    #plt.show()


def plot_predictions_mpl(preds, targets, fig=None,  subplot_spec=None,pred_colour = "red", label_colour="grey", num_samples=5, runname="", save_loc ="", peakdists=None, y_labels=None):
    from matplotlib.ticker import NullLocator
    print("plot_predictions     ACTIVATED")
    preds = preds
    targets = targets
    num_samples = min(num_samples, len(preds))
    if fig == None:
        fig, axes = plt.subplots(nrows=num_samples, ncols=1, sharex=True,  figsize=(10, num_samples*2)) # *2
    else:
        gs = subplot_spec.subgridspec(nrows=num_samples, ncols=1)
        
    for i in range(0,num_samples): # range(num_samples):

        predictions_scaled = [p / np.sqrt(np.sum(p**2)) for p in preds]
        targets_scaled = [l / np.sqrt(np.sum(l**2)) for l in targets]

        axes = fig.add_subplot(gs[i, 0])
        axes.plot(targets_scaled[i], label="Label", color=label_colour, linewidth=2, alpha=0.5) #black
        axes.plot(predictions_scaled[i], label="Pred", color=pred_colour,  alpha=0.5) # linestyle='--',
        #axes[i].plot(targets_scaled[i], label="Label", color='grey', linewidth=2) #black
        #axes[i].plot(predictions_scaled[i], label="Pred", color='red', linestyle='--')
        #axes[i].set_title(f"Sample {i} | Target Peak : {targets[i].argmax().item()} | Pred Peak : {preds[i].argmax().item()} | PeakDist : {peakdists[i]}") 
        #axes[i].set_title(f"Sample {i} | Target Peak : {max(targets[i])} | Pred Peak : {max(preds[i])} | PeakDist : {peakdists}") 
        #plt.tick_params(left=False)
        #plt.yticks([])
        #plt.tick_params(axis='y', which='both', left=False, labelleft=True)

        axes.yaxis.set_major_locator(NullLocator())
        
        if y_labels:
            axes.set_ylabel(y_labels[i], fontsize=8, fontdict={'weight': 'bold'}, rotation=0)
            axes.yaxis.set_label_coords(-0.15, 0.5)
            
        plt.yticks() 
        if i != num_samples-1:
            axes.tick_params(
                axis='x',          # changes apply to the x-axis
                which='both',      # both major and minor ticks are affected
                bottom=False,      # ticks along the bottom edge are off
                top=False,         # ticks along the top edge are off
                labelbottom=False)
        if i ==0:
            axes.legend(bbox_to_anchor=(1, 1.2), fontsize=8)#(loc="right")
        
    savename = checkSaveName(save_loc, f"PlotPreds_"+runname) # saveloc, savename)


def get_random_nums(length):
        import random   
        out = []
        for i in range(length):
            out.append(random.randint(0, 359))
        return out

labels = get_random_nums(30)
predictions = get_random_nums(30)

#plot_confusion(predictions, labels, title="", run_name="")

