import numpy as np
import pandas as pd
import scipy
import astropy.stats as astro
from scipy.interpolate import interp1d
import matplotlib.pyplot as plt
import sys
sys.path.append('../.')
from AT_plots import polarPlot_largeDF, cart2pola, rel2Nest
from ArtPaths_slim import trimPath
from matplotlib.gridspec import GridSpec, GridSpecFromSubplotSpec


def create_Overlayed_polar_plot3(fig, i, j,numrows, numcols, df_coordinates, condition, nest, title:str,  pindex='frame', save =False, xname='x', yname='y', bkgrnd=None, step =10, foodcentered =False, save_path='/its/home/nn268/antvis/antvis/optics/Exp2_AntTracks/abbotsplots/multipath/Composit_mulitplots_by_conds/', Arrowx=20, Arrowy=10, y_dist = 35):

    i += 1
    #j += 1
    index =(2*i +j)-1 

    bins = 36 # 24

    axarr = fig.add_subplot(numrows, numcols, index, projection='polar')# paths
    ax2 = fig.add_subplot(numrows, numcols, index, projection='polar')# outer hist

    annotation_offset = 40#23

    
    alphaval = 1 # 0.1

    df_coordinates['ID'] = df_coordinates['ID'].astype('str')

    
    longestdf = {'id': 0, 'length': 0, 'scat_ele' :0}
    final_heading_list = []
    
    max_r = 0
    dfsubset = df_coordinates[(df_coordinates['Nest']==nest) & (df_coordinates['Condition']== condition)]
    ids = np.unique(dfsubset['ID'])
    
    if bkgrnd is not None:
        implot = ax1.imshow(bkgrnd)

    for id in ids:

        newdf = dfsubset[dfsubset['ID']== id]
        df_len = len(newdf)

        final_heading_list.append(np.array(newdf['theta'])[-1])
        
        if np.array(newdf['rad'])[-1] > max_r:
            max_r = np.array(newdf['rad'])[-1] #r[-1]
        
        # Plot the points

        scatter2 = axarr.plot(np.array(newdf['theta']), np.array(newdf['rad']), alpha=alphaval, color='k')
        axarr.grid(False)
        axarr.set_ylim(0, 360)

    ax2.set_rorigin(-(max_r-60)) 
    final_heading_array = np.array(final_heading_list)
    rayleigh_ans = astro.rayleightest(final_heading_array)
    if rayleigh_ans <= 0.05:
        mean_heading_theta = scipy.stats.circmean(final_heading_array) # circ mean wants radians
        var_heading_theta = scipy.stats.circvar(final_heading_array)
        std_heading_theta = scipy.stats.circstd(final_heading_array)

        varpointstart = mean_heading_theta-var_heading_theta
        varpointend =  mean_heading_theta+var_heading_theta
        
        curve_x = np.linspace(varpointstart,varpointend)#

        curve_y = interp1d((varpointstart,varpointend), [y_dist, y_dist])(curve_x) #[15, 15]

        ax2.plot(curve_x, curve_y, color= 'b') #k   15
        ax2.annotate("", xy=(mean_heading_theta, annotation_offset+Arrowx), xytext=(mean_heading_theta, annotation_offset+Arrowy), arrowprops=dict(arrowstyle='simple', color='b'), annotation_clip=False)#

    histn, histbins = np.histogram(final_heading_list, bins=bins)#36
    histwidths = np.diff(histbins)

    histrad = histn *3
    
    final_heading_array = np.array(final_heading_list)
    rayleigh_ans = astro.rayleightest(final_heading_array) # astro rayleightest wants radians
    final_heading_listdeg = [np.rad2deg(i) for i in final_heading_list]
    #print(f"histrad: {histrad}")

    hist = ax2.bar(histbins[:-1], histrad, align='edge', width= histwidths, alpha=0.3, color='gray', bottom=0,)#, bottom=280) #8 , 
    nestDir = np.radians(180)

    ax2.annotate('N', xy=(nestDir, (annotation_offset*3)), xytext=(nestDir,(annotation_offset*3)), color='b', fontsize =12, weight='bold', annotation_clip=False)

    ax2.grid(visible=False)
    ax2.grid(False, which='both')
    

    axarr.set_yticklabels([])
    axarr.set_xticklabels([])
    ax2.set_yticklabels([])
    ax2.set_xticklabels([])
    ax2.axis('off')
    axarr.axis('off')

    plt.tight_layout()


def create_Overlayed_Rosepolar_plot(fig, i, j,numrows, numcols, df_coordinates, condition, nest, title:str, pindex='frame', save =False, xname='x', yname='y', bkgrnd=None, step =10, foodcentered =False, save_path='/its/home/nn268/antvis/antvis/optics/Exp2_AntTracks/abbotsplots/multipath/Composit_mulitplots_by_conds/', Arrowx=20, Arrowy=10, y_dist=35):

    i += 1
    #j += 1
    index =(2*i +j)-1 

    bins = 36 # 24

    axarr = fig.add_subplot(numrows, numcols, index, projection='polar')# paths
    ax2 = fig.add_subplot(numrows, numcols, index, projection='polar')# outer hist

    annotation_offset = 40#23
    alphaval = 1 # 0.1

    df_coordinates['ID'] = df_coordinates['ID'].astype('str')

    
    longestdf = {'id': 0, 'length': 0, 'scat_ele' :0}
    final_heading_list = []
    
    max_r = 0
    dfsubset = df_coordinates[(df_coordinates['Nest']==nest) & (df_coordinates['Condition']== condition)]
    ids = np.unique(dfsubset['ID'])
    
    if bkgrnd is not None:
        implot = ax1.imshow(bkgrnd)

    for id in ids:

        newdf = dfsubset[dfsubset['ID']== id]
        df_len = len(newdf)
 
        final_heading_list.append(np.array(newdf['theta'])[-1])
        
        if np.array(newdf['rad'])[-1] > max_r:
            max_r = np.array(newdf['rad'])[-1] #r[-1]
        
        # Plot the points
        axarr.grid(False)
        axarr.set_ylim(0, 360)

    histn, histbins = np.histogram(final_heading_list, bins=36)
    """shifted_angles = np.rad2deg(final_heading_list)
    shifted_angles = (shifted_angles - 10) % 360
    histn, histbins = np.histogram(shifted_angles, bins=36, range=(0,360))#36
    bin_center = (histbins[:-1] + histbins[1:])/2
    bin_center = (bin_center+10) %360"""
    #histbins = (histbins + 10) % 360#
    #order = np.argsort(histbins)
    #histbins = histbins[order]
    #histn = histn[order]
    
    histwidths = np.diff(histbins)

    h_scale = 40#int(min(max_r/6, max_r*0.666))#10
    heights = (histn*h_scale)+20
    #print(f"histn {histn}                        {len(histn)}")
    maxHn = max(histn)
    
    if maxHn*h_scale+20 < max_r+70:
        heights = (histn*h_scale)+20
    else:
        #histn2 = [min(i, max_r) for i in histn]
        #print(f"else histn {histn2}                      {len(histn2)}")
        heights = (histn*h_scale)#+20
        #print(f"heights {heights}")
        heights = [min(i, max_r) for i in heights]
        #print(f"histwidths {histwidths}                  {len(histwidths)}")
        #print(f"histbins[:-1] {histbins[:-1]}              {len(histbins[:-1])}")
    
    #print(f"hh {hh}")
    # rose plot histogram (inside)
    if len(final_heading_list) >0:
        scatter2 = axarr.bar(x=histbins[:-1], height=heights, width=histwidths, alpha=alphaval)#, color='k') 50
    
    ax2.set_rorigin(-(max_r-40))
    final_heading_array = np.array(final_heading_list)
    rayleigh_ans = astro.rayleightest(final_heading_array)
    if rayleigh_ans <= 0.05:
        mean_heading_theta = scipy.stats.circmean(final_heading_array) # circ mean wants radians
        var_heading_theta = scipy.stats.circvar(final_heading_array)
        std_heading_theta = scipy.stats.circstd(final_heading_array)

        varpointstart = mean_heading_theta-var_heading_theta
        varpointend =  mean_heading_theta+var_heading_theta
        
        curve_x = np.linspace(varpointstart,varpointend)#

        curve_y = interp1d((varpointstart,varpointend), [y_dist, y_dist])(curve_x) #[15, 15]

        ax2.plot(curve_x, curve_y, color= 'b') #k   15
        
        # mean heading arrow
        ax2.annotate("", xy=(mean_heading_theta, annotation_offset+Arrowx), xytext=(mean_heading_theta, annotation_offset+Arrowy), arrowprops=dict(arrowstyle='simple', color='b'), annotation_clip=False)#


    
    # outer histogram
    histn, histbins = np.histogram(final_heading_list, bins = bins)#36
    histwidths = np.diff(histbins)

    histrad = histn *3
    
    final_heading_array = np.array(final_heading_list)
    rayleigh_ans = astro.rayleightest(final_heading_array) # astro rayleightest wants radians
    final_heading_listdeg = [np.rad2deg(i) for i in final_heading_list]
    #print(f"histrad: {histrad}")

    hist = ax2.bar(histbins[:-1], histrad, align='edge', width= histwidths, alpha=0.3, color='gray', bottom=0)#, bottom=280) #8 , 
    nestDir = np.radians(180)

    # N for Nest direction
    ax2.annotate('N', xy=(nestDir, (annotation_offset*3)), xytext=(nestDir,(annotation_offset*3)), color='b', fontsize =12, weight='bold', annotation_clip=False)

    ax2.grid(visible=False)
    ax2.grid(False, which='both')
    

    axarr.set_yticklabels([])
    axarr.set_xticklabels([])
    ax2.set_yticklabels([])
    ax2.set_xticklabels([])
    ax2.axis('off')
    axarr.axis('off')

    plt.tight_layout()


def multiTrackplot3(df, conditions:list, rose=False, w_space = -0.45, h_space=-0.01, fig_size=(15, 20), title_var = 0.84, title_on=True, subtitle_var = 0.93, save=False, save_name = "", title = f"Abbotts Woods Wood Ants initial heading (30cm) \n seporated by nest and condition", save_path = "/its/home/nn268/antvis/antvis/optics/Exp2_AntTracks/abbotsplots/multipath/Composit_mulitplots_by_conds/",Arrowx=20, Arrowy=10, y_dist=35): #-0.45, 0.1

    df['ID'] == df['ID'].astype('str')

    TitleSize = (fig_size[0] / 2) * 3
    subtitleSize = fig_size[0]

    print("num conditions : ",len(np.unique(conditions)))
    numrows = len(conditions) # int(np.ceil(len(rows)/2))
    print(f" number of rows : {numrows}")
    numcols = 2#len(cols)
    print(f" number of cols : {numcols}")

    #fig, axarr = plt.subplots(numrows, numcols, figsize=(10, 10))
    if fig == None:
        fig = plt.figure(figsize=fig_size)
    #outer = gridspec.GridSpec(numrows, numcols, wspace=0, hspace=0.4)

    nests = np.unique(df['Nest'].astype('str'))
    print(nests)
    nests = [nests[1], nests[0]]
    print(nests)
    for i in range(numrows):
        for j in range(numcols):
            cond = conditions[i]
            nes = nests[j]
            # for i in range(numrows):
            #     for j in range(numcols):
            if rose:
                create_Overlayed_Rosepolar_plot(fig,i, j,numrows, numcols,  df, cond, nes, title="",  Arrowx=Arrowx, Arrowy=Arrowy, y_dist=y_dist)
            else:
                create_Overlayed_polar_plot3(fig,i, j,numrows, numcols,  df, cond, nes, title="",  Arrowx=Arrowx, Arrowy=Arrowy, y_dist=y_dist)
                #plot_image(axarr[i, j], df, cond, nes) # imagelist[i*2 +j]

    fig.text(0.35, subtitle_var, "Nest 1", ha='center', va='top', color= '#008000', fontsize = subtitleSize) # subtitle_var = 0.97
    fig.text(0.65, subtitle_var, "Nest 2", ha='center', va='top', color= '#CC79A7', fontsize = subtitleSize)

    for i, c in enumerate(conditions):
        if 'Unfamiliar' in str(c):
            #print(c)
            c = c.replace('Unfamiliar', 'Distant')
        #print(c)
        y_pos = title_var - (i * (0.9/ numrows)) # 

        fig.text(0.8, y_pos, c, rotation=90, va='center', ha='center', fontsize = subtitleSize)
    if title_on:
        fig.suptitle(title, fontsize = TitleSize,  y=1)#0.99
    fig.tight_layout(rect=[0,0,1, 0.99])
    if save == True:
        fig.savefig(save_path+f"{save_name}.jpg", format='jpg',  dpi=500, bbox_inches='tight')
    fig.show()



def multiTrackplot4(df, conditions:list, parent_gs = None, fig=None, rose=False, w_space = 0.15, h_space=0.03, fig_size=(16, 20), title_var = 0.84, title_on=True, subtitle_var = 0.93, save=False, save_name = "", title = f"Abbotts Woods Wood Ants initial heading (30cm) \n seporated by nest and condition", save_path = "/its/home/nn268/antvis/antvis/optics/Exp2_AntTracks/abbotsplots/multipath/Composit_mulitplots_by_conds/",Arrowx=20, Arrowy=10, y_dist=35): #-0.45, 0.1

    df['ID'] = df['ID'].astype('str')

    TitleSize = (fig_size[0] / 2) * 3
    subtitleSize = fig_size[0]

    print("num conditions : ",len(np.unique(conditions)))
    numrows = len(conditions) # int(np.ceil(len(rows)/2))
    print(f" number of rows : {numrows}")
    numcols = 2#len(cols)
    print(f" number of cols : {numcols}")

    if fig == None:
        fig = plt.figure(figsize=fig_size)
    if parent_gs == None:
        outer_gs = GridSpec(len(conditions), 2, figure=fig, wspace=0.2, hspace=0.4)
    else:
        outer_gs = GridSpecFromSubplotSpec(len(conditions), 2, subplot_spec=parent_gs, wspace=0.4, hspace=0.4)


    nests = np.unique(df['Nest'].astype('str'))
    print(nests)
    nests = [nests[1], nests[0]]
    print(nests)
    for i in range(numrows):
        for j in range(numcols):
            cond = conditions[i]
            nes = nests[j]

            cell_gs= outer_gs[i, j]
            axarr = fig.add_subplot(cell_gs, projection='polar')
            ax2 = fig.add_subplot(cell_gs, projection='polar')

            ax2.set_position(axarr.get_position())
            ax2.patch.set_alpha(0.0)
            ax2.set_zorder(axarr.get_zorder() + 1)
            
            if rose:
                create_Overlayed_Rosepolar_plot4(axarr, ax2, numrows, numcols,  df, cond, nes, title="",  Arrowx=Arrowx, Arrowy=Arrowy, y_dist=y_dist)
            else:
                create_Overlayed_polar_plot4(axarr, ax2, numrows, numcols,  df, cond, nes, title="",  Arrowx=Arrowx, Arrowy=Arrowy, y_dist=y_dist)

    fig.text(0.20, subtitle_var, "Nest 1", ha='center', va='top', color= '#008000', fontsize = subtitleSize) # track plots
    fig.text(0.40, subtitle_var, "Nest 2", ha='center', va='top', color= '#CC79A7', fontsize = subtitleSize)
    
    fig.text(0.60, subtitle_var, "Nest 1", ha='center', va='top', color= '#008000', fontsize = subtitleSize) # rose plots
    fig.text(0.80, subtitle_var, "Nest 2", ha='center', va='top', color= '#CC79A7', fontsize = subtitleSize)

    y_adjust = 0
    for i, c in enumerate(conditions):
        if 'Unfamiliar' in str(c):
            c = c.replace('Unfamiliar', 'Distant')
        y_pos = title_var - (i * (0.9/ numrows)) + y_adjust# 
        

        fig.text(0.92, y_pos, c, rotation=90, va='center', ha='center', fontsize = subtitleSize)
        y_adjust += 0.01
    if title_on:
        fig.suptitle(title, fontsize = TitleSize,  y=1)#0.99
    #fig.tight_layout(rect=[0,0,1, 0.99])
    if save == True:
        fig.savefig(save_path+f"{save_name}.jpg", format='jpg',  dpi=500, bbox_inches='tight')
    fig.show()





def create_Overlayed_Rosepolar_plot4(axarr, ax2,numrows, numcols, df_coordinates, condition, nest, title:str, pindex='frame', save =False, xname='x', yname='y', bkgrnd=None, step =10, foodcentered =False, save_path='/its/home/nn268/antvis/antvis/optics/Exp2_AntTracks/abbotsplots/multipath/Composit_mulitplots_by_conds/', Arrowx=20, Arrowy=10, y_dist=35):

    bins = 36 # 24


    annotation_offset = 40#23
    alphaval = 1 # 0.1

    df_coordinates['ID'] = df_coordinates['ID'].astype('str')

    
    longestdf = {'id': 0, 'length': 0, 'scat_ele' :0}
    final_heading_list = []
    
    max_r = 0
    dfsubset = df_coordinates[(df_coordinates['Nest']==nest) & (df_coordinates['Condition']== condition)]
    ids = np.unique(dfsubset['ID'])
    
    if bkgrnd is not None:
        implot = axarr.imshow(bkgrnd)

    for id in ids:

        newdf = dfsubset[dfsubset['ID']== id]
        if len(newdf) == 0:
            continue
        df_len = len(newdf)
 
        final_heading_list.append(np.array(newdf['theta'])[-1])
        
        """if np.array(newdf['rad'])[-1] > max_r:
            max_r = np.array(newdf['rad'])[-1] #r[-1]"""
        max_r = max(max_r, float(np.array(newdf['rad'])[-1]))
        
        # Plot the points
        axarr.grid(False)
        axarr.set_ylim(0, 360)

    if len(final_heading_list) > 0:
        histn, histbins = np.histogram(final_heading_list, bins=36)
        
        histwidths = np.diff(histbins)
    
        h_scale = 40#int(min(max_r/6, max_r*0.666))#10
        heights = (histn*h_scale)+20
        maxHn = max(histn)
        
        if maxHn*h_scale+20 < max_r+70:
            heights = (histn*h_scale)+20
        else:
            heights = (histn*h_scale)#+20
            heights = [min(i, max_r) for i in heights]
    
        if len(final_heading_list) >0:
            axarr.bar(x=histbins[:-1], height=heights, width=histwidths, alpha=alphaval)#, color='k') 50
    
    ax2.set_rorigin(-(max_r-40))
    final_heading_array = np.array(final_heading_list)
    if final_heading_array.size >0:
        #rayleigh_ans = 1
        try:
            rayleigh_ans = astro.rayleightest(final_heading_array)
        except:
            rayleigh_ans = 1
            
        if rayleigh_ans <= 0.05:
            mean_heading_theta = scipy.stats.circmean(final_heading_array) # circ mean wants radians
            var_heading_theta = scipy.stats.circvar(final_heading_array)
            std_heading_theta = scipy.stats.circstd(final_heading_array)
    
            varpointstart = mean_heading_theta-var_heading_theta
            varpointend =  mean_heading_theta+var_heading_theta
            
            curve_x = np.linspace(varpointstart,varpointend)#
            curve_y = interp1d((varpointstart,varpointend), [y_dist, y_dist])(curve_x) #[15, 15]
            ax2.plot(curve_x, curve_y, color= 'b') #k   15
            # mean heading arrow
            ax2.annotate("", xy=(mean_heading_theta, annotation_offset+Arrowx), xytext=(mean_heading_theta, annotation_offset+Arrowy), arrowprops=dict(arrowstyle='simple', color='b'), annotation_clip=False)#

    # outer histogram
    if len(final_heading_list) > 0:
        histn, histbins = np.histogram(final_heading_list, bins = bins)#36
        histwidths = np.diff(histbins)
    
        histrad = histn *3
        
        final_heading_array = np.array(final_heading_list)
        rayleigh_ans = astro.rayleightest(final_heading_array) # astro rayleightest wants radians
        final_heading_listdeg = [np.rad2deg(i) for i in final_heading_list]
    
        ax2.bar(histbins[:-1], histrad, align='edge', width= histwidths, alpha=0.3, color='gray', bottom=0)#, bottom=280) #8 , 
        
    nestDir = np.radians(180)
    # N for Nest direction
    ax2.annotate('N', xy=(nestDir, (annotation_offset*3)), xytext=(nestDir,(annotation_offset*3)), color='b', fontsize =12, weight='bold', annotation_clip=False)

    ax2.grid(visible=False)
    ax2.grid(False, which='both')

    axarr.set_yticklabels([])
    axarr.set_xticklabels([])
    ax2.set_yticklabels([])
    ax2.set_xticklabels([])
    ax2.axis('off')
    axarr.axis('off')

    #plt.tight_layout()


def create_Overlayed_polar_plot4(axarr, ax2,numrows, numcols, df_coordinates, condition, nest, title:str,  pindex='frame', save =False, xname='x', yname='y', bkgrnd=None, step =10, foodcentered =False, save_path='/its/home/nn268/antvis/antvis/optics/Exp2_AntTracks/abbotsplots/multipath/Composit_mulitplots_by_conds/', Arrowx=20, Arrowy=10, y_dist = 35):

    bins = 36 # 24
    annotation_offset = 40#23
    alphaval = 1 # 0.1

    df_coordinates['ID'] = df_coordinates['ID'].astype('str')

    
    longestdf = {'id': 0, 'length': 0, 'scat_ele' :0}
    final_heading_list = []
    
    max_r = 0
    dfsubset = df_coordinates[(df_coordinates['Nest']==nest) & (df_coordinates['Condition']== condition)]
    ids = np.unique(dfsubset['ID'])
    
    if bkgrnd is not None:
        implot = axarr.imshow(bkgrnd)

    for id in ids:
        newdf = dfsubset[dfsubset['ID']== id]
        df_len = len(newdf)
        if len(newdf) == 0:
            continue

        final_heading_list.append(np.array(newdf['theta'])[-1])
        
        """if np.array(newdf['rad'])[-1] > max_r:
            max_r = np.array(newdf['rad'])[-1] #r[-1]"""
        max_r = max(max_r, float(np.array(newdf['rad'])[-1]))
        
        # Plot the points
        axarr.plot(np.array(newdf['theta']), np.array(newdf['rad']), alpha=alphaval, color='k')
        axarr.grid(False)
        axarr.set_ylim(0, 360)

    ax2.set_rorigin(-(max_r-60))
    
    final_heading_array = np.array(final_heading_list)
    if final_heading_array.size >0:
        #rayleigh_ans = 1
        try:
            rayleigh_ans = astro.rayleightest(final_heading_array)
        except:
            rayleigh_ans = 1
            
        if rayleigh_ans <= 0.05:
            mean_heading_theta = scipy.stats.circmean(final_heading_array) # circ mean wants radians
            var_heading_theta = scipy.stats.circvar(final_heading_array)
            std_heading_theta = scipy.stats.circstd(final_heading_array)
    
            varpointstart = mean_heading_theta-var_heading_theta
            varpointend =  mean_heading_theta+var_heading_theta
            
            curve_x = np.linspace(varpointstart,varpointend)#
            curve_y = interp1d((varpointstart,varpointend), [y_dist, y_dist])(curve_x) #[15, 15]
    
            ax2.plot(curve_x, curve_y, color= 'b') #k   15
            ax2.annotate("", xy=(mean_heading_theta, annotation_offset+Arrowx), xytext=(mean_heading_theta, annotation_offset+Arrowy), arrowprops=dict(arrowstyle='simple', color='b'), annotation_clip=False)#


    if len(final_heading_list) > 0:
        histn, histbins = np.histogram(final_heading_list, bins=bins)#36
        histwidths = np.diff(histbins)
    
        histrad = histn *3
        
        final_heading_array = np.array(final_heading_list)
        rayleigh_ans = astro.rayleightest(final_heading_array) # astro rayleightest wants radians
        final_heading_listdeg = [np.rad2deg(i) for i in final_heading_list]
        #print(f"histrad: {histrad}")
    
        ax2.bar(histbins[:-1], histrad, align='edge', width= histwidths, alpha=0.3, color='gray', bottom=0,)#, bottom=280) #8 , 
    nestDir = np.radians(180)

    ax2.annotate('N', xy=(nestDir, (annotation_offset*3)), xytext=(nestDir,(annotation_offset*3)), color='b', fontsize =12, weight='bold', annotation_clip=False)

    ax2.grid(visible=False)
    ax2.grid(False, which='both')
    

    axarr.set_yticklabels([])
    axarr.set_xticklabels([])
    ax2.set_yticklabels([])
    ax2.set_xticklabels([])
    ax2.axis('off')
    axarr.axis('off')

    #plt.tight_layout()