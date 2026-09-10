
import sys
sys.path.append('../.')
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import cv2
import os
import astropy.stats as astro
import scipy
from pycircstat2.descriptive import circ_mean_ci
import sys
from matplotlib.gridspec import GridSpec, SubplotSpec
sys.path.append("../../.'")

from AT_plots import polarPlot_largeDF, cart2pola, rel2Nest, get_angle
from circStatinPy import circ_CI
# AntTrack\Maps\map_funcs.py
sys.path.insert(1, 'AntTrack/Maps')
import map_funcs as Map
import N1_distDir as N1
import N2_distDir as N2
#             f = create_Overlayed_polar_plot3(df, cond, nest, title="")
from scipy.interpolate import interp1d
def create_Overlayed_polar_plot3(fig, i, j, gs, numrows, numcols, df_coordinates, condition, nest, title:str, pindex='frame', save =False, xname='x', yname='y', bkgrnd=None, step =10, foodcentered =False, save_path='C:/Users/frogl/OneDrive/Desktop/plotting_tree/'):
    # create plot base
    annotation_offset = 80#43
    t_offset = annotation_offset*1#1.6 #1.1
    n_offset =annotation_offset*1.6
    alphaval = 1 # 0.1

    #i += 1
    if numcols == 2:
        index =(2*i +j)-1 #i+j +1#- 1 # get rows
    elif numcols == 1:
        index = i
    #print(f"createOverlayedPlot  i {i}  index {index}   numrows {numrows}  numcols {numcols}")
    axarr = fig.add_subplot(gs[i, j], projection='polar')
    ax2 = fig.add_subplot(gs[i, j], projection='polar') #fig.add_subplot(numrows, numcols, index, projection='polar')
    ax2.set_rorigin(-260) # -70  -200
    
    df_coordinates['ID'] = df_coordinates['ID'].astype('str')

    
    final_heading_list = []
    max_r = 0
    dfsubset = df_coordinates[(df_coordinates['Nest']==nest) & (df_coordinates['Condition']== condition)] # done once
    ids = np.unique(dfsubset['ID'])    
    #if bkgrnd is not None:
    #    implot = ax1.imshow(bkgrnd)

    for id in ids:
        newdf = dfsubset[dfsubset['ID']== id]
        
        _x = np.array(newdf[xname])
        _y =  np.array(newdf[yname])
        theta, r = cart2pola(_x, _y)
        if max(r) >290:
            distBigger29 = np.where(r>290)
            lastpoint = distBigger29[0][-1]
            #lastpoint = distBigger29[0][0] -1
        else:
            lastpoint = len(r)
            #lastpoint = len(r) -1
        if max(r)>30:
            distBigger20 = np.where(r>30)
            firstPoint = distBigger20[0][0]
        else:
            firstPoint = 0
        x_cut = _x[firstPoint: lastpoint]
        y_cut = _y[firstPoint: lastpoint]
        
        dx_ = newdf[xname].diff(periods=1)
        dy_ = newdf[yname].diff(periods=1)
        dx = dx_[firstPoint: lastpoint]
        dy = dy_[firstPoint: lastpoint]
        
        if foodcentered:
            newx = np.array(newdf['new_x'])
            newy = np.array(newdf['new_y'])
            theta, r = cart2pola(newx, newy)
        theta, r = cart2pola(x_cut, y_cut)
        final_heading_list.append(theta[-1])
        
        if r[-1] > max_r:
            max_r = r[-1]
        
        # Plot the points
        # if heading dir within 45 adn 135
        #if abs(np.rad2deg(theta[-1])) >= 135 and abs(np.rad2deg(theta[-1])) <= 180:
        #    scatter2 = axarr.plot(theta, r, alpha=alphaval, linewidth=0.5, color="red")
        #else:
        scatter2 = axarr.plot(theta, r, alpha=alphaval, color='k', linewidth=0.5) # paths plot

    axarr.grid(False)
    axarr.set_ylim(0, 360)
    nestDir = np.radians(180)
    print("create_Overlayed_polar_plot3",np.unique(nest), np.unique(condition))
    maintree_col = 'green'
    tree2_col = N1.tree2_colour
    if nest == "Wigwam":
        if condition == 'On-route 1 ZV':
            treeDir =np.deg2rad(rel2Nest(np.rad2deg(N1.OR1T))) 
            ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =8, weight='bold', annotation_clip=False) # plot Nest position (T)
            tree2Dir = np.deg2rad(rel2Nest(np.rad2deg(N1.OR1T2)))
            ax2.annotate('T', xy=(tree2Dir, t_offset), xytext=(tree2Dir,t_offset), color=tree2_col, fontsize =8, weight='bold', annotation_clip=False)
        elif condition == 'Off-route 1 ZV':
            treeDir = np.deg2rad(rel2Nest(np.rad2deg(N1.ofR1T)))
            ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =8, weight='bold', annotation_clip=False) # plot Nest position (T)
            tree2Dir = np.deg2rad(rel2Nest(np.rad2deg(N1.ofR1T2)))
            ax2.annotate('T', xy=(tree2Dir, t_offset), xytext=(tree2Dir,t_offset), color=tree2_col, fontsize =8, weight='bold', annotation_clip=False)
        elif condition == 'On-route 2 ZV':
            treeDir = np.deg2rad(rel2Nest(np.rad2deg(N1.OR2T)))
            ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =8, weight='bold', annotation_clip=False) # plot Nest position (T)
            tree2Dir = np.deg2rad(rel2Nest(np.rad2deg(N1.OR2T2)))
            ax2.annotate('T', xy=(tree2Dir, t_offset), xytext=(tree2Dir,t_offset), color=tree2_col, fontsize =8, weight='bold', annotation_clip=False)
        elif condition == 'Unfamiliar FV' or condition == 'Unfamiliar ZV':
            treeDir = np.deg2rad(rel2Nest(np.rad2deg(N1.unfamT)))
            ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =8, weight='bold', annotation_clip=False) # plot Nest position (T)
            tree2Dir = np.deg2rad(rel2Nest(np.rad2deg(N1.unfamT2)))
            ax2.annotate('T', xy=(tree2Dir, t_offset), xytext=(tree2Dir,t_offset), color=tree2_col, fontsize =8, weight='bold', annotation_clip=False)
        else:
            print(f"create_Overlayed_polar_plot3 Missing Conditon {nest}")
        
        
    elif nest == "NewNest":
        if condition == 'On-route 1 ZV':
            treeDir = np.deg2rad(rel2Nest(np.rad2deg(N2.OR1T)))
            ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =8, weight='bold', annotation_clip=False) # plot Nest position (T)
        #['On-route 1B ZV', 'On-route 1 ZV', 'Route 0m ZV']
        if condition == 'On-route 1B ZV':
            treeDir = np.deg2rad(rel2Nest(np.rad2deg(N2.OR1BT)))
            ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =8, weight='bold', annotation_clip=False)
        if condition == 'Route 0m ZV':
            treeDir = np.deg2rad(rel2Nest(np.rad2deg(N2.OR1CT)))
            ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =8, weight='bold', annotation_clip=False)
        elif condition == 'Off-route 1 ZV':
             treeDir = np.deg2rad(rel2Nest(np.rad2deg(N2.ofR1T)))
             ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =8, weight='bold', annotation_clip=False) # plot Nest position (T)

        elif condition == 'On-route 2 ZV':
             treeDir = np.deg2rad(rel2Nest(np.rad2deg(N2.OR2T)))
             ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =8, weight='bold', annotation_clip=False) # plot Nest position (T)

        elif condition == 'Unfamiliar FV' or condition == 'Unfamiliar ZV':
             treeDir = np.deg2rad(rel2Nest(np.rad2deg(N2.unfam1T)))
             ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =8, weight='bold', annotation_clip=False) # plot Nest position (T)

        elif condition == 'Unfamiliar ZV 2':
             treeDir = np.deg2rad(rel2Nest(np.rad2deg(N2.unfam2T)))
             ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =8, weight='bold', annotation_clip=False) # plot Nest position (T)

        elif condition == 'Unfamiliar ZV 3':
             treeDir = np.deg2rad(rel2Nest(np.rad2deg(N2.unfam3T)))
             ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =8, weight='bold', annotation_clip=False) # plot Nest position (T)

        else:
            print(f"create_Overlayed_polar_plot3    Missing condition   {nest}")
        

    ax2.annotate('N', xy=(nestDir, n_offset), xytext=(nestDir,n_offset), color='blue', fontsize =8, weight='bold', annotation_clip=False) # plot Nest position (N) #*3



    final_heading_array = np.array(final_heading_list)
    rayleigh_ans = astro.rayleightest(final_heading_array)
    #print(nest, condition," RAYLEIGH ANS ",rayleigh_ans)
    if rayleigh_ans <= 0.05:
        #print(final_heading_array)
        mean_heading_theta = scipy.stats.circmean(final_heading_array) # circ mean wants radians
        print(nest, condition, np.rad2deg(mean_heading_theta))
        var_heading_theta = scipy.stats.circvar(final_heading_array)
        std_heading_theta = scipy.stats.circstd(final_heading_array)
        ci_low, ci_up = circ_mean_ci(final_heading_array, method="approximate") # approximate   dispersion
        ## Debugging Print
        #print(" # Antos  ", len(final_heading_array))
        #print("Mean ",np.rad2deg(mean_heading_theta))

        #CI =  circ_CI(final_heading_array)
        #print(f"CI {np.rad2deg(CI)}")
        #print(f"       CI_low : {(np.rad2deg(mean_heading_theta)+180) - np.rad2deg(CI)}                 CI_up : {(np.rad2deg(mean_heading_theta)+180 ) + np.rad2deg(CI)}  ")
        
        ## Debugging Print

        #varpointstart = mean_heading_theta-var_heading_theta
        #varpointend =  mean_heading_theta+var_heading_theta
        
        curve_x = np.linspace(ci_low,ci_up)#
        curve_y = interp1d((ci_low,ci_up), [75, 75])(curve_x) # #[35, 35] [70, 70]


        ax2.plot(curve_x, curve_y, color= '#9E3549') # plot the variance arch
        # plot th CI arch


        # +65,  55 55, 45
        ax2.annotate("", xy=(mean_heading_theta,annotation_offset+20), xytext=(mean_heading_theta, annotation_offset+10), arrowprops=dict(arrowstyle='simple', color='orange', mutation_scale=15), annotation_clip=False) # plot mean arrow

    angles_finalHeadings = np.deg2rad((np.rad2deg(np.array(final_heading_list)) + 5) % 360) # shifting the angles so the bins cover -5 to +5
    histn, histbins = np.histogram(angles_finalHeadings, bins=36)#36
    histwidths = np.diff(histbins)
    histrad = histn *10#7#3 # scale
    
    final_heading_array = np.array(final_heading_list)
    rayleigh_ans = astro.rayleightest(final_heading_array) # astro rayleightest wants radians
    final_heading_listdeg = [np.rad2deg(i) for i in final_heading_list]

    hist = ax2.bar(histbins[:-1], histrad, align='edge', width= histwidths, alpha=0.3, color='salmon', bottom=0,)#, bottom=280) #8 , 

    ax2.grid(visible=False)
    ax2.grid(False, which='both')
    

    axarr.set_yticklabels([])
    axarr.set_xticklabels([])
    ax2.set_yticklabels([])
    ax2.set_xticklabels([])
    ax2.axis('off')
    axarr.axis('off')

    plt.tight_layout()
    return final_heading_array


def multiTrackplot3(df, conditions:list, savename, nestnum = 'both', w_space = -0.45, h_space=1.01, legendpos = (0.35, 0.49, 0.5, 0.5), row_label_rotation=25, startpo2_B =0.9, startpo2_A = 0.81): #-0.45, 0.1 1.01()

    df['ID'] == df['ID'].astype('str')

    numrows = len(conditions) # i
    # two nests = two cols = wider plot
    if nestnum == 'both':
        fig = plt.figure(figsize=(15, 20)) # width, height  15,20
        nests = [str(i) for i in df['Nest']]
        nests = np.unique(nests)
        nests = [nests[1], nests[0]] # reordering nests so that Nest1 (wigwam) is left
        numcols = 2
    else:
        fig = plt.figure(figsize= (10,20)) # width, height 10, 15
        nests = [nestnum]
        numcols = 1
    gs = fig.add_gridspec(numrows, numcols, wspace=w_space, hspace=h_space)
    # setting subplot index/position
    headings_dict = {'nest condition': np.array([])}
    for i in range(numrows):
        for j in range(numcols):
            cond = conditions[i]
            nes = nests[j]
            #print(f"multiTrackplot3   I {i}  cond {cond}          J {j}  nest {nes}  ")
            finalHeadings=create_Overlayed_polar_plot3(fig,i, j,gs, numrows, numcols,  df, cond, nes, title="")#plot_image(axarr[i, j], df, cond, nes) # imagelist[i*2 +j]
            headings_dict.update({f'{nes} {cond}': finalHeadings})
    # Row (condition) labels
    if len(nests) == 2:
        fig.text(0.37, 0.94, "Nest 1", ha='center', va='top', color= '#008000', fontsize =12)
        fig.text(0.66, 0.94, "Nest 2", ha='center', va='top', color= '#CC79A7', fontsize =12)
    elif len(nests) == 1:
        if nests[0] == 'Wigwam':
            N = 'Nest 1'
        elif nests[0] == 'NewNest':
            N = 'Nest 2'
        fig.text(0.5, 0.94, N, ha='center', va='top', color= '#9810FA', fontsize=12)

    row_buffer = -0.05 # row headers # -0.06 
    for i, c in enumerate(conditions):

        replaceDict = {'On-route 1B ZV': "3.25m", 'On-route 1 ZV' : "5m", 'Route 0m ZV': "11m"}
        if c in replaceDict.keys():
            c = replaceDict[c]
        s = c.replace("Unfamiliar", "Distant")
        y_pos = startpo2_A - (i * (startpo2_B/ numrows)) # .79 
        fig.text(0.90, y_pos-row_buffer, s, rotation=row_label_rotation, va='center', ha='center', fontsize =12) #0.76 0.80
        row_buffer -= 0.01

    fig.subplots_adjust(top=0.92)
    #fig.suptitle(f"Abbotts Woods Wood Ants initial heading (30cm) \n seporated by nest and condition", fontsize=12,  y=0.98)#0.99 1.04
    #fig.tight_layout(rect=[0,0,1, 0.99])
    #fig.savefig("initHeadingsMultiploth3_0825.eps", format='eps', dpi=500)

    #fig.savefig(savename+".jpg", format='jpg', bbox_inches="tight", dpi=500) # bbox_extra_artists=[suptitle],

    #plt.legend()

    ### LEGEND   ### LEGEND   ### LEGEND
    from matplotlib.lines import Line2D
    msize=6
    theta = np.linspace(np.pi, 2*np.pi, 50)
    x = np.cos(theta)
    y = np.sin(theta)
    legend_elements = [
        Line2D(
            [0], [0],
            marker='$N$',   # <-- your letter here
            color='none',
            markerfacecolor='blue', markeredgecolor='blue',
            markeredgewidth=0.1,
            markersize=msize,
            label='Nest'),
 
        Line2D(
            [0], [0],
            marker='$T$',   # <-- your letter here
            color='none',
            markerfacecolor='green',markeredgecolor='green',
            markeredgewidth=0.1,
            markersize=msize,
            label='Tree'),
        Line2D(
            [0], [0],
            marker='$T$',   # <-- your letter here
            color='none',
            markerfacecolor=N1.tree2_colour,markeredgecolor=N1.tree2_colour,
            markeredgewidth=0.1,
            markersize=msize,
            label='Tree 2'),

        Line2D([0], [0], marker=(3, 0, 0),color='none', markerfacecolor='orange',markeredgecolor='orange',
           markeredgewidth=0.1,
           markersize=msize, label='Mean Heading'),

        Line2D(
            x, y,
            color='#9E3549',
            linewidth=2,   # match your plotted linewidth
            label='CI'
        )
        ]
    
    
    fig.legend(handles=legend_elements,bbox_to_anchor=legendpos, # (x, y, width, height)
           frameon=True, fontsize=10, labelspacing=1, borderpad=0.001)#loc='upper left',
    #savename 
    fig.savefig(savename+".png", format='png', bbox_inches="tight", dpi=500) # bbox_extra_artists=[suptitle],

    plt.show()
    return headings_dict
# save as svg for non-compressing scalable figures

# New version. to go in Gridspec eith violin plots underneith
def create_Overlayed_polar_plot4(fig, i, j, inner_gs, numrows, numcols, numconds, df_coordinates, condition, nest, title:str, pindex='frame', save =False, xname='x', yname='y', bkgrnd=None, step =10, foodcentered =False, save_path='C:/Users/frogl/OneDrive/Desktop/plotting_tree/'):
    # create plot base
    if numconds == 3:
        annotation_offset = 80
        t_offset = annotation_offset*0.95 #-10#*1#1.6 #1.1
        t2_offset = annotation_offset*1.3
        n_offset =annotation_offset*1.45
        annotate_size = 12
        alphaval = 1 # 
    elif numconds == 4:
        annotation_offset = 74
        t_offset = annotation_offset*0.9
        t2_offset = annotation_offset*0.9
        n_offset =annotation_offset*0.95
        annotate_size = 14
        alphaval = 1 # 0.1
    else:
        annotation_offset = 74#80#74#43
        t_offset = annotation_offset*0.95#1 #-10#*1#1.6 #1.1
        t2_offset = annotation_offset*1.2
        n_offset =annotation_offset*0.95#1.4#*0.95#*1.2
        annotate_size =12
        alphaval = 1 # 0.1

    if numrows == 2:
        index =(2*i +j)-1 #i+j +1#- 1 # get rows
    elif numrows == 1:
        index = i
    #print(f"i {i}   j {j}")
    axarr = fig.add_subplot(inner_gs[i, j], projection='polar')
    ax2 = fig.add_subplot(inner_gs[i, j], projection='polar') #fig.add_subplot(numrows, numcols, index, projection='polar')
    ax2.set_rorigin(-260) # -70  -200    
    
    df_coordinates['ID'] = df_coordinates['ID'].astype('str')

    final_heading_list = []
    max_r = 0
    dfsubset = df_coordinates[(df_coordinates['Nest']==nest) & (df_coordinates['Condition']== condition)] # done once
    #print("")
    #print("Len dfSubset  ",len(dfsubset))
    #print("")
    ids = np.unique(dfsubset['ID'])    

    for id in ids:
        newdf = dfsubset[dfsubset['ID']== id]
        
        _x = np.array(newdf[xname])
        _y =  np.array(newdf[yname])
        theta, r = cart2pola(_x, _y)
        if max(r) >290:
            distBigger29 = np.where(r>290)
            lastpoint = distBigger29[0][-1]
        else:
            lastpoint = len(r)
            #lastpoint = len(r) -1
        if max(r)>30:
            distBigger20 = np.where(r>30)
            firstPoint = distBigger20[0][0]
        else:
            firstPoint = 0
        x_cut = _x[firstPoint: lastpoint]
        y_cut = _y[firstPoint: lastpoint]
        
        dx_ = newdf[xname].diff(periods=1)
        dy_ = newdf[yname].diff(periods=1)
        dx = dx_[firstPoint: lastpoint]
        dy = dy_[firstPoint: lastpoint]
        
        if foodcentered:
            newx = np.array(newdf['new_x'])
            newy = np.array(newdf['new_y'])
            theta, r = cart2pola(newx, newy)
        theta, r = cart2pola(x_cut, y_cut)
        final_heading_list.append(theta[-1])
        
        if r[-1] > max_r:
            max_r = r[-1]
        scatter2 = axarr.plot(theta, r, alpha=alphaval, color='k', linewidth=0.5) # paths plot

    axarr.grid(False)
    axarr.set_ylim(0, 360)
    nestDir = np.radians(180)
    print("create_Overlayed_polar_plot4",np.unique(nest), np.unique(condition))
    maintree_col = 'green'
    tree2_col = N1.tree2_colour
    if nest == "Wigwam" or nest == 'Nest 1':
        if condition == 'On-route 1 ZV':
            treeDir =np.deg2rad(rel2Nest(np.rad2deg(N1.OR1T))) 
            ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =annotate_size, weight='bold', annotation_clip=False) # plot Nest position (T)
            tree2Dir = np.deg2rad(rel2Nest(np.rad2deg(N1.OR1T2)))
            ax2.annotate('T', xy=(tree2Dir, t2_offset), xytext=(tree2Dir,t2_offset), color=tree2_col, fontsize =annotate_size, weight='bold', annotation_clip=False)
        elif condition == 'Off-route 1 ZV':
            treeDir = np.deg2rad(rel2Nest(np.rad2deg(N1.ofR1T)))
            ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =annotate_size, weight='bold', annotation_clip=False) # plot Nest position (T)
            tree2Dir = np.deg2rad(rel2Nest(np.rad2deg(N1.ofR1T2)))
            ax2.annotate('T', xy=(tree2Dir, t2_offset), xytext=(tree2Dir,t2_offset), color=tree2_col, fontsize =annotate_size, weight='bold', annotation_clip=False)
        elif condition == 'On-route 2 ZV':
            treeDir = np.deg2rad(rel2Nest(np.rad2deg(N1.OR2T)))
            ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =annotate_size, weight='bold', annotation_clip=False) # plot Nest position (T)
            tree2Dir = np.deg2rad(rel2Nest(np.rad2deg(N1.OR2T2)))
            ax2.annotate('T', xy=(tree2Dir, t2_offset), xytext=(tree2Dir,t2_offset), color=tree2_col, fontsize =annotate_size, weight='bold', annotation_clip=False)
        elif condition == 'Unfamiliar FV' or condition == 'Unfamiliar ZV':
            treeDir = np.deg2rad(rel2Nest(np.rad2deg(N1.unfamT)))
            ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =annotate_size, weight='bold', annotation_clip=False) # plot Nest position (T)
            tree2Dir = np.deg2rad(rel2Nest(np.rad2deg(N1.unfamT2)))
            ax2.annotate('T', xy=(tree2Dir, t2_offset), xytext=(tree2Dir,t2_offset), color=tree2_col, fontsize =annotate_size, weight='bold', annotation_clip=False)
        else:
            print(f"create_Overlayed_polar_plot3 Missing Conditon {nest}")
    elif nest == "NewNest" or nest=="Nest 2":
        if condition == 'On-route 1 ZV':
            treeDir = np.deg2rad(rel2Nest(np.rad2deg(N2.OR1T)))
            ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =annotate_size, weight='bold', annotation_clip=False) # plot Nest position (T)
        #['On-route 1B ZV', 'On-route 1 ZV', 'Route 0m ZV']
        if condition == 'On-route 1B ZV':
            treeDir = np.deg2rad(rel2Nest(np.rad2deg(N2.OR1BT)))
            ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =annotate_size, weight='bold', annotation_clip=False)
        if condition == 'Route 0m ZV':
            treeDir = np.deg2rad(rel2Nest(np.rad2deg(N2.OR1CT)))
            ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =annotate_size, weight='bold', annotation_clip=False)
        elif condition == 'Off-route 1 ZV':
             treeDir = np.deg2rad(rel2Nest(np.rad2deg(N2.ofR1T)))
             ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =annotate_size, weight='bold', annotation_clip=False) # plot Nest position (T)
        elif condition == 'On-route 2 ZV':
             treeDir = np.deg2rad(rel2Nest(np.rad2deg(N2.OR2T)))
             ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =annotate_size, weight='bold', annotation_clip=False) # plot Nest position (T)
        elif condition == 'Unfamiliar FV' or condition == 'Unfamiliar ZV':
             treeDir = np.deg2rad(rel2Nest(np.rad2deg(N2.unfam1T)))
             ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =annotate_size, weight='bold', annotation_clip=False) # plot Nest position (T)
        elif condition == 'Unfamiliar ZV 2':
             treeDir = np.deg2rad(rel2Nest(np.rad2deg(N2.unfam2T)))
             ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =annotate_size, weight='bold', annotation_clip=False) # plot Nest position (T)
        elif condition == 'Unfamiliar ZV 3':
             treeDir = np.deg2rad(rel2Nest(np.rad2deg(N2.unfam3T)))
             ax2.annotate('T', xy=(treeDir, t_offset), xytext=(treeDir,t_offset), color=maintree_col, fontsize =annotate_size, weight='bold', annotation_clip=False) # plot Nest position (T)
        else:
            print(f"create_Overlayed_polar_plot3    Missing condition   {nest}")
    if len(dfsubset) >0:
        ax2.annotate('N', xy=(nestDir, n_offset), xytext=(nestDir,n_offset), color='blue', fontsize =annotate_size, weight='bold', annotation_clip=False) # plot Nest position (N) #*3

    final_heading_array = np.array(final_heading_list)
    rayleigh_ans = astro.rayleightest(final_heading_array)
    print(nest, condition," RAYLEIGH ANS ",rayleigh_ans)
    if rayleigh_ans <= 0.05:
        mean_heading_theta = scipy.stats.circmean(final_heading_array) # circ mean wants radians
        print(nest, condition, np.rad2deg(mean_heading_theta))
        var_heading_theta = scipy.stats.circvar(final_heading_array)
        std_heading_theta = scipy.stats.circstd(final_heading_array)
        ci_low, ci_up = circ_mean_ci(final_heading_array, method="approximate") # approximate   dispersion
        curve_x = np.linspace(ci_low,ci_up)#
        curve_y = interp1d((ci_low,ci_up), [75, 75])(curve_x) # #[35, 35] [70, 70]

        ax2.plot(curve_x, curve_y, color= '#9E3549') # plot the variance arch
        ax2.annotate("", xy=(mean_heading_theta,annotation_offset+21), xytext=(mean_heading_theta, annotation_offset+11), arrowprops=dict(arrowstyle='simple', color='orange', mutation_scale=15), annotation_clip=False) # plot mean arrow

    angles_finalHeadings = np.deg2rad((np.rad2deg(np.array(final_heading_list)) + 5) % 360) # shifting the angles so the bins cover -5 to +5
    histn, histbins = np.histogram(angles_finalHeadings, bins=36)#36
    histwidths = np.diff(histbins)
    histrad = histn *10#7#3 # scale
    
    final_heading_array = np.array(final_heading_list)
    rayleigh_ans = astro.rayleightest(final_heading_array) # astro rayleightest wants radians
    final_heading_listdeg = [np.rad2deg(i) for i in final_heading_list]

    hist = ax2.bar(histbins[:-1], histrad, align='edge', width= histwidths, alpha=0.3, color='salmon', bottom=0,)#, bottom=280) #8 , 

    ax2.grid(visible=False)
    ax2.grid(False, which='both')
    
    axarr.set_yticklabels([])
    axarr.set_xticklabels([])
    ax2.set_yticklabels([])
    ax2.set_xticklabels([])
    ax2.axis('off')
    axarr.axis('off')

    plt.tight_layout()
    return final_heading_array


#                                                                                                                                  (0.47, 0.03, 0.5, 0.3)
def multiTrackplot4(df, conditions:list, savename,fig=None, axes=None, nestnum = 'both', w_space = -0.1, h_space=0.07, legendpos = (0.49, 0.49, 0.5, 0.5), row_label_rotation=0, startpo2_B =0.9, startpo2_A = 0.81): #-0.45, 0.1 1.01() row_label_rotation=25,
    df['ID'] == df['ID'].astype('str')
    if len(conditions) ==4:
        h_space= 0.1
        w_space = 0

    numcols = len(conditions) # i
    # two nests = two cols = wider plot
    if fig is None:
        fig = plt.figure(figsize=(15, 10)) # width, height
    else:
        fig = fig
    if nestnum == 'both':
        nests = [str(i) for i in df['Nest']]
        nests = np.unique(nests)
        nests = [nests[0], nests[1]] # reordering nests so that Nest1 (wigwam) is left
        numrows = 2
    else:
        #fig = plt.figure(figsize= (10,15)) # width, height 10, 15
        nests = [nestnum]
        numrows = 2
    #gs = fig.add_gridspec(numrows, numcols, wspace=w_space, hspace=h_space)   
    inner_gs = axes.subgridspec(nrows=numrows, ncols=numcols, wspace=w_space, hspace=h_space)
    #axarr = fig.add_gridspec()#fig.add_subplot(gs[i, j], projection='polar') 
    #gs = fig.add_subplot(axes[numrows, numcols])
    
    # setting subplot index/position
    if len(conditions) ==3:
        print("3 conditions to plot")
    elif len(conditions) ==4:
        print("4 conditions to plot")
    else:
        print("A confusing number of conditions has entered the chat!", len(conditions))
    numconds= len(conditions)
    headings_dict = {'nest condition': np.array([])}
    for i in range(numrows):
        for j in range(numcols):
            cond = conditions[j]
            nes = nests[i]
            #print(f"multiTrackplot3   I {i}  cond {cond}          J {j}  nest {nes}  ")
            finalHeadings=create_Overlayed_polar_plot4(fig,i, j,inner_gs, numrows, numcols, numconds,  df, cond, nes, title="")#plot_image(axarr[i, j], df, cond, nes) # imagelist[i*2 +j]
            headings_dict.update({f'{nes} {cond}': finalHeadings})
    # Row (condition) labels
    if len(nests) == 2:
        fig.text(0.03, 0.80, "Nest 1", ha='center', va='top', color= '#008000', fontsize =14, weight='bold') # pos of these will need to change
        fig.text(0.03, 0.48, "Nest 2", ha='center', va='top', color= '#CC79A7', fontsize =14, weight='bold')
    elif len(nests) == 1:
        if nests[0] == 'Wigwam':
            N = 'Nest 1'
        elif nests[0] == 'NewNest':
            N = 'Nest 2'
        fig.text(0.04, 0.82, N, ha='center', va='top', color= '#9810FA', fontsize=10)
    if len(conditions) ==3:
        row_buffer = 0.043 # row headers # -0.06 
        row_buffer_update = 0.303
        start_pos = 0.17#1#.2
    elif len(conditions) == 4:
        row_buffer = 0.05
        row_buffer_update = 0.226
        start_pos = 0.12#1.2
    print("conditions : ",len(conditions))
    for i, c in enumerate(conditions):
        replaceDict = {'On-route 1B ZV': "3.25m", 'On-route 1 ZV' : "5m", 'Route 0m ZV': "11m", "Off-route 1 ZV":"Off R1 ZV", "On-route 2 ZV": "OR2 ZV"}
        if c in replaceDict.keys():
            c = replaceDict[c]
        s = c.replace("Unfamiliar", "Distant")
        y_pos = startpo2_A - (i * (startpo2_B/ numrows)) # .79 
        fig.text(start_pos+row_buffer, 0.94, s, rotation=row_label_rotation, va='center', ha='center', fontsize=14, weight='bold') #0.76 0.80
        row_buffer += row_buffer_update

    fig.subplots_adjust(top=0.92)

    ### LEGEND   ### LEGEND   ### LEGEND
    from matplotlib.lines import Line2D
    msize=6
    theta = np.linspace(np.pi, 2*np.pi, 50)
    x = np.cos(theta)
    y = np.sin(theta)
    legend_elements = [
        Line2D(
            [0], [0],
            marker='$N$',   # <-- your letter here
            color='none',
            markerfacecolor='blue', markeredgecolor='blue',
            markeredgewidth=0.1,
            markersize=msize,
            label='Nest'),
 
        Line2D(
            [0], [0],
            marker='$T$',   # <-- your letter here
            color='none',
            markerfacecolor='green',markeredgecolor='green',
            markeredgewidth=0.1,
            markersize=msize,
            label='Tree'),
        Line2D(
            [0], [0],
            marker='$T$',   # <-- your letter here
            color='none',
            markerfacecolor=N1.tree2_colour,markeredgecolor=N1.tree2_colour,
            markeredgewidth=0.1,
            markersize=msize,
            label='Tree 2'),

        Line2D([0], [0], marker=(3, 0, 0),color='none', markerfacecolor='orange',markeredgecolor='orange',
           markeredgewidth=0.1,
           markersize=msize, label='Mean Heading'),

        Line2D(
            x, y,
            color='#9E3549',
            linewidth=2,   # match your plotted linewidth
            label='CI'
        )
        ]
    
    
    fig.legend(handles=legend_elements,bbox_to_anchor=legendpos, # (x, y, width, height)
           frameon=True, fontsize=10, labelspacing=0.2)#loc='upper left',
    #savename 
    #fig.savefig(savename+".png", format='png', bbox_inches="tight", dpi=500) # bbox_extra_artists=[suptitle],
    return headings_dict